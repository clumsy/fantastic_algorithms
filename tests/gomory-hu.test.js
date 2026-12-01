'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const bruteCut = (n, E, s, t) => { let best = Infinity; for (let m = 0; m < 1 << n; m++) { if (!(m >> s & 1) || (m >> t & 1)) continue; let c = 0; for (const [u, v, w] of E) if (((m >> u) & 1) !== ((m >> v) & 1)) c += w; best = Math.min(best, c); } return best; };
    for (let g = 0; g < 80; g++) {
        const n = 2 + R(7), E = [];
        for (let i = 1; i < n; i++) E.push([i, R(i), 1 + R(5)]);
        for (let e = 0; e < R(2 * n); e++) { const u = R(n), v = R(n); if (u !== v) E.push([u, v, 1 + R(5)]); }
        const tree = C.gomoryHu(n, E);
        // cut tree: removing tree edge s - parent[s] splits the vertices into a minimum s-parent[s] cut of the graph
        for (let s = 1; s < n; s++) {
            const adj = Array.from({ length: n }, () => []);
            for (let x = 1; x < n; x++) if (x !== s) { adj[x].push(tree.parent[x]); adj[tree.parent[x]].push(x); }
            const side = new Uint8Array(n); side[s] = 1; const q = [s];
            for (let i = 0; i < q.length; i++) for (const y of adj[q[i]]) if (!side[y]) { side[y] = 1; q.push(y); }
            let c = 0; for (const [u, v, w] of E) if (side[u] !== side[v]) c += w;
            ok(!side[tree.parent[s]] && c === tree.weight[s] && c === bruteCut(n, E, s, tree.parent[s]), 'tree edge is a minimum cut');
        }
        for (let s = 0; s < n; s++) for (let t = s + 1; t < n; t++) {
            const cut = bruteCut(n, E, s, t);
            ok(C.maxFlow(n, E, s, t).flow === cut, 'max flow = min cut');
            ok(C.treeMinCut(tree, s, t) === cut, 'tree path minimum');
        }
    }
};
