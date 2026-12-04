// BEGIN core
// Heavy-light decomposition: cut a rooted tree into vertical chains so that any path
// crosses O(log n) of them. Each vertex's heavy child is the child with the largest
// subtree; heavy edges form chains, and a light edge at least halves the subtree size,
// so a root path has at most log2 n light edges. Laying the chains out consecutively
// turns a path query into O(log n) range queries on one array: with a segment tree,
// O(log^2 n) per path.
function buildHLD(adj, root = 0) {
    const n = adj.length, parent = new Array(n).fill(-1), depth = new Array(n).fill(0), size = new Array(n).fill(1);
    const heavy = new Array(n).fill(-1), head = new Array(n), pos = new Array(n), order = [root], seen = new Array(n).fill(false);
    seen[root] = true;
    for (let i = 0; i < order.length; i++) for (const w of adj[order[i]]) if (!seen[w]) { seen[w] = true; parent[w] = order[i]; depth[w] = depth[order[i]] + 1; order.push(w); }
    for (let i = n - 1; i > 0; i--) size[parent[order[i]]] += size[order[i]];
    for (const v of order) for (const w of adj[v]) if (w !== parent[v] && (heavy[v] < 0 || size[w] > size[heavy[v]])) heavy[v] = w;
    let next = 0;                                 // chains laid out one after another, each top to bottom
    const stack = [root];
    while (stack.length) {
        const top = stack.pop();
        for (let v = top; v >= 0; v = heavy[v]) {
            head[v] = top; pos[v] = next++;
            for (const w of adj[v]) if (w !== parent[v] && w !== heavy[v]) stack.push(w);
        }
    }
    return { parent, depth, size, heavy, head, pos };
}

// the path u..v as at most O(log n) ranges [l, r] of positions, plus the lowest common ancestor
function pathRanges(H, u, v) {
    const out = [];
    while (H.head[u] !== H.head[v]) {
        if (H.depth[H.head[u]] < H.depth[H.head[v]]) [u, v] = [v, u];
        out.push([H.pos[H.head[u]], H.pos[u]]);
        u = H.parent[H.head[u]];
    }
    if (H.depth[u] > H.depth[v]) [u, v] = [v, u];
    out.push([H.pos[u], H.pos[v]]);
    return { ranges: out, lca: u };
}

class SegTree {                                   // point assignment, range sum and max
    constructor(n) { this.n = n; this.s = new Float64Array(2 * n); this.m = new Float64Array(2 * n).fill(-Infinity); }
    set(i, v) { i += this.n; this.s[i] = v; this.m[i] = v; for (i >>= 1; i; i >>= 1) { this.s[i] = this.s[2 * i] + this.s[2 * i + 1]; this.m[i] = Math.max(this.m[2 * i], this.m[2 * i + 1]); } }
    query(l, r) {                                 // inclusive
        let s = 0, m = -Infinity;
        for (l += this.n, r += this.n + 1; l < r; l >>= 1, r >>= 1) {
            if (l & 1) { s += this.s[l]; m = Math.max(m, this.m[l]); l++; }
            if (r & 1) { r--; s += this.s[r]; m = Math.max(m, this.m[r]); }
        }
        return [s, m];
    }
}

function pathQuery(H, T, u, v) {                  // [sum, max] of the vertex values on the path
    let s = 0, m = -Infinity;
    for (const [l, r] of pathRanges(H, u, v).ranges) { const [a, b] = T.query(l, r); s += a; m = Math.max(m, b); }
    return [s, m];
}
// END core
