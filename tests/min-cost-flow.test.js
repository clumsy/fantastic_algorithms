'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // assignment against all permutations
    const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms(a.filter((_, j) => j !== i)).map(p => [x, ...p]));
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(6), c = Array.from({ length: n }, () => Array.from({ length: n }, () => R(20)));
        const best = Math.min(...perms([...Array(n).keys()]).map(p => p.reduce((s, j, i) => s + c[i][j], 0)));
        const r = C.assignmentByFlow(c);
        ok(r.cost === best && r.match.length === n, 'assignment ' + r.cost + ' vs ' + best);
    }
    // random networks: conservation, capacities, and no negative cycle left in the residual graph
    for (let t = 0; t < 300; t++) {
        const n = 2 + R(8), F = new C.MinCostFlow(n), edges = [];
        for (let k = 0; k < R(4 * n); k++) { const u = R(n), v = R(n); if (u !== v) { const cap = 1 + R(5); edges.push([F.addEdge(u, v, cap, R(10)), u, v, cap]); } }
        const r = F.run(0, n - 1);
        const bal = new Array(n).fill(0); let c = 0;
        for (const [e, u, v, cap] of edges) { const f = F.flowOn(e); ok(f >= 0 && f <= cap, 'capacity'); bal[u] -= f; bal[v] += f; c += f * F.cost[e]; }
        ok(bal.every((b, v) => v === 0 ? b === -r.flow : v === n - 1 ? b === r.flow : b === 0) && c === r.cost, 'conservation and cost');
        const d = new Array(n).fill(0);                        // Bellman-Ford from a virtual source
        for (let k = 0; k < n; k++) for (let e = 0; e < F.to.length; e++) if (F.cap[e] > 0) { const u = F.to[e ^ 1], v = F.to[e]; if (d[u] + F.cost[e] < d[v]) d[v] = d[u] + F.cost[e]; }
        let neg = false; for (let e = 0; e < F.to.length; e++) if (F.cap[e] > 0 && d[F.to[e ^ 1]] + F.cost[e] < d[F.to[e]]) neg = true;
        ok(!neg, 'optimal: no negative residual cycle');
    }
    const n = 60, c = Array.from({ length: n }, () => Array.from({ length: n }, () => R(1000))), r = C.assignmentByFlow(c);
    {
    // the post's two lorries: 3 for the first, 9 for the second, and nobody on the road from A to B
    const F2 = new C.MinCostFlow(4), id2 = [[0, 1, 1, 1], [0, 2, 1, 5], [1, 2, 1, 1], [1, 3, 1, 5], [2, 3, 1, 1]].map(e => F2.addEdge(...e)), cost2 = []; F2.run(0, 3, 2, p => cost2.push(p.unitCost));
    ok(cost2.join() === '3,9' && id2.map(e => F2.flowOn(e)).join('') === '11011', 'two lorries');
    }
    return '60 x 60 assignment by flow: cost ' + r.cost + ' in 60 shortest paths';
};
