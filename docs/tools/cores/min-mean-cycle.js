// BEGIN core
// Karp's minimum mean cycle: the cycle whose average edge weight is smallest,
// in O(VE). D[k][v] is the lightest walk of exactly k edges ending at v (from a
// virtual source joined to every vertex); the answer is
//   min over v of  max over k < n of  (D[n][v] - D[k][v]) / (n - k).
function minMeanCycle(n, edges) {                 // edges: [u, v, w], directed
    const INF = Infinity, D = [new Float64Array(n)];             // D[0][v] = 0 for every v
    const parent = [new Int32Array(n).fill(-1)];
    for (let k = 1; k <= n; k++) {
        const d = new Float64Array(n).fill(INF), par = new Int32Array(n).fill(-1);
        for (const [u, v, w] of edges) if (D[k - 1][u] + w < d[v]) { d[v] = D[k - 1][u] + w; par[v] = u; }
        D.push(d); parent.push(par);
    }
    let best = INF, bestV = -1;
    for (let v = 0; v < n; v++) {
        if (D[n][v] === INF) continue;
        let worst = -INF;
        for (let k = 0; k < n; k++) if (D[k][v] < INF) worst = Math.max(worst, (D[n][v] - D[k][v]) / (n - k));
        if (worst < best) { best = worst; bestV = v; }
    }
    if (bestV < 0) return null;                   // no cycle at all
    // the n-edge walk to bestV repeats a vertex; the cycle between the repeats has the minimum mean
    const walk = [bestV];
    for (let k = n, v = bestV; k > 0; k--) { v = parent[k][v]; walk.push(v); }
    walk.reverse();                                // walk[0..n], walk[i] -> walk[i+1]
    const seen = new Map();
    for (let i = walk.length - 1; i >= 0; i--) {
        if (seen.has(walk[i])) {
            const j = seen.get(walk[i]), cyc = walk.slice(i, j);
            const w = cyc.reduce((s, x, t) => s + edgeWeight(edges, x, cyc[(t + 1) % cyc.length]), 0);
            if (Math.abs(w / cyc.length - best) < 1e-9 * (1 + Math.abs(best))) return { mean: best, cycle: cyc };
        }
        seen.set(walk[i], i);
    }
    return { mean: best, cycle: null };
}

function edgeWeight(edges, u, v) {                // lightest edge u -> v
    let w = Infinity;
    for (const [a, b, c] of edges) if (a === u && b === v) w = Math.min(w, c);
    return w;
}
// END core
