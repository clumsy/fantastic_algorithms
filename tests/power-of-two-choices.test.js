'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const n = 100000, max = d => { const l = C.throwBalls(n, n, d); ok(l.reduce((a, b) => a + b, 0) === n, 'all balls placed'); return Math.max(...l); };
    const m1 = max(1), m2 = max(2), m3 = max(3);
    ok(m1 >= 6 && m1 <= 11, 'one choice ' + m1);
    ok(m2 >= 3 && m2 <= 5, 'two choices ' + m2);
    ok(m3 <= m2, 'three choices ' + m3);
    const h = C.loadHistogram([0, 2, 2, 3]);
    ok(h.join() === '1,0,2,1', 'histogram');
    return 'max load for 1e5 balls in 1e5 bins: d=1 ' + m1 + ', d=2 ' + m2 + ', d=3 ' + m3;
};
