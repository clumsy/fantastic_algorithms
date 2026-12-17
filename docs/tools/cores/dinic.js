// BEGIN core
// Dinic's maximum flow: repeatedly build the level graph of shortest residual
// paths by BFS, then saturate it with a blocking flow found by DFS, skipping
// dead edges with a per-vertex pointer. O(V^2 E) in general, O(E sqrt V) on
// unit-capacity bipartite graphs.
class Dinic {
    constructor(n) { this.n = n; this.head = new Array(n).fill(-1); this.to = []; this.cap = []; this.next = []; }
    addEdge(u, v, c) {                             // edge i and its reverse i ^ 1
        this.to.push(v, u); this.cap.push(c, 0);
        this.next.push(this.head[u], this.head[v]);
        this.head[u] = this.to.length - 2; this.head[v] = this.to.length - 1;
        return this.to.length - 2;
    }
    maxFlow(s, t, stats = null) {
        const n = this.n, level = new Int32Array(n), it = new Int32Array(n);
        let flow = 0;
        const bfs = () => {
            level.fill(-1); level[s] = 0;
            const q = [s];
            for (let i = 0; i < q.length; i++) for (let e = this.head[q[i]]; e >= 0; e = this.next[e])
                if (this.cap[e] > 0 && level[this.to[e]] < 0) { level[this.to[e]] = level[q[i]] + 1; q.push(this.to[e]); }
            return level[t] >= 0;
        };
        const dfs = (v, f) => {                    // push up to f along level-increasing edges
            if (v === t) return f;
            for (; it[v] >= 0; it[v] = this.next[it[v]]) {
                const e = it[v], w = this.to[e];
                if (this.cap[e] > 0 && level[w] === level[v] + 1) {
                    const d = dfs(w, Math.min(f, this.cap[e]));
                    if (d > 0) { this.cap[e] -= d; this.cap[e ^ 1] += d; return d; }
                }
            }
            return 0;
        };
        while (bfs()) {
            if (stats) stats.phases++;
            for (let v = 0; v < n; v++) it[v] = this.head[v];
            let f;
            while ((f = dfs(s, Infinity)) > 0) { flow += f; if (stats) stats.paths++; }
        }
        // minimum cut: the vertices still reachable from s
        const side = new Uint8Array(n); side[s] = 1; const q = [s];
        for (let i = 0; i < q.length; i++) for (let e = this.head[q[i]]; e >= 0; e = this.next[e])
            if (this.cap[e] > 0 && !side[this.to[e]]) { side[this.to[e]] = 1; q.push(this.to[e]); }
        return { flow, side };
    }
    flowOn(e) { return this.cap[e ^ 1]; }          // flow currently on edge e (as returned by addEdge)
}
// Edmonds-Karp, for comparison: augment along one shortest residual path (BFS) at a time, O(V E^2).
function edmondsKarp(n, edges, s, t) {           // edges: [u, v, capacity]; returns { flow, augmentations }
    const g = new Dinic(n); for (const [u, v, c] of edges) g.addEdge(u, v, c);
    let flow = 0, augmentations = 0;
    for (;;) {
        const prev = new Int32Array(n).fill(-1); prev[s] = -2; const q = [s];
        for (let i = 0; i < q.length && prev[t] === -1; i++) for (let e = g.head[q[i]]; e >= 0; e = g.next[e])
            if (g.cap[e] > 0 && prev[g.to[e]] === -1) { prev[g.to[e]] = e; q.push(g.to[e]); }
        if (prev[t] === -1) return { flow, augmentations };
        let f = Infinity; for (let v = t; v !== s; v = g.to[prev[v] ^ 1]) f = Math.min(f, g.cap[prev[v]]);
        for (let v = t; v !== s; v = g.to[prev[v] ^ 1]) { g.cap[prev[v]] -= f; g.cap[prev[v] ^ 1] += f; }
        flow += f; augmentations++;
    }
}
// END core
