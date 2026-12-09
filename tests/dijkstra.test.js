'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let graphs = 0, maxStale = 0;
    for (let t = 0; t < 1500; t++) {
        const directed = t % 2 === 0, n = 1 + R(15), m = R(4 * n), E = [];
        for (let e = 0; e < m; e++) E.push([R(n), R(n), R(4) ? R(20) : 0]);
        const adj = C.weightedAdj(n, E, directed), s = R(n);
        // Bellman-Ford: n - 1 rounds of relaxing every edge
        const bf = new Array(n).fill(Infinity); bf[s] = 0;
        for (let k = 0; k < n; k++) for (let u = 0; u < n; u++) for (const [v, w] of adj[u]) if (bf[u] + w < bf[v]) bf[v] = bf[u] + w;
        const d = C.dijkstra(n, adj, s), a = C.dijkstraArray(n, adj, s);
        ok(JSON.stringify(d.dist) === JSON.stringify(bf) && JSON.stringify(a.dist) === JSON.stringify(bf), 'distances');
        for (let v = 0; v < n; v++) if (bf[v] < Infinity) {
            const p = C.pathTo(d.parent, s, v);
            let len = 0;
            for (let i = 1; i < p.length; i++) len += Math.min(...adj[p[i - 1]].filter(([x]) => x === p[i]).map(([, w]) => w));
            ok(p[0] === s && p[p.length - 1] === v && len === bf[v], 'path has the shortest length');
        }
        for (let i = 1; i < d.order.length; i++) ok(d.dist[d.order[i]] >= d.dist[d.order[i - 1]], 'settled in order of distance');
        ok(d.order.length === bf.filter(x => x < Infinity).length, 'settles every reachable vertex once');
        const arcs = adj.reduce((x, l) => x + l.length, 0);
        ok(d.pushes <= arcs + 1 && d.stale === d.pushes - d.order.length, 'at most E + 1 heap entries');
        maxStale = Math.max(maxStale, d.stale);
        const tr = []; C.dijkstra(n, adj, s, tr); ok(tr.length === d.order.length, 'trace');
        graphs++;
    }
    // a negative edge: refused, and the unchecked loop gets it wrong
    const adj = C.weightedAdj(3, [[0, 1, 2], [0, 2, 3], [2, 1, -2]], true);
    let threw = false; try { C.dijkstra(3, adj, 0); } catch (e) { threw = true; }
    ok(threw, 'negative weight refused');
    ok(C.dijkstraUnchecked(3, adj, 0)[1] === 2, 'settles 1 at 2 although 0 -> 2 -> 1 costs 1');
    // big sparse graph
    const n = 200000, E = [];
    for (let i = 1; i < n; i++) E.push([R(i), i, 1 + R(100)]);
    for (let i = 0; i < 3 * n; i++) E.push([R(n), R(n), 1 + R(100)]);
    const t0 = Date.now(), big = C.dijkstra(n, C.weightedAdj(n, E, true), 0), ms = Date.now() - t0;
    ok(big.order.length === n, 'big graph reachable');
    return 'heap and array versions equal Bellman-Ford on ' + graphs + ' random graphs with zero weights, loops and parallel edges, directed and undirected; paths have the shortest length, vertices settle in order of distance, at most E + 1 heap entries (up to ' + maxStale + ' stale ones skipped); a negative edge is refused, and without the check vertex 1 settles at 2 instead of 1; 200,000 vertices and 800,000 edges in ' + ms + ' ms';
};
