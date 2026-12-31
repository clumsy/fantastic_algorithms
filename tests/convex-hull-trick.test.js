'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // envelopes against brute force over the lines
    for (let t = 0; t < 400; t++) {
        const k = 1 + R(30), lines = Array.from({ length: k }, () => [R(41) - 20, R(201) - 100]);
        const H = new C.LineHull(), T = new C.LiChao(-50, 50);
        [...lines].sort((a, b) => b[0] - a[0]).forEach(([m, c]) => H.add(m, c));
        lines.forEach(([m, c]) => T.add(m, c));
        for (let x = -50; x <= 50; x++) {
            const want = Math.min(...lines.map(([m, c]) => m * x + c));
            ok(H.query(x) === want, 'hull at ' + x + ': ' + H.query(x) + ' vs ' + want);
            ok(T.query(x) === want, 'Li Chao at ' + x + ': ' + T.query(x) + ' vs ' + want);
        }
        ok(H.m.length <= k, 'hull size');
    }
    // the frog problem, all three ways
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(60), Cst = R(200);
        const h = Array.from({ length: n }, () => R(1000));
        const inc = [...h].sort((a, b) => a - b);
        const q = C.frogQuadratic(inc, Cst);
        ok(C.frogHull(inc, Cst) === q && C.frogLiChao(inc, Cst) === q, 'sorted frog ' + JSON.stringify([inc, Cst]));
        ok(C.frogLiChao(h, Cst) === C.frogQuadratic(h, Cst), 'unsorted frog ' + JSON.stringify([h, Cst]));
    }
    const h = Array.from({ length: 3000 }, (_, i) => i * 7 + (i % 5)), t0 = Date.now(), a = C.frogQuadratic(h, 1000), t1 = Date.now(), b = C.frogHull(h, 1000), t2 = Date.now();
    ok(a === b, 'large');
    {
    // the post's three firms and the frog on 1 2 4 5
    const taxi = new C.LineHull(); [[2, 0], [1, 4], [0, 6]].forEach(l => taxi.add(...l)); ok(taxi.m.join() === '2,0' && [1, 2, 3, 4, 5].map(x => taxi.query(x)).join() === '2,4,6,6,6', 'three firms ' + taxi.m);
    ok(C.frogQuadratic([1, 2, 4, 5], 4) === 18 && C.frogQuadratic([1, 2, 4], 4) === 13 && C.frogQuadratic([1, 2], 4) === 5, 'the frog');
    }
    return 'envelopes and the frog DP match brute force; 3000 stones: quadratic ' + (t1 - t0) + ' ms, hull ' + (t2 - t1) + ' ms';
};
