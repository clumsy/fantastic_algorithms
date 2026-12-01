'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const W = [1, 2, 3, 4], tot = 10, exact = W.map((wi, i) => { let p = wi / tot; W.forEach((wj, j) => { if (j !== i) p += (wj / tot) * (wi / (tot - wj)); }); return p; });
    const cA = [0, 0, 0, 0], cE = [0, 0, 0, 0], T = 60000, s = W.map((w, i) => [i, w]);
    for (let t = 0; t < T; t++) { C.aRes(s, 2).forEach(i => cA[i]++); C.aExpJ(s, 2).forEach(i => cE[i]++); }
    exact.forEach((p, i) => { ok(Math.abs(cA[i] / T - p) < 0.01, 'a-res ' + i); ok(Math.abs(cE[i] / T - p) < 0.01, 'a-expj ' + i); });
};
