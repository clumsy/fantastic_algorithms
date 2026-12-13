// BEGIN core
// Asymmetric numeral systems (Duda, 2009): an entropy coder that keeps the whole message in one number x. Coding a
// symbol s of probability f_s / M maps x to about x M / f_s, which adds log2(M / f_s) bits, the symbol's information,
// and decoding inverts it exactly. This is the range variant, rANS: the state stays in [L, 256 L) by moving bytes
// out while encoding and in while decoding. It codes as tightly as arithmetic coding with the speed of Huffman
// decoding, and Zstandard, LZFSE and JPEG XL use it. Symbols are coded in reverse, so decoding comes out forwards.
const PROB_BITS = 12;
const M = 1 << PROB_BITS;
const RANS_L = 1 << 23;
// quantise counts to frequencies summing to M, every symbol that occurs getting at least 1
function quantise(counts) {
    const total = counts.reduce((a, b) => a + b, 0), f = counts.map(c => c ? Math.max(1, Math.round(c * M / total)) : 0);
    let diff = M - f.reduce((a, b) => a + b, 0);
    const order = f.map((v, i) => i).filter(i => f[i]).sort((a, b) => f[b] - f[a]);
    for (let k = 0; diff !== 0; k = (k + 1) % order.length) { const i = order[k]; if (diff > 0) { f[i]++; diff--; } else if (f[i] > 1) { f[i]--; diff++; } }
    const cum = [0]; f.forEach(v => cum.push(cum[cum.length - 1] + v));
    return { f, cum };
}
function ransEncode(symbols, model) {
    const { f, cum } = model, out = [];
    let x = RANS_L;
    for (let k = symbols.length - 1; k >= 0; k--) {
        const s = symbols[k], fs = f[s], xmax = ((RANS_L >>> PROB_BITS) << 8) * fs;
        while (x >= xmax) { out.push(x & 255); x = Math.floor(x / 256); }      // renormalise: emit low bytes
        x = Math.floor(x / fs) * M + (x % fs) + cum[s];
    }
    for (let i = 0; i < 4; i++) { out.push(x & 255); x = Math.floor(x / 256); }  // flush the state
    return Uint8Array.from(out.reverse());
}
function ransDecode(bytes, n, model) {
    const { f, cum } = model, slot = new Uint16Array(M);
    f.forEach((v, s) => { for (let k = cum[s]; k < cum[s] + v; k++) slot[k] = s; });   // which symbol owns each slot
    let pos = 0, x = 0;
    for (let i = 0; i < 4; i++) x = x * 256 + bytes[pos++];
    const out = new Array(n);
    for (let k = 0; k < n; k++) {
        const m = x % M, s = slot[m];
        out[k] = s;
        x = f[s] * Math.floor(x / M) + m - cum[s];
        while (x < RANS_L) x = x * 256 + bytes[pos++];                         // renormalise: read bytes back in
    }
    return out;
}
// entropy of the symbols' empirical distribution, in bits per symbol, and Huffman's average code length, for comparison
function entropyBits(counts) { const t = counts.reduce((a, b) => a + b, 0); return counts.reduce((s, c) => c ? s - c / t * Math.log2(c / t) : s, 0); }
function huffmanBits(counts) {
    const nodes = counts.map(c => c).filter(c => c > 0), t = nodes.reduce((a, b) => a + b, 0);
    if (nodes.length === 1) return 1;
    let cost = 0; const h = nodes.slice().sort((a, b) => a - b);
    while (h.length > 1) { const a = h.shift(), b = h.shift(), c = a + b; cost += c; let i = 0; while (i < h.length && h[i] < c) i++; h.splice(i, 0, c); }
    return cost / t;                                                         // sum over merges = sum of count * depth
}
// END core
