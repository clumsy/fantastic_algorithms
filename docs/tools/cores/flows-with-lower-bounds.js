// BEGIN core
// Flows where every edge must carry at least lo and at most hi. Send lo along each edge up front: that leaves some
// vertices with surplus and others with deficit. A new source feeds every surplus, every deficit drains into a new
// sink, and the remaining capacities are hi - lo. A feasible flow exists exactly when the maximum flow from the new
// source saturates all its edges; adding the lower bounds back gives it. One max-flow call, here Dinic's.
class Flow {
    constructor(n) { this.n = n; this.head = new Array(n).fill(-1); this.to = []; this.cap = []; this.next = []; }
    addEdge(u, v, c) { this.to.push(v, u); this.cap.push(c, 0); this.next.push(this.head[u], this.head[v]); this.head[u] = this.to.length - 2; this.head[v] = this.to.length - 1; return this.to.length - 2; }
    maxFlow(s, t, limit = Infinity) {                // stops once limit units have been sent
        const n = this.n, level = new Int32Array(n), it = new Int32Array(n); let flow = 0;
        const bfs = () => { level.fill(-1); level[s] = 0; const q = [s]; for (let i = 0; i < q.length; i++) for (let e = this.head[q[i]]; e >= 0; e = this.next[e]) if (this.cap[e] > 0 && level[this.to[e]] < 0) { level[this.to[e]] = level[q[i]] + 1; q.push(this.to[e]); } return level[t] >= 0; };
        const dfs = (v, f) => { if (v === t) return f; for (; it[v] >= 0; it[v] = this.next[it[v]]) { const e = it[v], w = this.to[e]; if (this.cap[e] > 0 && level[w] === level[v] + 1) { const d = dfs(w, Math.min(f, this.cap[e])); if (d > 0) { this.cap[e] -= d; this.cap[e ^ 1] += d; return d; } } } return 0; };
        while (flow < limit && bfs()) { for (let v = 0; v < n; v++) it[v] = this.head[v]; let f; while (flow < limit && (f = dfs(s, limit - flow)) > 0) flow += f; }
        return flow;
    }
}
// edges: [u, v, lo, hi]. With s and t, any amount of at least 0 may leave s and enter t (through an edge t -> s);
// without them it is a circulation. Returns the flow on each edge, or null if the bounds cannot all be met.
function feasibleFlow(n, edges, s = -1, t = -1) {
    const S = n, T = n + 1, g = new Flow(n + 2), excess = new Array(n).fill(0);
    const ids = edges.map(([u, v, lo, hi]) => { excess[v] += lo; excess[u] -= lo; return g.addEdge(u, v, hi - lo); });
    if (s >= 0) g.addEdge(t, s, Infinity);
    let need = 0;
    for (let v = 0; v < n; v++) { if (excess[v] > 0) { g.addEdge(S, v, excess[v]); need += excess[v]; } else if (excess[v] < 0) g.addEdge(v, T, -excess[v]); }
    if (g.maxFlow(S, T) !== need) return null;
    return { g, ids, flow: edges.map(([, , lo], i) => lo + g.cap[ids[i] ^ 1]) };
}
// the largest flow from s to t that respects every lower bound: find a feasible one, then augment in what is left
function maxFlowWithLowerBounds(n, edges, s, t) {
    const F = feasibleFlow(n, edges, s, t);
    if (!F) return null;
    const { g, ids } = F, back = ids.length * 2;      // the t -> s edge was added right after the original edges
    const carried = g.cap[back + 1]; g.cap[back] = 0; g.cap[back + 1] = 0;   // remove it, remembering what it carried
    const S = n, T = n + 1;                            // the helper edges are saturated; cut them off
    for (let e = back + 2; e < g.to.length; e++) g.cap[e] = 0;
    const extra = g.maxFlow(s, t);
    return { value: carried + extra, flow: edges.map(([, , lo], i) => lo + g.cap[ids[i] ^ 1]) };
}
// the smallest: from a feasible flow, push back from t to s as much as the lower bounds allow
function minFlowWithLowerBounds(n, edges, s, t) {
    const F = feasibleFlow(n, edges, s, t);
    if (!F) return null;
    const { g, ids } = F, back = ids.length * 2;
    const carried = g.cap[back + 1]; g.cap[back] = 0; g.cap[back + 1] = 0;
    for (let e = back + 2; e < g.to.length; e++) g.cap[e] = 0;
    const less = g.maxFlow(t, s, carried);           // never below 0: no net flow from t back to s
    return { value: carried - less, flow: edges.map(([, , lo], i) => lo + g.cap[ids[i] ^ 1]) };
}
// END core
