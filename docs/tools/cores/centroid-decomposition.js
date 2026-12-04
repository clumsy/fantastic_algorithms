// BEGIN core
// Centroid decomposition: a centroid of a tree is a vertex whose removal leaves pieces of
// at most half the size. Remove it, decompose every piece the same way, and make the
// pieces' centroids its children: the centroid tree, of depth at most log2 n. Every path
// of the original tree passes through the highest centroid that separates its ends, so
// questions about all paths become questions about paths through a centroid.
function centroidTree(adj) {
    const n = adj.length, removed = new Array(n).fill(false), size = new Array(n).fill(0);
    const cparent = new Array(n).fill(-1), level = new Array(n).fill(0);
    const dist = Array.from({ length: n }, () => []);      // dist[v][k]: distance from v to its level-k centroid ancestor
    const order = [], pieces = new Array(n);
    const comp = start => {                       // the vertices of start's piece, parents first
        const out = [start], par = new Map([[start, -1]]);
        for (let i = 0; i < out.length; i++) for (const w of adj[out[i]]) if (!removed[w] && !par.has(w)) { par.set(w, out[i]); out.push(w); }
        return { out, par };
    };
    const stack = [[0, -1, 0]];
    while (stack.length) {
        const [start, up, lev] = stack.pop();
        const { out, par } = comp(start);
        for (let i = out.length - 1; i >= 0; i--) { const v = out[i]; size[v] = 1; for (const w of adj[v]) if (!removed[w] && par.get(w) === v) size[v] += size[w]; }
        const total = out.length;
        let c = start;                            // walk towards the heavy side until no piece exceeds half
        for (;;) {
            let next = -1;
            for (const w of adj[c]) if (!removed[w] && par.get(w) === c && size[w] > total / 2) next = w;
            if (next < 0) break;
            c = next;
        }
        cparent[c] = up; level[c] = lev; order.push(c);
        const q = [c], d = new Map([[c, 0]]), br = new Map([[c, -1]]);   // distances from the centroid in its piece, and the branch each vertex hangs from
        for (let i = 0; i < q.length; i++) for (const w of adj[q[i]]) if (!removed[w] && !d.has(w)) { d.set(w, d.get(q[i]) + 1); br.set(w, q[i] === c ? w : br.get(q[i])); q.push(w); }
        for (const [v, x] of d) dist[v][lev] = x;
        pieces[c] = { verts: q, branch: br };
        removed[c] = true;
        for (const w of adj[c]) if (!removed[w]) stack.push([w, c, lev + 1]);
    }
    return { cparent, level, dist, order, pieces };
}

// nearest marked vertex, online: mark(v) and query(v) each walk v's centroid ancestors
class NearestMarked {
    constructor(adj) { this.T = centroidTree(adj); this.best = new Array(adj.length).fill(Infinity); }
    mark(v) { const T = this.T; for (let c = v; c >= 0; c = T.cparent[c]) this.best[c] = Math.min(this.best[c], T.dist[v][T.level[c]]); }
    query(v) { const T = this.T; let b = Infinity; for (let c = v; c >= 0; c = T.cparent[c]) b = Math.min(b, this.best[c] + T.dist[v][T.level[c]]); return b; }
}

// how many pairs of vertices are at most k edges apart: at each centroid, pairs in its piece with
// d(u) + d(v) <= k, minus pairs on the same branch (their path avoids the centroid; counted deeper down)
function pairsWithin(adj, k) {
    const n = adj.length, T = centroidTree(adj);
    const countPairs = ds => { ds.sort((a, b) => a - b); let i = 0, j = ds.length - 1, c = 0; while (i < j) { if (ds[i] + ds[j] <= k) { c += j - i; i++; } else j--; } return c; };
    let total = 0;
    for (const c of T.order) {                    // O(piece size log) per centroid, O(n log^2 n) in all
        const { verts, branch } = T.pieces[c], lev = T.level[c], all = [], byBranch = new Map();
        for (const v of verts) {
            const d = T.dist[v][lev]; all.push(d);
            if (v === c) continue;
            const b = branch.get(v); if (!byBranch.has(b)) byBranch.set(b, []); byBranch.get(b).push(d);
        }
        total += countPairs(all);
        for (const ds of byBranch.values()) total -= countPairs(ds);
    }
    return total;
}
// END core
