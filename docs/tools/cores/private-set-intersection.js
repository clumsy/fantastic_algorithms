// BEGIN core
// Private set intersection from commutative blinding (Meadows, 1986; Huberman, Franklin and Hogg, 1999). Each
// party hashes its items into a group where discrete logarithms are hard and raises them to a secret exponent.
// Exponentiation commutes, (H(x)^a)^b = (H(x)^b)^a, so items that both hold meet in the doubly blinded values,
// while a singly blinded value reveals nothing about an item the other side does not have.
// The group: squares modulo the RFC 3526 2048-bit safe prime. For learning only: semi-honest parties.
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
function modPow(b, e, m) { let r = 1n; b %= m; if (b < 0n) b += m; for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % m; b = b * b % m; } return r; }
function secureBytes(n) { const a = new Uint8Array(n); globalThis.crypto.getRandomValues(a); return a; }
function randBelow(n, bytes = secureBytes) {     // uniform in [0, n) by rejection
    const len = (n.toString(2).length + 7) >> 3;
    for (;;) { let x = 0n; for (const v of bytes(len)) x = x << 8n | BigInt(v); x &= (1n << BigInt(n.toString(2).length)) - 1n; if (x < n) return x; }
}
const concatBytes = (...a) => { const out = new Uint8Array(a.reduce((s, x) => s + x.length, 0)); let o = 0; for (const x of a) { out.set(x, o); o += x.length; } return out; };
const MODP2048 = BigInt('0x' + 'FFFFFFFFFFFFFFFFC90FDAA22168C234C4C6628B80DC1CD129024E088A67CC74020BBEA63B139B22514A08798E3404DD' +
    'EF9519B3CD3A431B302B0A6DF25F14374FE1356D6D51C245E485B576625E7EC6F44C42E9A637ED6B0BFF5CB6F406B7ED' +
    'EE386BFB5A899FA5AE9F24117C4B1FE649286651ECE45B3DC2007CB8A163BF0598DA48361C55D39A69163FA8FD24CF5F' +
    '83655D23DCA3AD961C62F356208552BB9ED529077096966D670C354E4ABC9804F1746C08CA18217C32905E462E36CE3B' +
    'E39E772C180E86039B2783A2EC07A28FB5C55DF06F4C52C9DE2BCBF6955817183995497CEA956AE515D2261898FA0510' +
    '15728E5A8AACAA68FFFFFFFFFFFFFFFF');
const PSI = { p: MODP2048, q: (MODP2048 - 1n) / 2n };
const bytesToBig = b => b.reduce((x, v) => x << 8n | BigInt(v), 0n);
// hash to the group of squares: expand with SHA-256 and a counter to 2304 bits, reduce modulo p, square
function hashToGroup(item, G = PSI) {
    const m = utf8(String(item)), parts = [];
    for (let i = 0; i < 9; i++) parts.push(sha256(concatBytes(Uint8Array.of(i), m)));
    const h = bytesToBig(concatBytes(...parts)) % G.p;
    return h * h % G.p;
}
// a secret exponent of 256 bits: short exponents keep it fast, and are standard for Diffie-Hellman in this group
function psiSecret(bytes = secureBytes) { return 1n + bytesToBig(bytes(32)); }
const blind = (G, v, k) => modPow(v, k, G.p);
function shuffle(xs, bytes = secureBytes) { const a = xs.slice(); for (let i = a.length - 1; i > 0; i--) { const j = Number(randBelow(BigInt(i + 1), bytes)); [a[i], a[j]] = [a[j], a[i]]; } return a; }

// the protocol, as the messages it sends. Alice learns which of her items Bob also has; Bob learns only how many
// items Alice has. 1: Alice sends H(x)^a for her items, in her order. 2: Bob sends those back raised to b, in the same
// order, and also H(y)^b for his own items, shuffled. 3: Alice raises Bob's values to a and compares.
function psiRun(aliceItems, bobItems, G = PSI, bytes = secureBytes) {
    const a = psiSecret(bytes), b = psiSecret(bytes);
    const m1 = aliceItems.map(x => blind(G, hashToGroup(x, G), a));                   // Alice -> Bob
    const m2 = m1.map(v => blind(G, v, b));                                           // Bob -> Alice: H(x)^ab, same order
    const m3 = shuffle(bobItems.map(y => blind(G, hashToGroup(y, G), b)), bytes);      // Bob -> Alice: H(y)^b, shuffled
    const bobDouble = new Set(m3.map(v => blind(G, v, a).toString()));                // H(y)^ba
    const common = aliceItems.filter((x, i) => bobDouble.has(m2[i].toString()));
    return { common, messages: { m1, m2, m3 }, exponentiations: 2 * aliceItems.length + 2 * bobItems.length };
}
// the cardinality only: Bob also shuffles m2, so Alice learns how many items match but not which
function psiCardinality(aliceItems, bobItems, G = PSI, bytes = secureBytes) {
    const a = psiSecret(bytes), b = psiSecret(bytes);
    const m2 = shuffle(aliceItems.map(x => blind(G, blind(G, hashToGroup(x, G), a), b)), bytes).map(String);
    const bobDouble = new Set(bobItems.map(y => blind(G, blind(G, hashToGroup(y, G), b), a).toString()));
    return m2.filter(v => bobDouble.has(v)).length;
}
// the naive alternative, exchanging hashes, leaks every item from a small space: a dictionary attack recovers them
function naiveHashes(items) { return items.map(x => hex(sha256(utf8(String(x))))); }
function dictionaryAttack(hashes, candidates) { const m = new Map(candidates.map(c => [hex(sha256(utf8(String(c)))), c])); return hashes.map(h => m.get(h)).filter(v => v !== undefined); }
// END core
