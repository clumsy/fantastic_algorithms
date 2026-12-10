// BEGIN core
// Hamming codes. Number the positions of a codeword 1 .. 2^r - 1. Positions that are powers of two hold parity
// bits and the others hold data; parity bit 2^j makes the XOR over all positions whose number has bit j set even.
// Then the XOR of the position numbers of all 1 bits, the syndrome, is 0 for a codeword, and if one bit flips,
// the syndrome is that bit's position. One extra overall parity bit (SECDED) tells one error from two.
function hammingParams(r) { const n = (1 << r) - 1; return { r, n, k: n - r }; }
function hammingEncode(data, r) {                // data: k bits; returns n bits, index 0 = position 1
    const { n } = hammingParams(r), c = new Array(n).fill(0);
    let d = 0;
    for (let pos = 1; pos <= n; pos++) if (pos & (pos - 1)) c[pos - 1] = data[d++];   // not a power of two: data
    const s = syndrome(c);
    for (let j = 0; j < r; j++) if (s >> j & 1) c[(1 << j) - 1] = 1;                // fix each parity bit so the syndrome is 0
    return c;
}
function syndrome(c) { let s = 0; c.forEach((b, i) => { if (b) s ^= i + 1; }); return s; }
function hammingDecode(c) {                      // corrects any single flipped bit
    const s = syndrome(c), fixed = c.slice();
    if (s) fixed[s - 1] ^= 1;
    const data = [];
    for (let pos = 1; pos <= c.length; pos++) if (pos & (pos - 1)) data.push(fixed[pos - 1]);
    return { data, syndrome: s, corrected: s ? s : 0 };
}
// extended Hamming (SECDED): an overall parity bit at the end. Single errors are corrected, double errors are
// detected (syndrome nonzero but overall parity even), as in ECC memory.
function secdedEncode(data, r) { const c = hammingEncode(data, r); return c.concat([c.reduce((a, b) => a ^ b, 0)]); }
function secdedDecode(c) {
    const body = c.slice(0, -1), s = syndrome(body), parity = c.reduce((a, b) => a ^ b, 0);
    if (!s && !parity) return { status: 'ok', data: hammingDecode(body).data };
    if (parity) {                                 // an odd number of errors: assume one, at s (or in the parity bit itself)
        const fixed = body.slice(); if (s) fixed[s - 1] ^= 1;
        return { status: 'corrected', position: s || c.length, data: hammingDecode(fixed).data };
    }
    return { status: 'double error detected', data: null };
}
// Hamming distance and the minimum distance of a code, by brute force over all codewords
const hammingDistance = (a, b) => a.reduce((s, x, i) => s + (x ^ b[i]), 0);
function minimumDistance(codewords) {
    let d = Infinity;
    for (let i = 0; i < codewords.length; i++) for (let j = i + 1; j < codewords.length; j++) d = Math.min(d, hammingDistance(codewords[i], codewords[j]));
    return d;
}
function allCodewords(encode, k) { const out = []; for (let m = 0; m < 1 << k; m++) out.push(encode(Array.from({ length: k }, (_, i) => m >> i & 1))); return out; }
// the sphere-packing (Hamming) bound: a code of n bits correcting t errors has at most 2^n / sum_{i<=t} C(n, i)
// codewords; Hamming codes meet it with equality for t = 1 (they are perfect)
function binom(n, k) { let r = 1; for (let i = 1; i <= k; i++) r = r * (n - k + i) / i; return Math.round(r); }
const spherePackingMax = (n, t) => Math.floor(2 ** n / Array.from({ length: t + 1 }, (_, i) => binom(n, i)).reduce((a, b) => a + b, 0));
// the probability that a block is decoded wrongly over a channel that flips each bit with probability p
function blockFailure(n, correctable, p) { let ok = 0; for (let i = 0; i <= correctable; i++) ok += binom(n, i) * p ** i * (1 - p) ** (n - i); return 1 - ok; }
// END core
