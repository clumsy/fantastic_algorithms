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
        if (n >= 4) {                              // the top-level split finds the same distance
            const s = C.closestSplit(P), [u, v] = s.pair;
            ok(s.distance === best && Math.hypot(P[u][0] - P[v][0], P[u][1] - P[v][1]) === best, 'split ' + s.distance + ' vs ' + best);
            ok(s.strip.every(i => Math.abs(P[i][0] - s.midX) < s.d), 'strip');
        }
    }
    ok(C.closestPair([[1, 1]]).pair === null, 'one point');
    const n = 200000, P = Array.from({ length: n }, () => [Math.random(), Math.random()]), st = { distances: 0 };
    C.closestPair(P, st);
    {
    // the post's eight ships
    const ships = [[1, 7], [3, 2], [6, 6], [8, 2], [10, 4], [13, 8], [15, 3], [17, 6]], sp = C.closestSplit(ships);
    ok(C.closestPair(ships).distance === Math.sqrt(8) && sp.left.distance.toFixed(1) === '4.5' && sp.right.distance.toFixed(1) === '3.6' && [...sp.strip].sort().join() === '2,3,4', 'eight ships ' + sp.strip);
    }
    return '2e5 random points: ' + (st.distances / n).toFixed(1) + ' distance computations per point';
};
