'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const xs = [4, 7, 13, 16].map(v => 1e12 + v), w = new C.RunningStats(); xs.forEach(x => w.push(x));
    ok(w.variance() === 30, 'welford exact at 1e12'); ok(C.naiveVariance(xs) !== 30, 'naive fails');
    for (let t = 0; t < 300; t++) { const a = Array.from({ length: R(20) }, () => Math.random() * 100), b = Array.from({ length: R(20) }, () => Math.random() * 100);
      const A = new C.RunningStats(), B = new C.RunningStats(), S = new C.RunningStats(); a.forEach(x => { A.push(x); S.push(x); }); b.forEach(x => { B.push(x); S.push(x); });
      const M = C.RunningStats.merge(A, B); ok(M.n === S.n && Math.abs(M.mean - S.mean) < 1e-9 && Math.abs(M.m2 - S.m2) < 1e-6, 'merge'); }
};
