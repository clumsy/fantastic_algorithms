// BEGIN core
// Centered interval tree (Edelsbrunner, 1980): every node has a centre point, keeps
// the intervals that contain it, and hands the intervals entirely to its left or
// right to its two children. Finding all intervals that contain a point x takes
// O(log n + k) for k answers. Intervals are closed: [lo, hi].
function intervalTree(intervals) {
    if (!intervals.length) return null;
    const ends = intervals.flatMap(([a, b]) => [a, b]).sort((x, y) => x - y);
    const center = ends[ends.length >> 1];       // the median endpoint splits the rest about evenly
    const left = [], right = [], here = [];
    for (const iv of intervals) (iv[1] < center ? left : iv[0] > center ? right : here).push(iv);
    return {
        center,
        byLo: here.slice().sort((p, q) => p[0] - q[0]),     // for x left of the centre: scan while lo <= x
        byHi: here.slice().sort((p, q) => q[1] - p[1]),     // for x right of it: scan while hi >= x
        left: intervalTree(left), right: intervalTree(right),
    };
}

function stab(t, x, out = [], stats = null) {    // all intervals containing x
    while (t) {
        if (stats) stats.nodes++;
        if (x < t.center) { for (const iv of t.byLo) { if (iv[0] > x) break; out.push(iv); } t = t.left; }
        else if (x > t.center) { for (const iv of t.byHi) { if (iv[1] < x) break; out.push(iv); } t = t.right; }
        else { out.push(...t.byLo); break; }      // every interval at this node contains its centre
    }
    return out;
}

function treeDepth(t) { return t ? 1 + Math.max(treeDepth(t.left), treeDepth(t.right)) : 0; }
// END core
