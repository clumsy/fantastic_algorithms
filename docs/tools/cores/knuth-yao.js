// BEGIN core
// Random choices from random bits, exactly and with few bits. bit() returns a fair 0 or 1.
// von Neumann (1951): a fair bit from a coin of unknown bias: flip twice, 01 -> 0, 10 -> 1, else retry.
function vonNeumann(coin) { for (;;) { const a = coin(), b = coin(); if (a !== b) return a; } }
// Fast Dice Roller (Lumbroso, 2013): a uniform integer in [0, n), keeping the unused randomness between rounds:
// c is uniform in [0, v); doubling v with one bit keeps it uniform; when v >= n, either c < n is the answer or
// c - n is uniform in [0, v - n) and is kept. About log2 n + 2 bits on average at most.
function fastDiceRoller(n, bit) {
    let v = 1, c = 0;
    for (;;) {
        v *= 2; c = 2 * c + bit();
        if (v >= n) { if (c < n) return c; v -= n; c -= n; }
    }
}
// Knuth and Yao (1976): sample i with probability w[i] / sum(w) for integer weights by walking the discrete
// distribution generating (DDG) tree, one bit per level. At level d the tree has a leaf for i exactly where the
// d-th binary digit of w[i] / S is 1; the digits come from long division, so any rational distribution is
// sampled exactly, with fewer than H + 2 bits on average (H the entropy), the least possible up to that 2.
function knuthYao(w, bit) {
    const S = w.reduce((a, b) => a + b, 0), r = w.slice();
    if (w.some(x => x === S)) return w.indexOf(S);
    let d = 0;                                // the position among the internal nodes at this level
    for (;;) {
        d = 2 * d + bit();
        for (let i = 0; i < w.length; i++) {
            r[i] *= 2;                        // next binary digit of w[i] / S
            const b = r[i] >= S ? 1 : 0;
            if (b) { r[i] -= S; if (d === 0) return i; d--; }
        }
    }
}
// a Bernoulli(p) bit for a dyadic or any real p in [0, 1], comparing a random binary fraction with p digit
// by digit: on average 2 bits
function bernoulli(p, bit) {
    for (;;) {
        p *= 2;
        const pb = p >= 1 ? 1 : 0; p -= pb;
        const b = bit();
        if (b !== pb) return b < pb ? 1 : 0;  // the random fraction is below p exactly when it first differs with a 0
    }
}
// END core
