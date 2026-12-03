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
    return '1e6 random points: ' + k2 + ' on the 2D skyline (ln n = ' + Math.log(n).toFixed(1) + '), ' + k3 + ' in 3D (ln² n / 2 = ' + (Math.log(n) ** 2 / 2).toFixed(0) + ')';
};
