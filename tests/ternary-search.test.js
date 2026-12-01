'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) { const c = Math.random() * 10 - 5, f = x => -((x - c) ** 2);
      ok(Math.abs(C.ternaryMax(f, -10, 10, 1e-7).x - c) < 1e-6 && Math.abs(C.goldenMax(f, -10, 10, 1e-7).x - c) < 1e-6, 'peak');
      const n = 1 + R(40), p = R(n), a = Array.from({ length: n }, (_, i) => (i <= p ? i : 2 * p - i)); ok(C.peakIndex(a) === p, 'peak index'); }
};
