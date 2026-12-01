'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 150; t++) { const n = 1 + R(40), a = Array.from({ length: n }, () => R(20)), W = new C.WaveletTree(a);
      for (let q = 0; q < 20; q++) { const l = R(n), r = l + 1 + R(n - l), s = a.slice(l, r).sort((x, y) => x - y), k = R(r - l), x = R(22) - 1;
        ok(W.kth(l, r, k) === s[k], 'kth'); ok(W.countLE(l, r, x) === s.filter(v => v <= x).length, 'count'); } }
};
