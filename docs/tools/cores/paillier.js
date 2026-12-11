// BEGIN core
// Paillier encryption (1999): additively homomorphic public-key encryption. With n = p q, a ciphertext of m is
// c = (1 + n)^m r^n mod n^2 for a random r. Multiplying two ciphertexts adds their plaintexts, and raising one to
// a power k multiplies its plaintext by k, so anyone holding only the public key can add encrypted numbers and
// scale them; only the holder of p and q can read the result. For learning only: not constant-time.
function modPow(b, e, m) { let r = 1n; b %= m; if (b < 0n) b += m; for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % m; b = b * b % m; } return r; }
function secureBytes(n) { const a = new Uint8Array(n); globalThis.crypto.getRandomValues(a); return a; }
function randBelow(n, bytes = secureBytes) {     // uniform in [0, n) by rejection
    const len = (n.toString(2).length + 7) >> 3;
    for (;;) { let x = 0n; for (const v of bytes(len)) x = x << 8n | BigInt(v); x &= (1n << BigInt(n.toString(2).length)) - 1n; if (x < n) return x; }
}
function isProbablePrime(n, rounds = 32, bytes = secureBytes) {   // Miller-Rabin
    if (n < 2n) return false;
    for (const p of [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) { if (n === p) return true; if (n % p === 0n) return false; }
    let d = n - 1n, s = 0; while (!(d & 1n)) { d >>= 1n; s++; }
    for (let r = 0; r < rounds; r++) {
        const a = 2n + randBelow(n - 3n, bytes);
        let x = modPow(a, d, n);
        if (x === 1n || x === n - 1n) continue;
        let comp = true;
        for (let i = 1; i < s; i++) { x = x * x % n; if (x === n - 1n) { comp = false; break; } }
        if (comp) return false;
    }
    return true;
}
function egcdInv(a, m) { let [r0, r1, s0, s1] = [((a % m) + m) % m, m, 1n, 0n]; while (r1) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; } if (r0 !== 1n) throw new Error('not invertible'); return ((s0 % m) + m) % m; }
const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
function randomPrime(bits, bytes = secureBytes) {
    for (;;) { const c = randBelow(1n << BigInt(bits), bytes) | (3n << BigInt(bits - 2)) | 1n; if (isProbablePrime(c, 40, bytes)) return c; }   // top two bits set, so p q has exactly the full bit length
}

// keys: n = p q with p, q primes of the same length (so gcd(n, (p - 1)(q - 1)) = 1), g = n + 1,
// lambda = lcm(p - 1, q - 1) and mu = lambda^-1 mod n
function paillierKeygen(bits, bytes = secureBytes) {
    for (;;) {
        const p = randomPrime(bits >> 1, bytes), q = randomPrime(bits >> 1, bytes);
        if (p === q) continue;
        const n = p * q, lambda = (p - 1n) * (q - 1n) / gcd(p - 1n, q - 1n);
        if (gcd(n, (p - 1n) * (q - 1n)) !== 1n) continue;
        return { pub: { n, n2: n * n }, priv: { lambda, mu: egcdInv(lambda, n), p, q } };
    }
}
// a random unit r of Z_n*: almost every r < n is one, and gcd checks the rest
function randomUnit(n, bytes) { for (;;) { const r = randBelow(n, bytes); if (r > 0n && gcd(r, n) === 1n) return r; } }
// (1 + n)^m = 1 + m n mod n^2, by the binomial theorem, so encryption needs only one modular exponentiation
function encrypt(pub, m, bytes = secureBytes) {
    const { n, n2 } = pub, mm = ((m % n) + n) % n;
    return (1n + mm * n) % n2 * modPow(randomUnit(n, bytes), n, n2) % n2;
}
// c^lambda = (1 + n)^(m lambda) mod n^2, since r^(n lambda) = 1; L(x) = (x - 1) / n reads off m lambda mod n
function decrypt(pub, priv, c) { const { n, n2 } = pub, x = modPow(c, priv.lambda, n2); return (x - 1n) / n * priv.mu % n; }
// signed values: residues above n / 2 stand for negative numbers
function decryptSigned(pub, priv, c) { const m = decrypt(pub, priv, c); return m > pub.n / 2n ? m - pub.n : m; }

// the homomorphic operations, with the public key only
const addCipher = (pub, c1, c2) => c1 * c2 % pub.n2;                                   // E(a) E(b) = E(a + b)
const addPlain = (pub, c, k) => c * ((1n + (((k % pub.n) + pub.n) % pub.n) * pub.n) % pub.n2) % pub.n2;   // E(a) (1 + n)^k = E(a + k)
const mulPlain = (pub, c, k) => modPow(c, ((k % pub.n) + pub.n) % pub.n, pub.n2);     // E(a)^k = E(k a)
const negate = (pub, c) => egcdInv(c, pub.n2);                                         // E(a)^-1 = E(-a)
// multiply by a fresh encryption of 0: the same plaintext, a ciphertext that cannot be linked to the old one
const rerandomize = (pub, c, bytes = secureBytes) => c * modPow(randomUnit(pub.n, bytes), pub.n, pub.n2) % pub.n2;

// an encrypted tally: each voter encrypts a 0/1 vote; anyone multiplies the ciphertexts; one decryption gives the sum
function tally(pub, ciphertexts) { return ciphertexts.reduce((a, c) => addCipher(pub, a, c), 1n); }   // 1 = E(0) with r = 1
// a private dot product: the client sends E(x_i); the server, who knows weights w_i, returns E(sum w_i x_i) without learning any x_i
function encryptedDotProduct(pub, encX, w) { return encX.reduce((acc, c, i) => addCipher(pub, acc, mulPlain(pub, c, BigInt(w[i]))), 1n); }
// END core
