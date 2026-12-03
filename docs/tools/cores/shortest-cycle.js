// BEGIN core
// The shortest cycle (girth) of an undirected, unweighted graph: a BFS from
// every vertex; any edge between two vertices of the BFS tree that is not a tree
// edge closes a cycle of length dist[u] + dist[v] + 1. The minimum over all
// starting vertices is exact. O(VE).
function shortestCycle(n, edges) {
    const adj = Array.from({ length: n }, () => []);
    edges.forEach(([u, v], i) => { adj[u].push([v, i]); adj[v].push([u, i]); });
    let best = Infinity, bestCycle = null;
    const dist = new Int32Array(n), par = new Int32Array(n), parEdge = new Int32Array(n);
    for (let s = 0; s < n; s++) {
        dist.fill(-1); dist[s] = 0; par[s] = -1; parEdge[s] = -1;
        const q = [s];
        for (let qi = 0; qi < q.length; qi++) {
            const u = q[qi];
            if (2 * dist[u] + 1 >= best) break;      // nothing shorter can come from here on
            for (const [v, i] of adj[u]) {
                if (i === parEdge[u]) continue;
                if (dist[v] < 0) { dist[v] = dist[u] + 1; par[v] = u; parEdge[v] = i; q.push(v); }
                else if (dist[u] + dist[v] + 1 < best) {
                    best = dist[u] + dist[v] + 1;
                    const a = [], b = [];                // walk both ends up to s
                    for (let x = u; x >= 0; x = par[x]) a.push(x);
                    for (let x = v; x >= 0; x = par[x]) b.push(x);
                    bestCycle = { s, a, b };
                }
            }
        }
    }
    if (best === Infinity) return { length: Infinity, cycle: null };
    // the two tree paths may share a tail above their meeting point; cut it off
    const { a, b } = bestCycle, inA = new Map(a.map((x, i) => [x, i]));
    let j = 0; while (!inA.has(b[j])) j++;
    const cycle = a.slice(0, inA.get(b[j]) + 1).concat(b.slice(0, j).reverse());
    return { length: best, cycle };
}
// END core
