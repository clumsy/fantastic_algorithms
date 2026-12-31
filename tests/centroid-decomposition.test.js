'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const randomTree = (n, kind) => { const adj = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) { const p = kind === 0 ? R(v) : kind === 1 ? v - 1 : Math.max(0, v - 1 - R(3)); adj[p].push(v); adj[v].push(p); } return adj; };
    const bfs = (adj, s) => { const d = new Array(adj.length).fill(-1); d[s] = 0; const q = [s]; for (let i = 0; i < q.length; i++) for (const w of adj[q[i]]) if (d[w] < 0) { d[w] = d[q[i]] + 1; q.push(w); } return d; };
    let deepest = 0;
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(120), adj = randomTree(n, R(3)), T = C.centroidTree(adj);
        const depthOf = v => { let k = 0; for (let c = v; T.cparent[c] >= 0; c = T.cparent[c]) k++; return k; };
        const maxDepth = Math.max(...Array.from({ length: n }, (_, v) => depthOf(v)));
        ok(maxDepth <= Math.log2(n), 'centroid tree depth ' + maxDepth + ' for n = ' + n);
        deepest = Math.max(deepest, maxDepth);
        // distances to centroid ancestors are tree distances
        for (let v = 0; v < n; v += 7) { const d = bfs(adj, v); for (let c = v; c >= 0; c = T.cparent[c]) ok(T.dist[v][T.level[c]] === d[c], 'distance to an ancestor centroid'); }
        // nearest marked vertex against BFS from every marked vertex
        const N = new C.NearestMarked(adj), marked = [];
        for (let q = 0; q < 40; q++) {
            if (R(2) || !marked.length) { const v = R(n); marked.push(v); N.mark(v); }
            const v = R(n), d = bfs(adj, v);
            ok(N.query(v) === Math.min(...marked.map(m => d[m])), 'nearest marked');
        }
        // pairs within distance k
        const k = R(8);
        let want = 0; for (let a = 0; a < n; a++) { const d = bfs(adj, a); for (let b = a + 1; b < n; b++) if (d[b] <= k) want++; }
        ok(C.pairsWithin(adj, k) === want, 'pairs within ' + k);
    }
    {
    // the post's seven villages, A to G
    const seven = Array.from({ length: 7 }, () => []); for (const [a, b] of [[0, 1], [1, 2], [2, 3], [3, 4], [2, 5], [5, 6]]) { seven[a].push(b); seven[b].push(a); }
    ok(C.pairsWithin(seven, 3) === 18 && C.pairsWithin(seven, 2) === 12 && C.centroidTree(seven).cparent[2] === -1, 'seven villages');
    }
    return 'nearest marked vertex and pairs within distance k match BFS on 200 random trees (random, paths, caterpillars); centroid trees at most log2 n deep (deepest ' + deepest + ')';
};
