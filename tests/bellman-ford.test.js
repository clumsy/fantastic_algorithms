'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the electric car: a 0, c 1, b 2, s 3, in the order of the post's list; one more road from c to b makes a circle; and the appointments
    const car = [[0, 1, 2], [2, 0, -3], [3, 0, 4], [3, 2, 5]], way = C.bellmanFord(4, car, 3);
    ok(way.dist.join() === '2,4,5,0' && way.rounds === 4 && C.bellmanFord(4, [[3, 2, 5], [2, 0, -3], [0, 1, 2], [3, 0, 4]], 3).rounds === 2, 'the car');
    ok(C.bellmanFord(4, [...car, [1, 2, 0]], 3).negativeCycle.slice().sort().join() === '0,1,2', 'the circle');
    ok(C.solveDifferenceConstraints(2, [[0, 1, 5], [1, 0, -3]]) !== null && C.solveDifferenceConstraints(2, [[0, 1, 2], [1, 0, -3]]) === null, 'walls and roof');
    let plain = 0, cyc = 0, spfaSaved = 0, bfWork = 0;
    for (let t = 0; t < 3000; t++) {
        const n = 1 + R(10), m = R(3 * n), E = [], neg = R(3) === 0;
        for (let e = 0; e < m; e++) E.push([R(n), R(n), R(20) - (neg ? 8 : 3)]);
        const s = R(n);
        // reference: Floyd-Warshall, with negative cycles marked as -Infinity on everything they reach
        const D = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => (i === j ? 0 : Infinity)));
        for (const [u, v, w] of E) D[u][v] = Math.min(D[u][v], w);
        for (let k = 0; k < n; k++) for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (D[i][k] + D[k][j] < D[i][j]) D[i][j] = D[i][k] + D[k][j];
        const hasNeg = Array.from({ length: n }, (_, k) => D[k][k] < 0);
        const want = Array.from({ length: n }, (_, v) => { for (let k = 0; k < n; k++) if (hasNeg[k] && D[s][k] < Infinity && D[k][v] < Infinity) return -Infinity; return D[s][v]; });
        const r = C.bellmanFord(n, E, s), mi = C.minusInfinity(n, E, s), sp = C.spfa(n, E, s);
        const reachNeg = want.some(x => x === -Infinity);
        ok(mi.join() === want.join(), 'minus infinity ' + JSON.stringify([E, s, want, mi]));
        ok(!!r.negativeCycle === reachNeg && sp.negativeCycle === reachNeg, 'cycle detection');
        if (r.negativeCycle) {
            const c = r.negativeCycle; let w = 0;
            for (let i = 0; i < c.length; i++) { const a = c[i], b = c[(i + 1) % c.length]; w += Math.min(...E.filter(e => e[0] === a && e[1] === b).map(e => e[2])); }
            ok(w < 0, 'the reported cycle is negative'); cyc++;
        } else {
            ok(r.dist.join() === want.join() && sp.dist.join() === want.join(), 'distances'); plain++;
            bfWork += r.rounds * E.length; spfaSaved += sp.relaxations;
        }
        // potentials make every weight non-negative and keep shortest paths
        const h = C.potentials(n, E);
        ok(!h === hasNeg.some(x => x), 'potentials exist iff no negative cycle anywhere');
        if (h) for (const [u, v, w] of E) ok(w + h[u] - h[v] >= -1e-9, 'reweighted');
    }
    // difference constraints and arbitrage
    const xs = C.solveDifferenceConstraints(3, [[0, 1, 5], [1, 2, -2], [0, 2, 1]]);
    ok(xs && xs[1] - xs[0] <= 5 && xs[2] - xs[1] <= -2 && xs[2] - xs[0] <= 1, 'difference constraints');
    ok(C.solveDifferenceConstraints(2, [[0, 1, 1], [1, 0, -2]]) === null, 'infeasible constraints');
    const arb = C.findArbitrage(['USD', 'EUR', 'GBP'], [[1, 0.9, 0.8], [1.12, 1, 0.88], [1.26, 1.15, 1]]);
    ok(arb && arb.product > 1, 'arbitrage ' + JSON.stringify(arb));
    ok(C.findArbitrage(['A', 'B'], [[1, 2], [0.5, 1]]) === null, 'no arbitrage');
    // a long path in reverse order is Bellman-Ford's worst case: V - 1 full rounds
    const N = 2000, P = Array.from({ length: N - 1 }, (_, i) => [N - 2 - i, N - 1 - i, -1]), rr = C.bellmanFord(N, P, 0);
    ok(rr.dist[N - 1] === -(N - 1) && rr.rounds >= N - 1, 'worst case rounds ' + rr.rounds);
    return 'distances, minus-infinity vertices and negative-cycle detection equal Floyd-Warshall on 3,000 random graphs with negative weights (' + cyc + ' with a reachable negative cycle, each reported cycle checked negative); SPFA agreed and relaxed ' + (100 * spfaSaved / bfWork).toFixed(0) + '% as many edges as plain Bellman-Ford on the rest; Johnson potentials made every weight non-negative; difference constraints and an arbitrage cycle (product ' + arb.product.toFixed(4) + ') were found; a reversed 2,000-vertex path took ' + rr.rounds + ' rounds';
};
