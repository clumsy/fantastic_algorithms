'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const W = [1, 2, 3, 4], tot = 10, exact = W.map((wi, i) => { let p = wi / tot; W.forEach((wj, j) => { if (j !== i) p += (wj / tot) * (wi / (tot - wj)); }); return p; });
    const cA = [0, 0, 0, 0], cE = [0, 0, 0, 0], T = 60000, s = W.map((w, i) => [i, w]);
    for (let t = 0; t < T; t++) { C.aRes(s, 2).forEach(i => cA[i]++); C.aExpJ(s, 2).forEach(i => cE[i]++); }
    exact.forEach((p, i) => { ok(Math.abs(cA[i] / T - p) < 0.01, 'a-res ' + i); ok(Math.abs(cE[i] / T - p) < 0.01, 'a-expj ' + i); });
    {
    // the post's numbers: the best of w tickets when the random number is 0.5
    ok([1, 2, 3, 4, 40].map(w => (0.5 ** (1 / w)).toFixed(2)).join() === '0.50,0.71,0.79,0.84,0.98' && exact.map(p => (100 * p).toFixed(1)).join() === '23.5,44.1,60.8,71.6', 'the raffle');
    }
};
