'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const n = 2 + R(7), E = Array.from({ length: R(3 * n) }, () => [R(n), R(n), R(10)]).filter(([u, v]) => u !== v);
        const g = new C.Dinic(n), ids = E.map(([u, v, c]) => g.addEdge(u, v, c));
        const { flow, side } = g.maxFlow(0, n - 1);
        let cut = Infinity;                       // brute-force minimum cut
        for (let m = 0; m < 1 << n; m++) { if (!(m & 1) || (m >> (n - 1)) & 1) continue; let c = 0; for (const [u, v, w] of E) if ((m >> u & 1) && !(m >> v & 1)) c += w; cut = Math.min(cut, c); }
        ok(flow === cut, 'max flow ' + flow + ' = min cut ' + cut);
        const bal = new Array(n).fill(0);
        E.forEach(([u, v, c], i) => { const f = g.flowOn(ids[i]); ok(f >= 0 && f <= c, 'capacity'); bal[u] -= f; bal[v] += f; });
        for (let v = 1; v < n - 1; v++) ok(bal[v] === 0, 'conservation');
        ok(bal[n - 1] === flow, 'value');
        let c2 = 0; for (const [u, v, w] of E) if (side[u] && !side[v]) c2 += w;
        ok(c2 === flow && side[0] && !side[n - 1], 'returned cut is minimum');
    }
    // unit-capacity bipartite matching: few phases
    const L = 2000, g = new C.Dinic(2 * L + 2), s = 2 * L, t = 2 * L + 1, st = { phases: 0, paths: 0 };
    for (let i = 0; i < L; i++) { g.addEdge(s, i, 1); g.addEdge(L + i, t, 1); for (let k = 0; k < 3; k++) g.addEdge(i, L + R(L), 1); }
    const f = g.maxFlow(s, t, st).flow;
    // Edmonds-Karp finds the same flow, one shortest path at a time
    for (let t = 0; t < 300; t++) {
        const n = 2 + R(12), E = Array.from({ length: R(4 * n) }, () => [R(n), R(n), R(20)]).filter(([u, v]) => u !== v);
        const g2 = new C.Dinic(n); E.forEach(([u, v, c]) => g2.addEdge(u, v, c));
        ok(C.edmondsKarp(n, E, 0, n - 1).flow === g2.maxFlow(0, n - 1).flow, 'Edmonds-Karp agrees');
    }
    const N = 2000, E2 = []; for (let i = 0; i < 20000; i++) { const u = R(N), v = R(N); if (u !== v) E2.push([u, v, 1 + R(100)]); }
    const g3 = new C.Dinic(N), st3 = { phases: 0, paths: 0 }; E2.forEach(([u, v, c]) => g3.addEdge(u, v, c));
    const r3 = g3.maxFlow(0, N - 1, st3), ek = C.edmondsKarp(N, E2, 0, N - 1);
    ok(ek.flow === r3.flow, 'big network');
    {
    // the post's two networks: s, A, B, C, D, t are 0 to 5
    const net = (n, E, t) => { const g = new C.Dinic(n), st = { phases: 0, paths: 0 }; E.forEach(e => g.addEdge(...e)); return { ...g.maxFlow(0, t, st), ...st }; };
    const big = net(6, [[0, 1, 10], [0, 2, 10], [1, 2, 2], [1, 3, 4], [1, 4, 8], [2, 4, 9], [3, 5, 10], [4, 3, 6], [4, 5, 10]], 5);
    ok(big.flow === 19 && big.phases === 2 && [0, 1, 2, 3, 4, 5].filter(v => big.side[v]).join() === '0,2', 'water ' + JSON.stringify(big));
    ok(net(4, [[0, 1, 10], [0, 2, 10], [1, 2, 10], [1, 3, 10], [2, 3, 10]], 3).flow === 20, 'tiny network');
    }
    return 'bipartite 2000 + 2000, 3 edges each: matching ' + f + ' in ' + st.phases + ' phases; a random network of 2000 vertices and ' + E2.length +
        ' edges: flow ' + r3.flow + ', Dinic ' + st3.phases + ' phases and ' + st3.paths + ' paths, Edmonds-Karp ' + ek.augmentations + ' augmentations, each a full BFS';
};
