// BEGIN core
// Kirchhoff's matrix-tree theorem: the number of spanning trees of a graph is any cofactor of its Laplacian
// L = D - A (degrees on the diagonal, minus the number of edges between i and j off it). Delete one row and the
// same column and take the determinant: O(n^3). With weights, it is the sum over spanning trees of the product
// of their weights. For a directed graph, the in-degree Laplacian with row and column r deleted counts the
// spanning arborescences with all edges pointing away from the root r (Tutte).
function laplacian(n, edges, directed) {      // edges [u, v] or [u, v, w]; integer weights
    const L = Array.from({ length: n }, () => new Array(n).fill(0n));
    for (const [u, v, w = 1] of edges) {
        if (u === v) continue;                // loops are in no tree
        const x = BigInt(w);
        if (directed) { L[v][v] += x; L[u][v] -= x; }   // column v: edges into v
        else { L[u][u] += x; L[v][v] += x; L[u][v] -= x; L[v][u] -= x; }
    }
    return L;
}
function detBareiss(M) {                      // exact integer determinant, fraction-free elimination
    const n = M.length, A = M.map(r => r.slice());
    let sign = 1n, prev = 1n;
    for (let k = 0; k < n; k++) {
        let p = k;
        while (p < n && A[p][k] === 0n) p++;
        if (p === n) return 0n;
        if (p !== k) { [A[p], A[k]] = [A[k], A[p]]; sign = -sign; }
        for (let i = k + 1; i < n; i++) {
            for (let j = k + 1; j < n; j++) A[i][j] = (A[i][j] * A[k][k] - A[i][k] * A[k][j]) / prev;   // exact division
            A[i][k] = 0n;
        }
        prev = A[k][k];
    }
    return sign * (n ? A[n - 1][n - 1] : 1n);
}
const minor = (L, r) => L.filter((_, i) => i !== r).map(row => row.filter((_, j) => j !== r));
function countSpanningTrees(n, edges) { return n <= 1 ? 1n : detBareiss(minor(laplacian(n, edges, false), 0)); }
function countArborescences(n, edges, root) { return n <= 1 ? 1n : detBareiss(minor(laplacian(n, edges, true), root)); }

const P = 998244353;
const mulMod = (a, b) => ((a * (b >>> 16)) % P * 65536 + a * (b & 65535)) % P;   // exact: no product passes 2^53
function countSpanningTreesMod(n, edges) {    // the same count modulo P, by Gaussian elimination mod P: for large graphs
    if (n <= 1) return 1;
    const A = minor(laplacian(n, edges, false), 0).map(r => r.map(x => Number(((x % BigInt(P)) + BigInt(P)) % BigInt(P))));
    const m = n - 1;
    let det = 1;
    for (let k = 0; k < m; k++) {
        let p = k;
        while (p < m && A[p][k] === 0) p++;
        if (p === m) return 0;
        if (p !== k) { [A[p], A[k]] = [A[k], A[p]]; det = (P - det) % P; }
        det = mulMod(det, A[k][k]);
        let inv = 1; for (let e = P - 2, b = A[k][k]; e > 0; e = Math.floor(e / 2), b = mulMod(b, b)) if (e % 2) inv = mulMod(inv, b);
        for (let i = k + 1; i < m; i++) {
            if (!A[i][k]) continue;
            const f = mulMod(A[i][k], inv);
            for (let j = k; j < m; j++) A[i][j] = (A[i][j] - mulMod(f, A[k][j]) + P) % P;
        }
    }
    return det;
}
// the fraction of spanning trees that use each edge: 1 - trees(G - e) / trees(G). For a single edge between
// u and v this is the effective resistance between u and v with every edge a 1-ohm resistor.
function edgeShares(n, edges) {
    const total = countSpanningTrees(n, edges);
    return edges.map((_, i) => total === 0n ? 0 : 1 - Number(countSpanningTrees(n, edges.filter((_, j) => j !== i)) * 1000000n / total) / 1e6);
}
// END core
