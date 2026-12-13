// BEGIN core
// The k-d tree (Bentley, 1975): a binary tree that splits space at the median of one coordinate, cycling through the
// coordinates level by level. A nearest-neighbour search walks down to the query's cell, then backs up and visits the
// other side of a split only when the splitting plane is closer than the best point found so far. In low dimensions
// that leaves a handful of nodes per query; in high dimensions almost every plane is close and it decays to a scan.
// Points are arrays of numbers; the tree stores indices into them.
const sqd = (a, b) => { let s = 0; for (let i = 0; i < a.length; i++) { const d = a[i] - b[i]; s += d * d; } return s; };
function kdBuild(P, idx = P.map((_, i) => i), depth = 0) {
    if (!idx.length) return null;
    const axis = depth % P[0].length;
    idx.sort((a, b) => P[a][axis] - P[b][axis]);
    const m = idx.length >> 1;
    return { i: idx[m], axis, left: kdBuild(P, idx.slice(0, m), depth + 1), right: kdBuild(P, idx.slice(m + 1), depth + 1) };
}
// the k nearest points to q, as [index, squared distance] sorted by distance; stats.visited counts nodes examined
function kdNearest(P, root, q, k = 1, stats = null) {
    const best = [];                                  // kept sorted, at most k long
    const consider = i => { const d = sqd(P[i], q); if (best.length < k || d < best[best.length - 1][1]) { best.push([i, d]); best.sort((a, b) => a[1] - b[1]); if (best.length > k) best.pop(); } };
    const go = node => {
        if (!node) return;
        if (stats) stats.visited++;
        consider(node.i);
        const diff = q[node.axis] - P[node.i][node.axis], near = diff < 0 ? node.left : node.right, far = diff < 0 ? node.right : node.left;
        go(near);
        if (best.length < k || diff * diff < best[best.length - 1][1]) go(far);   // the other side can hold something closer
    };
    go(root);
    return best;
}
// every point inside the box lo <= x <= hi
function kdRange(P, root, lo, hi, stats = null) {
    const out = [];
    const go = node => {
        if (!node) return;
        if (stats) stats.visited++;
        const p = P[node.i], a = node.axis;
        if (p.every((v, t) => v >= lo[t] && v <= hi[t])) out.push(node.i);
        if (lo[a] <= p[a]) go(node.left);
        if (hi[a] >= p[a]) go(node.right);
    };
    go(root);
    return out.sort((a, b) => a - b);
}
function kdDepth(node) { return node ? 1 + Math.max(kdDepth(node.left), kdDepth(node.right)) : 0; }
// END core
