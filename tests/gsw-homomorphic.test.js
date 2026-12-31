'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rnd = C.seeded(21), P = C.gswParams(), K = C.gswKeygen(P, rnd);
    const enc = mu => C.gswEncrypt(P, K.A, mu, rnd), dec = X => C.gswDecrypt(P, X, K.v), noise = (X, mu) => C.gswNoise(P, X, K.v, mu);
    // fresh ciphertexts decrypt, and their error is a sum of about m / 2 small errors
    const fresh = [];
    for (let t = 0; t < 12; t++) { const mu = t & 1, X = enc(mu); ok(dec(X) === mu, 'fresh'); fresh.push(noise(X, mu)); }
    // the gadget: G^-1(C) G = C
    const X = enc(1), D = C.bitDecompose(P, X);
    ok(D.every((d, r) => X[r].every((x, c) => { let s = 0; for (let b = 0; b < P.l; b++) s += d[c * P.l + b] * 2 ** b; return s === x; })), 'bit decomposition');
    // all gates on all inputs
    const E = [enc(0), enc(1)];
    for (const a of [0, 1]) for (const b of [0, 1]) {
        ok(dec(C.gswMul(P, E[a], E[b])) === (a & b), 'AND ' + [a, b]);
        ok(dec(C.gswNand(P, E[a], E[b])) === 1 - (a & b), 'NAND ' + [a, b]);
        ok(dec(C.gswAdd(P, C.gswMul(P, E[a], E[b]), C.gswNot(P, C.gswMul(P, E[a], E[b])))) === 1, 'x + not x');
    }
    // depth: a balanced tree of ANDs multiplies the error at every level, a left-to-right chain with fresh right operands
    // only adds to it (the error of G^-1(C1) C2 is G^-1(C1) e2 + mu2 e1)
    const tree = [], chain = [];
    let level = [enc(1), enc(1), enc(1), enc(1), enc(1), enc(1), enc(1), enc(1)];
    while (level.length > 1) { const nx = []; for (let i = 0; i < level.length; i += 2) nx.push(C.gswMul(P, level[i], level[i + 1])); level = nx; tree.push(noise(level[0], 1)); ok(dec(level[0]) === 1, 'tree level'); }
    let acc = enc(1);
    for (let i = 1; i <= 24; i++) { acc = C.gswMul(P, acc, enc(1)); if (i % 6 === 0) { chain.push(noise(acc, 1)); ok(dec(acc) === 1, 'chain ' + i); } }
    ok(chain[3] < 6 * chain[0] && tree[2] > 50 * tree[0] / 10, 'chain grows additively, tree multiplicatively: ' + chain + ' / ' + tree);
    // a 2-bit comparator a > b on encrypted bits. The two cases are exclusive, so OR is addition:
    // gt = a1 (1 - b1) + xnor(a1, b1) a0 (1 - b0), each product evaluated with a fresh ciphertext on the right
    const neg = X => X.map(r => r.map(x => C.mod(-x, P.q)));
    let deepest = 0;
    const gt = (a1, a0, b1, b0) => {
        const xnor = C.gswNot(P, C.gswAdd(P, C.gswAdd(P, a1, b1), neg(C.gswMul(P, C.gswAdd(P, a1, a1), b1))));
        const out = C.gswAdd(P, C.gswMul(P, a1, C.gswNot(P, b1)), C.gswMul(P, C.gswMul(P, xnor, a0), C.gswNot(P, b0)));
        return out;
    };
    for (let a = 0; a < 4; a++) for (let b = 0; b < 4; b++) { const g = gt(enc(a >> 1), enc(a & 1), enc(b >> 1), enc(b & 1)), want = a > b ? 1 : 0; ok(dec(g) === want, 'comparator ' + [a, b]); deepest = Math.max(deepest, noise(g, want)); }
    {
    // the post's secret pair (1, 3) on a clock of ten: two locked ones, a locked zero, and their products
    const v2 = [1, 3], open2 = M => M.map(r => (r[0] * v2[0] + r[1] * v2[1]) % 10).join(), times = (A, B) => A.map(r => [0, 1].map(j => (r[0] * B[0][j] + r[1] * B[1][j]) % 10)), one = [[4, 9], [7, 2]], uno = [[8, 1], [0, 1]], zero = [[1, 3], [4, 2]];
    ok([one, uno, zero, times(one, uno), times(one, zero), times(zero, uno)].map(open2).join(' ') === '1,3 1,3 0,0 1,3 0,0 0,0' && JSON.stringify(times(one, zero)) === '[[0,0],[5,5]]', 'secret pair');
    }
    return 'fresh ciphertexts (n = 24, q = 2^30, N = 750) decrypted, with errors up to ' + Math.max(...fresh) + '; AND, NAND and NOT were correct on all inputs; a balanced tree of ANDs had errors ' + tree.join(', ') + ' at depths 1 to 3, while a chain of 24 ANDs with fresh right operands had ' + chain.join(', ') + ' after 6, 12, 18 and 24, against a limit of ' + (P.q / 8).toLocaleString('en-US') + '; an encrypted 2-bit comparator matched a > b on all 16 inputs, with errors up to ' + deepest.toLocaleString('en-US');
};
