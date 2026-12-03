// BEGIN core
// Minimum-cost flow by successive shortest paths: repeatedly send flow along the
// cheapest path in the residual network. Potentials (Johnson's reweighting) keep
// every reduced edge cost non-negative, so each path is found by Dijkstra.
// Edge costs must be non-negative to start with.
class MinCostFlow {
    constructor(n) { this.n = n; this.to = []; this.cap = []; this.cost = []; this.adj = Array.from({ length: n }, () => []); }
    addEdge(u, v, cap, cost) {                    // returns the edge id; id ^ 1 is its reverse
        for (const [a, b, c, w] of [[u, v, cap, cost], [v, u, 0, -cost]]) { this.adj[a].push(this.to.length); this.to.push(b); this.cap.push(c); this.cost.push(w); }
        return this.to.length - 2;
    }
    // send up to maxFlow from s to t at minimum cost; returns { flow, cost, paths }
    run(s, t, maxFlow = Infinity, onPath = null) {
        const n = this.n, pot = new Array(n).fill(0);
        let flow = 0, cost = 0, paths = 0;
        while (flow < maxFlow) {
            const dist = new Array(n).fill(Infinity), via = new Array(n).fill(-1), done = new Uint8Array(n);
            dist[s] = 0;
            for (;;) {                            // Dijkstra with an array: O(V^2) per path
                let u = -1;
                for (let v = 0; v < n; v++) if (!done[v] && dist[v] < Infinity && (u < 0 || dist[v] < dist[u])) u = v;
                if (u < 0) break;
                done[u] = 1;
                for (const e of this.adj[u]) {
                    if (this.cap[e] <= 0) continue;
                    const v = this.to[e], d = dist[u] + this.cost[e] + pot[u] - pot[v];
                    if (d < dist[v] - 1e-12) { dist[v] = d; via[v] = e; }
                }
            }
            if (dist[t] === Infinity) break;
            for (let v = 0; v < n; v++) if (dist[v] < Infinity) pot[v] += dist[v];
            let push = maxFlow - flow;
            for (let v = t; v !== s; v = this.to[via[v] ^ 1]) push = Math.min(push, this.cap[via[v]]);
            const path = [];
            for (let v = t; v !== s; v = this.to[via[v] ^ 1]) { const e = via[v]; this.cap[e] -= push; this.cap[e ^ 1] += push; cost += push * this.cost[e]; path.push(e); }
            flow += push; paths++;
            if (onPath) onPath({ edges: path.reverse(), push, unitCost: pot[t] - pot[s], flow, cost });
        }
        return { flow, cost, paths };
    }
    flowOn(e) { return this.cap[e ^ 1]; }         // the flow on a forward edge is its reverse's residual
}

// the assignment problem as a flow: n workers, n jobs, cost[i][j]
function assignmentByFlow(costs) {
    const n = costs.length, F = new MinCostFlow(2 * n + 2), s = 2 * n, t = 2 * n + 1, ids = [];
    for (let i = 0; i < n; i++) { F.addEdge(s, i, 1, 0); F.addEdge(n + i, t, 1, 0); }
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) ids.push([i, j, F.addEdge(i, n + j, 1, costs[i][j])]);
    const r = F.run(s, t);
    return { cost: r.cost, match: ids.filter(([, , e]) => F.flowOn(e) > 0).map(([i, j]) => [i, j]) };
}
// END core
