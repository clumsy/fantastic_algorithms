// BEGIN core
// Bellman-Ford: shortest paths from one vertex when edges may have negative weights. Relax every edge V - 1 times;
// after round k every shortest path of at most k edges is right, and a shortest path never needs more than V - 1
// edges unless a negative cycle can be reached, in which case a V-th round still improves something. The queue
// version (SPFA) only relaxes edges out of vertices whose distance just changed, which is usually much faster but
// has the same worst case. E: [u, v, w] directed.
function bellmanFord(n, E, s) {
    const dist = new Array(n).fill(Infinity), parent = new Array(n).fill(-1); dist[s] = 0;
    let rounds = 0, last = -1;
    for (let r = 0; r < n; r++) {
        last = -1;
        for (const [u, v, w] of E) if (dist[u] + w < dist[v]) { dist[v] = dist[u] + w; parent[v] = u; last = v; }
        rounds++;
        if (last < 0) break;                       // nothing changed: done early
    }
    if (last < 0) return { dist, parent, negativeCycle: null, rounds };
    // a change in round n: walking back n parents from it lands inside a negative cycle; then trace the cycle
    let x = last; for (let i = 0; i < n; i++) x = parent[x];
    const cyc = [x]; for (let y = parent[x]; y !== x; y = parent[y]) cyc.push(y);
    return { dist, parent, negativeCycle: cyc.reverse(), rounds };
}
// every vertex whose distance is minus infinity: reachable from a negative cycle that is reachable from s
function minusInfinity(n, E, s) {
    const { dist } = bellmanFord(n, E, s), d = dist.slice(), bad = new Uint8Array(n);
    for (let r = 0; r < n; r++) for (const [u, v, w] of E) if (d[u] < Infinity && d[u] + w < d[v]) { d[v] = d[u] + w; bad[v] = 1; }
    const adj = Array.from({ length: n }, () => []); for (const [u, v] of E) adj[u].push(v);
    const st = []; for (let v = 0; v < n; v++) if (bad[v]) st.push(v);
    while (st.length) { const u = st.pop(); for (const v of adj[u]) if (!bad[v]) { bad[v] = 1; st.push(v); } }
    return Array.from(bad, (b, v) => (b ? -Infinity : dist[v]));
}
// SPFA: a FIFO queue of vertices to relax from; a vertex dequeued n times means a negative cycle
function spfa(n, E, s) {
    const adj = Array.from({ length: n }, () => []); for (const [u, v, w] of E) adj[u].push([v, w]);
    const dist = new Array(n).fill(Infinity), inq = new Uint8Array(n), cnt = new Int32Array(n), q = [s]; dist[s] = 0; inq[s] = 1;
    let relaxations = 0;
    for (let h = 0; h < q.length; h++) {
        const u = q[h]; inq[u] = 0;
        if (++cnt[u] > n) return { dist, negativeCycle: true, relaxations };
        for (const [v, w] of adj[u]) { relaxations++; if (dist[u] + w < dist[v]) { dist[v] = dist[u] + w; if (!inq[v]) { inq[v] = 1; q.push(v); } } }
    }
    return { dist, negativeCycle: false, relaxations };
}
// Johnson's reweighting: potentials h from Bellman-Ford on a new source joined to every vertex make all weights
// w + h(u) - h(v) non-negative without changing which paths are shortest, so Dijkstra can then run from each vertex
function potentials(n, E) {
    const E2 = E.concat(Array.from({ length: n }, (_, v) => [n, v, 0])), r = bellmanFord(n + 1, E2, n);
    return r.negativeCycle ? null : r.dist.slice(0, n);
}
// difference constraints x_v - x_u <= w for each [u, v, w]: feasible iff no negative cycle, and the potentials
// are a solution
function solveDifferenceConstraints(n, cons) { return potentials(n, cons); }
// arbitrage: a cycle of exchange rates whose product exceeds 1 is a negative cycle under weights -log(rate)
function findArbitrage(names, rates) {
    const n = names.length, E = [];
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (i !== j && rates[i][j] > 0) E.push([i, j, -Math.log(rates[i][j])]);
    const E2 = E.concat(Array.from({ length: n }, (_, v) => [n, v, 0])), r = bellmanFord(n + 1, E2, n);
    if (!r.negativeCycle) return null;
    const c = r.negativeCycle; let prod = 1; for (let i = 0; i < c.length; i++) prod *= rates[c[i]][c[(i + 1) % c.length]];
    return { cycle: c.map(i => names[i]), product: prod };
}
// END core
