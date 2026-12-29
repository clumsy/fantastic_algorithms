'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let graphs = 0, maxStale = 0, harmed = 0;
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
        // the broken loop of the demo: harmless with the closest first, and with the oldest first never too short, but often too long
        const tb = [], b = C.dijkstraBroken(n, adj, s, true, tb);
        ok(JSON.stringify(C.trueDistances(n, adj, s).dist) === JSON.stringify(bf) && JSON.stringify(C.dijkstraBroken(n, adj, s, false).dist) === JSON.stringify(bf), 'nothing broken');
        ok(b.dist.every((x, v) => x >= bf[v]) && tb.length === tr.length && b.dist.every((x, v) => x === bf[v] || tb.some(y => y.d > bf[y.u])), 'a wrong distance comes from a vertex settled too early');
        if (b.dist.some((x, v) => x !== bf[v])) harmed++;
        graphs++;
    }
    // a negative edge: refused, and the unchecked loop gets it wrong
    const adj = C.weightedAdj(3, [[0, 1, 2], [0, 2, 3], [2, 1, -2]], true);
    let threw = false; try { C.dijkstra(3, adj, 0); } catch (e) { threw = true; }
    ok(threw, 'negative weight refused');
    ok(harmed > graphs / 10, 'the oldest first does harm');
    const tn = [], neg = C.weightedAdj(4, [[0, 1, 2], [0, 2, 3], [2, 1, -2], [1, 3, 1]], true), bn = C.dijkstraBroken(4, neg, 0, false, tn);
    ok(tn[1].u === 1 && tn[1].d === 2 && C.trueDistances(4, neg, 0).dist[1] === 1, 'settles 1 at 2 although 0 -> 2 -> 1 costs 1');
    ok(bn.dist[3] === 3 && C.trueDistances(4, neg, 0).dist[3] === 2, 'and what comes after 1 stays wrong');
    ok(C.trueDistances(2, C.weightedAdj(2, [[0, 1, -1]], false), 0) === null, 'no shortest path with a negative cycle');
    // the demo's graph, s a b c d e t: with the oldest first, b is settled at 5 instead of 3, and t gets 14 instead of 10
    const td = [], demo = C.weightedAdj(7, [[0, 1, 2], [0, 2, 5], [0, 3, 9], [1, 2, 1], [1, 4, 7], [2, 3, 3], [2, 4, 2], [3, 5, 2], [4, 5, 2], [4, 6, 5], [5, 6, 6]], false);
    ok(C.dijkstraBroken(7, demo, 0, true, td).dist[6] === 14 && td[2].u === 2 && td[2].d === 5 && C.dijkstra(7, demo, 0).dist[6] === 10, 'the demo, broken');
    // the post's list for the same net: who burns when, what is new on the list, and ten times written down, three of them old
    const tl = [], dl = C.dijkstra(7, demo, 0, tl);
    ok(tl.map(x => 'sabcdet'[x.u] + x.d + ':' + x.relaxed.map(v => 'sabcdet'[v] + x.dist[v]).sort().join(' ')).join(', ') === 's0:a2 b5 c9, a2:b3 d9, b3:c6 d5, d5:e7 t10, c6:, e7:, t10:', 'the list');
    ok(dl.pushes === 10 && dl.stale === 3 && C.pathTo(dl.parent, 0, 6).map(v => 'sabcdet'[v]).join('') === 'sabdt', 'old times and the way');
    // big sparse graph
    const n = 200000, E = [];
    for (let i = 1; i < n; i++) E.push([R(i), i, 1 + R(100)]);
    for (let i = 0; i < 3 * n; i++) E.push([R(n), R(n), 1 + R(100)]);
    const t0 = Date.now(), big = C.dijkstra(n, C.weightedAdj(n, E, true), 0), ms = Date.now() - t0;
    ok(big.order.length === n, 'big graph reachable');
    return 'heap and array versions equal Bellman-Ford on ' + graphs + ' random graphs with zero weights, loops and parallel edges, directed and undirected; paths have the shortest length, vertices settle in order of distance, at most E + 1 heap entries (up to ' + maxStale + ' stale ones skipped); a negative edge is refused, and without the check vertex 1 settles at 2 instead of 1; taking the oldest entry instead of the closest gave wrong distances on ' + harmed + ' of the graphs; 200,000 vertices and 800,000 edges in ' + ms + ' ms';
};
