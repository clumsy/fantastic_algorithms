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
    {
    // the post's eight customers, with the tills it names
    const pass = [[2, 8], [3, 8], [4, 8], [1, 6], [1, 8], [6, 5], [6, 7], [1, 5]], q1 = Array(9).fill(0), q2 = Array(9).fill(0), went = [];
    for (const [a, b] of pass) { q1[a]++; const t = q2[b] < q2[a] ? b : a; q2[t]++; went.push(t); }
    ok(went.join('') === '23418675' && Math.max(...q1) === 3 && q1.slice(1).filter(v => !v).length === 3 && Math.max(...q2) === 1, 'eight customers ' + went.join(''));
    }
    return 'max load for 1e5 balls in 1e5 bins: d=1 ' + m1 + ', d=2 ' + m2 + ', d=3 ' + m3;
};
