'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 400; t++) {
        const n = 2 + R(40), g = t % 3 === 0 ? 5 : 1000, P = Array.from({ length: n }, () => [R(g), R(g)]);
        let best = Infinity;
        for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) best = Math.min(best, Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]));
        const r = C.closestPair(P);
        ok(r.distance === best, 'distance ' + r.distance + ' vs ' + best);
        const [a, b] = r.pair; ok(a !== b && Math.hypot(P[a][0] - P[b][0], P[a][1] - P[b][1]) === best, 'pair');
    }
    ok(C.closestPair([[1, 1]]).pair === null, 'one point');
    const n = 200000, P = Array.from({ length: n }, () => [Math.random(), Math.random()]), st = { distances: 0 };
    C.closestPair(P, st);
    return '2e5 random points: ' + (st.distances / n).toFixed(1) + ' distance computations per point';
};
