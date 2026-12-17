// BEGIN core
// Bron-Kerbosch: list every maximal clique of a graph. R is the clique being grown, P the vertices that could
// still join it, X those that could but were already used, so each clique is reported once. Pivoting on a vertex u
// of P or X with most neighbours in P skips the branches that start with a neighbour of u: any clique found there
// could add u, so it is found from u or one of its non-neighbours instead. With the pivot the worst case is
// O(3^(n/3)), the number of maximal cliques a graph can have (Moon-Moser).
function graphFromEdges(n, edges) {
    const adj = Array.from({ length: n }, () => new Set());
    for (const [u, v] of edges) if (u !== v) { adj[u].add(v); adj[v].add(u); }
    return adj;
}
function bronKerbosch(adj, pivot = true, stats = null) {
    const out = [];
    const rec = (R, P, X) => {
        if (stats) stats.calls++;
        if (!P.length && !X.length) { out.push(R.slice()); return; }
        let cand = P;
        if (pivot) {
            let best = -1, u = -1;
            for (const w of P.concat(X)) { let c = 0; for (const v of P) if (adj[w].has(v)) c++; if (c > best) { best = c; u = w; } }
            cand = P.filter(v => !adj[u].has(v));
        }
        for (const v of cand) {
            rec(R.concat([v]), P.filter(w => adj[v].has(w)), X.filter(w => adj[v].has(w)));
            P = P.filter(w => w !== v); X = X.concat([v]);
        }
    };
    rec([], adj.map((_, i) => i), []);
    return out;
}
function maximumClique(adj) { return bronKerbosch(adj).reduce((b, c) => (c.length > b.length ? c : b), []); }
function complement(adj) {
    return adj.map((s, u) => new Set(adj.map((_, v) => v).filter(v => v !== u && !s.has(v))));
}
function maximumIndependentSet(adj) { return maximumClique(complement(adj)); }   // a clique of the complement
function moonMoser(k) {                            // k groups of three; edges between groups only: 3^k maximal cliques
    const edges = [];
    for (let u = 0; u < 3 * k; u++) for (let v = u + 1; v < 3 * k; v++) if (Math.floor(u / 3) !== Math.floor(v / 3)) edges.push([u, v]);
    return graphFromEdges(3 * k, edges);
}
// END core
