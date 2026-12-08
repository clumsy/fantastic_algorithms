// BEGIN core
// Diffie-Hellman key exchange (1976) in a prime-order subgroup of the integers modulo a safe prime p = 2q + 1.
// Alice picks a secret a and sends A = g^a mod p; Bob picks b and sends B = g^b mod p; both compute
// g^(ab) = B^a = A^b. An eavesdropper sees g, p, A and B, and recovering g^(ab) from them is believed hard for
// a 2048-bit p. In a small group the discrete logarithm falls to baby-step giant-step in about sqrt(q) steps.
// For learning: real implementations validate the other side's public value, use constant-time arithmetic,
// derive keys with a KDF, and authenticate the exchange (plain DH is open to a man in the middle).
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
function safePrime(bits, bytes = secureBytes) {  // p = 2q + 1 with q prime, p of the given bit length
    for (;;) {
        const q = randBelow(1n << BigInt(bits - 1), bytes) | (1n << BigInt(bits - 2)) | 1n, p = 2n * q + 1n;
        if (isProbablePrime(q, 16, bytes) && isProbablePrime(p, 16, bytes)) return { p, q, g: 4n };   // 4 = 2^2 generates the order-q subgroup
    }
}
// the 2048-bit MODP group of RFC 3526 (group 14), with generator 2
const MODP2048 = BigInt('0x' + 'FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DD' +
    'EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED' +
    'EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F' +
    '83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B' +
    'E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF6955817183995497CEA956AE515D2261898FA0510' +
    '15728E5A8AACAA68FFFFFFFFFFFFFFFF');
function dhKeypair(group, bytes = secureBytes) { const x = 2n + randBelow(group.q - 3n, bytes); return { secret: x, pub: modPow(group.g, x, group.p) }; }
function dhShared(group, mySecret, theirPub) {
    if (theirPub < 2n || theirPub > group.p - 2n || modPow(theirPub, group.q, group.p) !== 1n) throw new Error('invalid public value');   // in the subgroup
    return modPow(theirPub, mySecret, group.p);
}
// baby-step giant-step (Shanks): x with g^x = h, 0 <= x < n, in O(sqrt n) time and memory
function babyStepGiantStep(g, h, p, n, onProgress) {
    const m = BigInt(Math.ceil(Math.sqrt(Number(n))));
    const table = new Map();
    let e = 1n;
    for (let j = 0n; j < m; j++) { if (!table.has(e)) table.set(e, j); e = e * g % p; }   // baby steps g^j
    const factor = modPow(g, n - m, p);         // g^(-m), since g^n = 1
    let gamma = h % p;
    for (let i = 0n; i < m; i++) {               // giant steps h g^(-im)
        const j = table.get(gamma);
        if (j !== undefined) return { x: i * m + j, steps: Number(m) + Number(i) + 1 };
        gamma = gamma * factor % p;
        if (onProgress && i % 65536n === 0n) onProgress(i);
    }
    return null;
}
// END core
