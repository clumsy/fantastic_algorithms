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
// Merkle trees as in Certificate Transparency (RFC 6962, RFC 9162): the hash of a list of leaves d[0..n).
// Leaves and inner nodes are hashed with different prefixes, so a leaf can never pass for a node:
// leaf(d) = H(0x00 || d), node(l, r) = H(0x01 || l || r). A list of n > 1 leaves is split at k, the largest power
// of 2 below n, and the root is node(root(d[0..k)), root(d[k..n))). An inclusion proof for leaf i is the list of
// sibling hashes on its path, about log2 n of them; a consistency proof shows that the tree of the first m leaves
// is a prefix of the tree of n leaves, so a log can prove it only ever appended.
const concat = (...a) => { const out = new Uint8Array(a.reduce((s, x) => s + x.length, 0)); let o = 0; for (const x of a) { out.set(x, o); o += x.length; } return out; };
const leafHash = d => sha256(concat(Uint8Array.of(0), d));
const nodeHash = (l, r) => sha256(concat(Uint8Array.of(1), l, r));
const split = n => { let k = 1; while (k * 2 < n) k *= 2; return k; };
function merkleRoot(leaves) {                     // leaves: Uint8Arrays; the empty tree hashes to H("")
    if (leaves.length === 0) return sha256(new Uint8Array(0));
    if (leaves.length === 1) return leafHash(leaves[0]);
    const k = split(leaves.length);
    return nodeHash(merkleRoot(leaves.slice(0, k)), merkleRoot(leaves.slice(k)));
}
function inclusionProof(leaves, i) {              // siblings from the leaf up
    if (leaves.length <= 1) return [];
    const k = split(leaves.length);
    return i < k ? [...inclusionProof(leaves.slice(0, k), i), merkleRoot(leaves.slice(k))] : [...inclusionProof(leaves.slice(k), i - k), merkleRoot(leaves.slice(0, k))];
}
function verifyInclusion(leaf, i, n, proof, root) {   // RFC 9162, section 2.1.3.2
    if (i >= n) return false;
    let fn = i, sn = n - 1, r = leafHash(leaf);
    for (const p of proof) {
        if (sn === 0) return false;
        if (fn % 2 === 1 || fn === sn) { r = nodeHash(p, r); if (fn % 2 === 0) while (fn % 2 === 0 && fn !== 0) { fn >>= 1; sn >>= 1; } }
        else r = nodeHash(r, p);
        fn >>= 1; sn >>= 1;
    }
    return sn === 0 && equalBytes(r, root);
}
function consistencyProof(leaves, m) {            // RFC 6962 SUBPROOF(m, D[0..n), true)
    const sub = (d, m, b) => {
        const n = d.length;
        if (m === n) return b ? [] : [merkleRoot(d)];
        const k = split(n);
        return m <= k ? [...sub(d.slice(0, k), m, b), merkleRoot(d.slice(k))] : [...sub(d.slice(k), m - k, false), merkleRoot(d.slice(0, k))];
    };
    return m === 0 || m === leaves.length ? [] : sub(leaves, m, true);
}
function verifyConsistency(m, n, proof, oldRoot, newRoot) {   // RFC 9162, section 2.1.4.2
    if (m === n) return proof.length === 0 && equalBytes(oldRoot, newRoot);
    if (m === 0 || m > n || proof.length === 0) return false;
    let p = proof;
    if ((m & (m - 1)) === 0) p = [oldRoot, ...proof];   // m a power of 2: the old root is a node of the new tree
    let fn = m - 1, sn = n - 1;
    while (fn % 2 === 1) { fn >>= 1; sn >>= 1; }
    let fr = p[0], sr = p[0];
    for (const c of p.slice(1)) {
        if (sn === 0) return false;
        if (fn % 2 === 1 || fn === sn) {
            fr = nodeHash(c, fr); sr = nodeHash(c, sr);
            if (fn % 2 === 0) while (fn % 2 === 0 && fn !== 0) { fn >>= 1; sn >>= 1; }
        } else sr = nodeHash(sr, c);
        fn >>= 1; sn >>= 1;
    }
    return sn === 0 && equalBytes(fr, oldRoot) && equalBytes(sr, newRoot);
}
const equalBytes = (a, b) => a.length === b.length && a.every((x, i) => x === b[i]);
// END core
