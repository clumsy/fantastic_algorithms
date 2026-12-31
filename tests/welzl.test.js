'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const covers = (c, P) => P.every(p => Math.hypot(p[0] - c.x, p[1] - c.y) <= c.r + 1e-7);
    const brute = P => {                         // smallest covering circle among those through 1, 2 or 3 points
        let best = P.length === 1 ? { r: 0 } : null;
        for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) {
            const cs = [C.circleFrom2(P[i], P[j])];
            for (let k = j + 1; k < P.length; k++) { const c = C.circleFrom3(P[i], P[j], P[k]); if (c) cs.push(c); }
            for (const c of cs) if (covers(c, P) && (!best || c.r < best.r)) best = c;
        }
        return best;
    };
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(12), grid = t % 3 === 0 ? 4 : 1000;
        const P = Array.from({ length: n }, () => [R(grid), R(grid)]);
        if (t % 7 === 0) for (const p of P) p[1] = 2 * p[0] + 1;       // collinear sets
        const c = C.enclosingCircle(P), b = brute(P);
        ok(covers(c, P), 'covers');
        ok(Math.abs(c.r - b.r) < 1e-6 * (1 + b.r), 'smallest: ' + c.r + ' vs ' + b.r);
        const fr = C.welzlSteps(P), last = fr[fr.length - 1];
        ok(last.line === 7 && Math.abs(last.c.r - b.r) < 1e-6 * (1 + b.r) && covers(last.c, P), 'steps give the smallest circle');
        ok(last.fixed.every(i => Math.abs(Math.hypot(P[i][0] - last.c.x, P[i][1] - last.c.y) - last.c.r) < 1e-6 * (1 + last.c.r)), 'fixed points on the circle');
    }
    const n = 100000, P = Array.from({ length: n }, () => { const a = Math.random() * 2 * Math.PI, r = Math.sqrt(Math.random()); return [r * Math.cos(a), r * Math.sin(a)]; });
    const st = { tests: 0 }, c = C.enclosingCircle(P, st);
    ok(covers(c, P) && c.r <= 1 + 1e-9, 'disk');
    ok(st.tests < 25 * n, 'expected linear ' + st.tests / n);
    {
    // the post's five houses, in hundreds of metres, and the order that needs so many questions
    const village = C.welzlSteps([[2, 5], [8, 5], [5, 3.5], [4, 9], [6, 6]]), mast = village[village.length - 1]; ok(Math.abs(mast.c.x - 5) < 1e-9 && Math.abs(mast.c.y - 6) < 1e-9 && Math.abs(mast.c.r - Math.sqrt(10)) < 1e-9 && [...mast.fixed].sort().join() === '0,1,3' && village.length === 11, 'the mast');
    }
    return 'points in a disk: ' + (st.tests / n).toFixed(2) + ' in-circle tests per point, radius ' + c.r.toFixed(4);
};
