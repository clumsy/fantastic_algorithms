// BEGIN core
// Wilson's algorithm: a uniformly random spanning tree of a connected graph, every tree
// equally likely. Start with the tree holding only a root. From any vertex not yet in
// the tree, walk at random until the walk hits the tree, erasing every loop as it forms
// (remember only the last exit from each vertex); add the loop-free path. Repeat until
// every vertex is in the tree.
function wilson(adj, root = 0, rand = Math.random, onPath = null) {
    const n = adj.length, inTree = new Array(n).fill(false), next = new Array(n).fill(-1);
    inTree[root] = true;
    let steps = 0;
    for (let start = 0; start < n; start++) {
        if (inTree[start]) continue;
        for (let u = start; !inTree[u]; u = next[u]) {          // the walk: overwrite the exit from u
            next[u] = adj[u][Math.floor(rand() * adj[u].length)];
            steps++;
        }
        const path = [start];
        for (let u = start; !inTree[u]; u = next[u]) { inTree[u] = true; path.push(next[u]); }   // the loop-erased path
        if (onPath) onPath(path);
    }
    next[root] = -1;
    return { parent: next, steps };
}

function gridGraph(w, h) {                        // vertex y * w + x, edges to the 4 neighbours
    const adj = [];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
        const a = [];
        if (x > 0) a.push(y * w + x - 1); if (x + 1 < w) a.push(y * w + x + 1);
        if (y > 0) a.push((y - 1) * w + x); if (y + 1 < h) a.push((y + 1) * w + x);
        adj.push(a);
    }
    return adj;
}

// the number of spanning trees (Kirchhoff): any cofactor of the Laplacian, by Gaussian elimination
function countSpanningTrees(adj) {
    const n = adj.length; if (n <= 1) return 1;
    const M = Array.from({ length: n - 1 }, (_, i) => Array.from({ length: n - 1 }, (_, j) => i === j ? adj[i + 1].length : 0));
    for (let u = 1; u < n; u++) for (const v of adj[u]) if (v > 0) M[u - 1][v - 1] -= 1;
    let det = 1;
    for (let k = 0; k < n - 1; k++) {
        let p = k; for (let i = k + 1; i < n - 1; i++) if (Math.abs(M[i][k]) > Math.abs(M[p][k])) p = i;
        if (Math.abs(M[p][k]) < 1e-12) return 0;
        if (p !== k) { [M[p], M[k]] = [M[k], M[p]]; det = -det; }
        det *= M[k][k];
        for (let i = k + 1; i < n - 1; i++) { const f = M[i][k] / M[k][k]; for (let j = k; j < n - 1; j++) M[i][j] -= f * M[k][j]; }
    }
    return Math.round(det);
}
// END core
