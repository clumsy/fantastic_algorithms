// BEGIN core
// Max flow (Dinic) and Gusfield's construction of the Gomory-Hu tree: n - 1
// max-flow computations give a tree whose path minimum is the min cut between
// any two vertices, and whose edges are themselves minimum cuts of the graph.
function maxFlow(n, edges, s, t) {               // undirected edges [u, v, capacity]
    const head = new Array(n).fill(-1), to = [], cap = [], next = [];
    const add = (u, v, c) => { to.push(v); cap.push(c); next.push(head[u]); head[u] = to.length - 1; };
    for (const [u, v, c] of edges) { add(u, v, c); add(v, u, c); }
    let flow = 0;
    const level = new Int32Array(n), it = new Int32Array(n);
    const bfs = () => { level.fill(-1); level[s] = 0; const q = [s]; for (let i = 0; i < q.length; i++) for (let e = head[q[i]]; e >= 0; e = next[e]) if (cap[e] > 0 && level[to[e]] < 0) { level[to[e]] = level[q[i]] + 1; q.push(to[e]); } return level[t] >= 0; };
    const dfs = (v, f) => { if (v === t) return f; for (; it[v] >= 0; it[v] = next[it[v]]) { const e = it[v], w = to[e]; if (cap[e] > 0 && level[w] === level[v] + 1) { const d = dfs(w, Math.min(f, cap[e])); if (d > 0) { cap[e] -= d; cap[e ^ 1] += d; return d; } } } return 0; };
    while (bfs()) { for (let v = 0; v < n; v++) it[v] = head[v]; let f; while ((f = dfs(s, Infinity)) > 0) flow += f; }
    // the source side of a minimum cut: vertices still reachable in the residual graph
    const side = new Uint8Array(n); side[s] = 1; const q = [s];
    for (let i = 0; i < q.length; i++) for (let e = head[q[i]]; e >= 0; e = next[e]) if (cap[e] > 0 && !side[to[e]]) { side[to[e]] = 1; q.push(to[e]); }
    return { flow, side };
}

function gomoryHu(n, edges, trace = null) {
    const parent = new Array(n).fill(0), weight = new Array(n).fill(0);
    for (let s = 1; s < n; s++) {
        const t = parent[s], { flow, side } = maxFlow(n, edges, s, t);
        weight[s] = flow;
        if (trace) trace.push({ s, t, flow });
        // vertices on s's side that hung off t now hang off s
        for (let v = 0; v < n; v++) if (v !== s && side[v] && parent[v] === t) parent[v] = s;
        // if t's own parent is on s's side, s takes t's place in the tree
        if (t !== 0 && side[parent[t]]) { parent[s] = parent[t]; parent[t] = s; weight[s] = weight[t]; weight[t] = flow; }
    }
    return { parent, weight };               // tree edges s - parent[s] with weight[s], for s >= 1
}

function treeMinCut(tree, u, v) {             // minimum weight on the tree path between u and v
    const { parent, weight } = tree, n = parent.length;
    const adj = Array.from({ length: n }, () => []);
    for (let s = 1; s < n; s++) { adj[s].push([parent[s], weight[s]]); adj[parent[s]].push([s, weight[s]]); }
    const best = new Array(n).fill(null); best[u] = Infinity; const q = [u];
    for (let i = 0; i < q.length; i++) for (const [w, c] of adj[q[i]]) if (best[w] === null) { best[w] = Math.min(best[q[i]], c); q.push(w); }
    return best[v];
}
// END core
