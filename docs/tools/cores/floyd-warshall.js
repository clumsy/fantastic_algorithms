// BEGIN core
// Floyd-Warshall: shortest paths between all pairs in O(V^3). D_k[i][j] is the shortest i -> j path whose
// intermediate vertices are all among the first k; allowing vertex k either does not help or splits the path at
// k, so D_{k+1}[i][j] = min(D_k[i][j], D_k[i][k] + D_k[k][j]), and the update can be done in place. next[i][j]
// keeps the first step of a best path for reconstruction. A negative diagonal entry means a negative cycle.
function floydWarshall(n, E) {                   // E: [u, v, w] directed
    const D = Array.from({ length: n }, (_, i) => Float64Array.from({ length: n }, (_, j) => (i === j ? 0 : Infinity)));
    const next = Array.from({ length: n }, (_, i) => Int32Array.from({ length: n }, (_, j) => (i === j ? j : -1)));
    for (const [u, v, w] of E) if (w < D[u][v]) { D[u][v] = w; next[u][v] = v; }
    for (let k = 0; k < n; k++) {
        const Dk = D[k];
        for (let i = 0; i < n; i++) {
            const dik = D[i][k]; if (dik === Infinity) continue;
            const Di = D[i], Ni = next[i];
            for (let j = 0; j < n; j++) { const c = dik + Dk[j]; if (c < Di[j]) { Di[j] = c; Ni[j] = Ni[k]; } }
        }
    }
    const negative = D.some((r, i) => r[i] < 0);
    return { D, next, negative };
}
// the same loops broken, for the demo: with k innermost, each pair is finished before the parts of its way are known
function floydWarshallBroken(n, E) {
    const D = Array.from({ length: n }, (_, i) => Float64Array.from({ length: n }, (_, j) => (i === j ? 0 : Infinity)));
    const next = Array.from({ length: n }, (_, i) => Int32Array.from({ length: n }, (_, j) => (i === j ? j : -1)));
    for (const [u, v, w] of E) if (w < D[u][v]) { D[u][v] = w; next[u][v] = v; }
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) for (let k = 0; k < n; k++) if (D[i][k] + D[k][j] < D[i][j]) { D[i][j] = D[i][k] + D[k][j]; next[i][j] = next[i][k]; }
    return { D, next };
}
function fwPath(next, i, j) {                    // the vertices of a shortest path, or null
    if (next[i][j] < 0) return null;
    const p = [i]; let guard = 0;
    while (i !== j && guard++ < next.length) { i = next[i][j]; p.push(i); }
    return i === j ? p : null;
}
// with negative cycles, i -> j is -infinity exactly when some k on a negative cycle lies between them
function withMinusInfinity(n, E) {
    const { D } = floydWarshall(n, E), out = D.map(r => Array.from(r));
    for (let k = 0; k < n; k++) if (D[k][k] < 0) for (let i = 0; i < n; i++) if (D[i][k] < Infinity) for (let j = 0; j < n; j++) if (D[k][j] < Infinity) out[i][j] = -Infinity;
    return out;
}
// Warshall's transitive closure: the same triple loop over booleans, a row at a time as bitsets of 32 bits, so
// "row i |= row k when i reaches k" costs n / 32 word operations
function transitiveClosure(n, E) {
    const W = (n + 31) >> 5, R = Array.from({ length: n }, (_, i) => { const r = new Uint32Array(W); r[i >> 5] |= 1 << (i & 31); return r; });
    for (const [u, v] of E) R[u][v >> 5] |= 1 << (v & 31);
    for (let k = 0; k < n; k++) { const Rk = R[k], kw = k >> 5, kb = 1 << (k & 31); for (let i = 0; i < n; i++) if (R[i][kw] & kb) { const Ri = R[i]; for (let w = 0; w < W; w++) Ri[w] |= Rk[w]; } }
    return (i, j) => !!(R[i][j >> 5] & (1 << (j & 31)));
}
// the same recurrence in another semiring: the widest (bottleneck) path maximises the smallest capacity
function widestPaths(n, E) {
    const B = Array.from({ length: n }, (_, i) => new Float64Array(n).fill(0).map((_, j) => (i === j ? Infinity : 0)));
    for (const [u, v, c] of E) B[u][v] = Math.max(B[u][v], c);
    for (let k = 0; k < n; k++) for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const c = Math.min(B[i][k], B[k][j]); if (c > B[i][j]) B[i][j] = c; }
    return B;
}
// END core
