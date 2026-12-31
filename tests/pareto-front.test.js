'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const same = (a, b) => a.slice().sort((x, y) => x - y).join() === b.slice().sort((x, y) => x - y).join();
    for (let t = 0; t < 800; t++) {
        const n = R(40), g = t % 2 ? 4 : 50;
        const P2 = Array.from({ length: n }, () => [R(g), R(g)]), P3 = Array.from({ length: n }, () => [R(g), R(g), R(g)]);
        ok(same(C.pareto2d(P2), C.paretoBrute(P2)), '2d ' + JSON.stringify(P2));
        ok(same(C.pareto3d(P3), C.paretoBrute(P3)), '3d ' + JSON.stringify(P3));
    }
    const n = 1e6, P = Array.from({ length: n }, () => [Math.random(), Math.random(), Math.random()]);
    const k3 = C.pareto3d(P).length, k2 = C.pareto2d(P.map(p => [p[0], p[1]])).length;
    {
    // the post's five laptops, and how many are left of two hundred and of a million
    ok(C.pareto2d([[9, 2], [7, 5], [6, 4], [3, 8], [2, 6]]).slice().sort().join() === '0,1,3', 'five laptops');
    const harm = n => { let s = 0; for (let i = 1; i <= n; i++) s += 1 / i; return s; }; ok(harm(200).toFixed(1) === '5.9' && harm(1e6).toFixed(1) === '14.4', 'records');
    }
    return '1e6 random points: ' + k2 + ' on the 2D skyline (ln n = ' + Math.log(n).toFixed(1) + '), ' + k3 + ' in 3D (ln² n / 2 = ' + (Math.log(n) ** 2 / 2).toFixed(0) + ')';
};
