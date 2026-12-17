// BEGIN core
// The virtual tree (auxiliary tree) of k chosen vertices of a rooted tree: the chosen vertices and the lowest common
// ancestors of every pair, at most 2k - 1 vertices in all, each joined to its nearest chosen-or-LCA ancestor by an
// edge that stands for the path between them. Sorting the chosen vertices by entry time makes the LCAs of
// neighbours in that order all the LCAs needed, and a stack along the current root path links them in O(k log k).
function prepare(n, edges, root = 0) {            // entry times, depths and binary lifting for O(log n) LCAs
    const adj = Array.from({ length: n }, () => []); for (const [u, v] of edges) { adj[u].push(v); adj[v].push(u); }
    const LOG = Math.max(1, Math.ceil(Math.log2(n + 1))), up = Array.from({ length: LOG }, () => new Int32Array(n));
    const tin = new Int32Array(n), tout = new Int32Array(n), depth = new Int32Array(n);
    let t = 0; const stack = [[root, root, 0]];
    while (stack.length) {                         // iterative depth-first search
        const top = stack[stack.length - 1], [v, p] = top;
        if (top[2] === 0) { tin[v] = t++; up[0][v] = p; depth[v] = v === root ? 0 : depth[p] + 1; }
        if (top[2] < adj[v].length) { const w = adj[v][top[2]++]; if (w !== p) stack.push([w, v, 0]); }
        else { tout[v] = t++; stack.pop(); }
    }
    for (let j = 1; j < LOG; j++) for (let v = 0; v < n; v++) up[j][v] = up[j - 1][up[j - 1][v]];
    const isAnc = (a, b) => tin[a] <= tin[b] && tout[b] <= tout[a];
    const lca = (a, b) => { if (isAnc(a, b)) return a; if (isAnc(b, a)) return b; for (let j = LOG - 1; j >= 0; j--) if (!isAnc(up[j][a], b)) a = up[j][a]; return up[0][a]; };
    return { tin, depth, isAnc, lca };
}
function virtualTree(T, keys) {                   // returns { vertices, parent: Map v -> [its virtual parent, path length] }
    const byTin = (a, b) => T.tin[a] - T.tin[b];
    const vs = [...new Set(keys)].sort(byTin);
    for (let i = 0, k = vs.length; i + 1 < k; i++) vs.push(T.lca(vs[i], vs[i + 1]));
    const all = [...new Set(vs)].sort(byTin), parent = new Map(), stack = [];
    for (const v of all) {
        while (stack.length && !T.isAnc(stack[stack.length - 1], v)) stack.pop();
        if (stack.length) { const p = stack[stack.length - 1]; parent.set(v, [p, T.depth[v] - T.depth[p]]); }
        stack.push(v);
    }
    return { vertices: all, parent };
}
function steinerSize(T, keys) {                   // edges of the smallest subtree connecting the keys
    if (keys.length < 2) return 0;
    let s = 0; for (const [, [, d]] of virtualTree(T, keys).parent) s += d;
    return s;
}
// END core
