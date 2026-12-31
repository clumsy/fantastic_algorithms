'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 150; t++) { const n = 1 + R(40), a = Array.from({ length: n }, () => R(20)), W = new C.WaveletTree(a);
      for (let q = 0; q < 20; q++) { const l = R(n), r = l + 1 + R(n - l), s = a.slice(l, r).sort((x, y) => x - y), k = R(r - l), x = R(22) - 1;
        ok(W.kth(l, r, k) === s[k], 'kth'); ok(W.countLE(l, r, x) === s.filter(v => v <= x).length, 'count'); } }
    {
    // the post's eight days: the middle one of days 2 to 6, and the way to it
    const march = new C.WaveletTree([7, 2, 5, 8, 6, 3, 1, 4], 1, 8), way = []; ok(march.kth(1, 6, 2, way) === 5 && way.map(p => (p.r - p.l) + '/' + p.inLeft).join() === '5/2,3/2,2/1' && march.countLE(1, 6, 4) === 2, 'the middle temperature: ' + JSON.stringify(way));
    }
};
