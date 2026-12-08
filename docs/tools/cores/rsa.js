// BEGIN core
// SHA-256 (FIPS 180-4): pad the message to a multiple of 64 bytes (a 1 bit, zeros, then the bit length in 64
// bits), and run the compression function on each 64-byte block: expand it into 64 words, then 64 rounds that mix
// them into eight 32-bit state words with additions, rotations and the Ch and Maj bit functions. The constants
// are the fractional parts of the cube roots of the first 64 primes (K) and square roots of the first 8 (H0).
// For learning: this is not hardened (not constant-time where it matters, no streaming API).
const SHA256_K = new Uint32Array([
    0x428a2f98, 0x71374491, 0xb5c0fbcf, 0xe9b5dba5, 0x3956c25b, 0x59f111f1, 0x923f82a4, 0xab1c5ed5, 0xd807aa98, 0x12835b01, 0x243185be, 0x550c7dc3, 0x72be5d74, 0x80deb1fe, 0x9bdc06a7, 0xc19bf174,
    0xe49b69c1, 0xefbe4786, 0x0fc19dc6, 0x240ca1cc, 0x2de92c6f, 0x4a7484aa, 0x5cb0a9dc, 0x76f988da, 0x983e5152, 0xa831c66d, 0xb00327c8, 0xbf597fc7, 0xc6e00bf3, 0xd5a79147, 0x06ca6351, 0x14292967,
    0x27b70a85, 0x2e1b2138, 0x4d2c6dfc, 0x53380d13, 0x650a7354, 0x766a0abb, 0x81c2c92e, 0x92722c85, 0xa2bfe8a1, 0xa81a664b, 0xc24b8b70, 0xc76c51a3, 0xd192e819, 0xd6990624, 0xf40e3585, 0x106aa070,
    0x19a4c116, 0x1e376c08, 0x2748774c, 0x34b0bcb5, 0x391c0cb3, 0x4ed8aa4a, 0x5b9cca4f, 0x682e6ff3, 0x748f82ee, 0x78a5636f, 0x84c87814, 0x8cc70208, 0x90befffa, 0xa4506ceb, 0xbef9a3f7, 0xc67178f2]);
const SHA256_H0 = [0x6a09e667, 0xbb67ae85, 0x3c6ef372, 0xa54ff53a, 0x510e527f, 0x9b05688c, 0x1f83d9ab, 0x5be0cd19];
const rotr = (x, n) => (x >>> n) | (x << (32 - n));
function sha256Compress(H, block, trace) {        // H: 8 words, updated in place; block: 16 words
    const W = new Uint32Array(64);
    for (let t = 0; t < 16; t++) W[t] = block[t];
    for (let t = 16; t < 64; t++) {
        const s0 = rotr(W[t - 15], 7) ^ rotr(W[t - 15], 18) ^ (W[t - 15] >>> 3), s1 = rotr(W[t - 2], 17) ^ rotr(W[t - 2], 19) ^ (W[t - 2] >>> 10);
        W[t] = (W[t - 16] + s0 + W[t - 7] + s1) >>> 0;
    }
    let [a, b, c, d, e, f, g, h] = H;
    for (let t = 0; t < 64; t++) {
        const S1 = rotr(e, 6) ^ rotr(e, 11) ^ rotr(e, 25), ch = (e & f) ^ (~e & g), t1 = (h + S1 + ch + SHA256_K[t] + W[t]) >>> 0;
        const S0 = rotr(a, 2) ^ rotr(a, 13) ^ rotr(a, 22), maj = (a & b) ^ (a & c) ^ (b & c), t2 = (S0 + maj) >>> 0;
        h = g; g = f; f = e; e = (d + t1) >>> 0; d = c; c = b; b = a; a = (t1 + t2) >>> 0;
        if (trace) trace.push([a, b, c, d, e, f, g, h]);
    }
    const out = [a, b, c, d, e, f, g, h];
    for (let i = 0; i < 8; i++) H[i] = (H[i] + out[i]) >>> 0;
}
function sha256Pad(bytes) {                       // Uint8Array -> 16-word blocks
    const n = bytes.length, total = Math.ceil((n + 9) / 64) * 64, buf = new Uint8Array(total);
    buf.set(bytes); buf[n] = 0x80;
    const bits = n * 8;                           // the length in bits, big-endian, in the last 8 bytes
    for (let i = 0; i < 8; i++) buf[total - 1 - i] = Math.floor(bits / 2 ** (8 * i)) & 0xff;
    const blocks = [];
    for (let o = 0; o < total; o += 64) { const w = new Uint32Array(16); for (let t = 0; t < 16; t++) w[t] = (buf[o + 4 * t] << 24 | buf[o + 4 * t + 1] << 16 | buf[o + 4 * t + 2] << 8 | buf[o + 4 * t + 3]) >>> 0; blocks.push(w); }
    return blocks;
}
function sha256(bytes) {                          // Uint8Array -> Uint8Array(32)
    const H = SHA256_H0.slice();
    for (const blk of sha256Pad(bytes)) sha256Compress(H, blk);
    const out = new Uint8Array(32);
    H.forEach((w, i) => { out[4 * i] = w >>> 24; out[4 * i + 1] = w >>> 16 & 255; out[4 * i + 2] = w >>> 8 & 255; out[4 * i + 3] = w & 255; });
    return out;
}
const utf8 = s => new TextEncoder().encode(s);
const hex = b => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
const sha256Hex = s => hex(sha256(typeof s === 'string' ? utf8(s) : s));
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
// RSA (Rivest, Shamir and Adleman, 1977). Pick primes p and q, n = p q; with e = 65537, d = e^-1 mod lcm(p-1, q-1).
// Encryption is m^e mod n and decryption c^d mod n, since m^(e d) = m mod n. Decryption is about 4 times faster by
// the Chinese remainder theorem: exponents mod p-1 and q-1 on half-size numbers, recombined by Garner's formula.
// Textbook RSA is deterministic and malleable, so it is never used bare: OAEP padding (RFC 8017) randomises and
// checks the message. For learning only: no constant-time arithmetic, no blinding, no key validation.
function egcdInv(a, m) { let [r0, r1, s0, s1] = [((a % m) + m) % m, m, 1n, 0n]; while (r1) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; } if (r0 !== 1n) throw new Error('not invertible'); return ((s0 % m) + m) % m; }
const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
function randomPrime(bits, bytes = secureBytes) {
    for (;;) { const c = randBelow(1n << BigInt(bits), bytes) | (3n << BigInt(bits - 2)) | 1n; if (isProbablePrime(c, 40, bytes)) return c; }   // top two bits set, so p q has exactly the full bit length
}
function rsaKeygen(bits, bytes = secureBytes, e = 65537n) {
    for (;;) {
        const p = randomPrime(bits >> 1, bytes), q = randomPrime(bits - (bits >> 1), bytes);
        if (p === q || gcd(e, p - 1n) !== 1n || gcd(e, q - 1n) !== 1n) continue;
        const n = p * q, lambda = (p - 1n) * (q - 1n) / gcd(p - 1n, q - 1n), d = egcdInv(e, lambda);
        return { n, e, d, p, q, dp: d % (p - 1n), dq: d % (q - 1n), qinv: egcdInv(q, p) };
    }
}
const rsaEncrypt = (k, m) => modPow(m, k.e, k.n);
const rsaDecryptPlain = (k, c) => modPow(c, k.d, k.n);
function rsaDecryptCRT(k, c) {                    // Garner: m = m2 + q ((m1 - m2) qinv mod p)
    const m1 = modPow(c, k.dp, k.p), m2 = modPow(c, k.dq, k.q);
    return m2 + k.q * (((m1 - m2) % k.p + k.p) * k.qinv % k.p);
}
// bytes <-> integers, big-endian, as I2OSP / OS2IP
const os2ip = b => b.reduce((x, v) => x << 8n | BigInt(v), 0n);
function i2osp(x, len) { const out = new Uint8Array(len); for (let i = len - 1; i >= 0; i--) { out[i] = Number(x & 255n); x >>= 8n; } if (x) throw new Error('too large'); return out; }
const byteLen = n => (n.toString(16).length + 1) >> 1;
function mgf1(seed, len) { const out = new Uint8Array(len); for (let c = 0, o = 0; o < len; c++) { const h = sha256(concatBytes(seed, Uint8Array.of(c >>> 24, c >>> 16 & 255, c >>> 8 & 255, c & 255))); out.set(h.slice(0, Math.min(32, len - o)), o); o += 32; } return out; }
const concatBytes = (...a) => { const out = new Uint8Array(a.reduce((s, x) => s + x.length, 0)); let o = 0; for (const x of a) { out.set(x, o); o += x.length; } return out; };
const xorBytes = (a, b) => a.map((x, i) => x ^ b[i]);
function oaepEncrypt(k, msg, label = new Uint8Array(0), bytes = secureBytes) {   // RSAES-OAEP-ENCRYPT with SHA-256
    const K = byteLen(k.n), hLen = 32;
    if (msg.length > K - 2 * hLen - 2) throw new Error('message too long');
    const DB = concatBytes(sha256(label), new Uint8Array(K - msg.length - 2 * hLen - 2), Uint8Array.of(1), msg);
    const seed = bytes(hLen), maskedDB = xorBytes(DB, mgf1(seed, K - hLen - 1)), maskedSeed = xorBytes(seed, mgf1(maskedDB, hLen));
    return i2osp(rsaEncrypt(k, os2ip(concatBytes(Uint8Array.of(0), maskedSeed, maskedDB))), K);
}
function oaepDecrypt(k, ct, label = new Uint8Array(0)) {
    const K = byteLen(k.n), hLen = 32, EM = i2osp(rsaDecryptCRT(k, os2ip(ct)), K);
    const maskedSeed = EM.slice(1, 1 + hLen), maskedDB = EM.slice(1 + hLen), seed = xorBytes(maskedSeed, mgf1(maskedDB, hLen)), DB = xorBytes(maskedDB, mgf1(seed, K - hLen - 1));
    const lh = sha256(label);
    let okp = EM[0] === 0 && lh.every((x, i) => x === DB[i]), i = hLen;
    while (i < DB.length && DB[i] === 0) i++;
    okp = okp && DB[i] === 1;
    if (!okp) throw new Error('decryption error');
    return DB.slice(i + 1);
}
// textbook RSA is malleable: multiplying a ciphertext by s^e multiplies the plaintext by s
const malleate = (k, c, s) => c * modPow(s, k.e, k.n) % k.n;
// END core
