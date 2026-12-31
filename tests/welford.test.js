'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const xs = [4, 7, 13, 16].map(v => 1e12 + v), w = new C.RunningStats(); xs.forEach(x => w.push(x));
    ok(w.variance() === 30, 'welford exact at 1e12'); ok(C.naiveVariance(xs) !== 30, 'naive fails');
    for (let t = 0; t < 300; t++) { const a = Array.from({ length: R(20) }, () => Math.random() * 100), b = Array.from({ length: R(20) }, () => Math.random() * 100);
      const A = new C.RunningStats(), B = new C.RunningStats(), S = new C.RunningStats(); a.forEach(x => { A.push(x); S.push(x); }); b.forEach(x => { B.push(x); S.push(x); });
      const M = C.RunningStats.merge(A, B); ok(M.n === S.n && Math.abs(M.mean - S.mean) < 1e-9 && Math.abs(M.m2 - S.m2) < 1e-6, 'merge'); }
    {
    // the post's buses: step by step, the shortcut with large numbers, and two depots
    const day = new C.RunningStats(), sums = []; [4, 7, 13, 16].forEach(x => { day.push(x); sums.push(day.mean + '/' + day.m2); }); ok(sums.join() === '4/0,5.5/4.5,8/42,10/90' && day.variance() === 30, 'four buses: ' + sums);
    ok(C.naiveVariance([4, 7, 13, 16].map(x => x + 1e9)).toFixed(2) === '-170.67' && C.naiveVariance([4, 7, 13, 16].map(x => x + 1e8)).toFixed(2) === '29.33' && C.naiveVariance([4, 7, 13, 16].map(x => x + 1e12)) === 0, 'the shortcut');
    const north = new C.RunningStats(), south = new C.RunningStats(); [4, 7].forEach(x => north.push(x)); [13, 16].forEach(x => south.push(x)); ok(north.m2 === 4.5 && south.mean === 14.5 && C.RunningStats.merge(north, south).m2 === 90, 'two depots');
    }
};
