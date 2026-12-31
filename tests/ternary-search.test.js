'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) { const c = Math.random() * 10 - 5, f = x => -((x - c) ** 2);
      ok(Math.abs(C.ternaryMax(f, -10, 10, 1e-7).x - c) < 1e-6 && Math.abs(C.goldenMax(f, -10, 10, 1e-7).x - c) < 1e-6, 'peak');
      const n = 1 + R(40), p = R(n), a = Array.from({ length: n }, (_, i) => (i <= p ? i : 2 * p - i)); ok(C.peakIndex(a) === p, 'peak index'); }
    {
    // the post's path: whole kilometres with Fibonacci numbers, then how many measurements within a metre
    const high = x => x < 15 ? 300 + 50 * x : 1050 - 40 * (x - 15), F = [1, 2, 3, 5, 8, 13, 21]; let from = 0, to = 21; const been = new Set(), left = [];
    while (to - from > 2) { const k = F.indexOf(to - from), a = from + F[k - 2], b = from + F[k - 1]; been.add(a).add(b); if (high(a) < high(b)) from = a; else to = b; left.push(from + '-' + to); }
    ok(left.join() === '8-21,13-21,13-18,13-16,14-16' && been.size === 6, 'the path: ' + left + ' after ' + been.size);
    const near = C.goldenMax(high, 0, 21, 0.001), thirds = C.ternaryMax(high, 0, 21, 0.001); ok(near.evals === 23 && thirds.evals === 50 && Math.abs(near.x - 15) < 0.001, 'measurements: ' + near.evals + ' and ' + thirds.evals);
    }
};
