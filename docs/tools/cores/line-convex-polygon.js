// BEGIN core
// Line against a convex polygon in O(log n): the vertex farthest in a direction by binary search, then where a line
// crosses the polygon by two more binary searches between the polygon's extreme points on either side of the line.
// Following KACTL's extrVertex and lineHull. Polygons are counter-clockwise, with no three consecutive corners collinear;
// points are integer [x, y], so every test is an exact cross product.
const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
const sgn = v => (v > 0) - (v < 0);
// the index of a vertex maximising dir . p. Going round a convex polygon, dir . p rises to one maximum and falls to one
// minimum, so comparing the directions of the edges at the ends and the middle of a range tells which half holds it
function extremeVertex(P, dir) {
    const n = P.length, dot = i => dir[0] * P[((i % n) + n) % n][0] + dir[1] * P[((i % n) + n) % n][1];
    const cmp = (i, j) => sgn(dot(j) - dot(i));                       // +1 when going from j to i decreases dir . p
    const isMax = i => cmp(i + 1, i) >= 0 && cmp(i, i - 1 + n) < 0;
    if (isMax(0)) return 0;
    let lo = 0, hi = n;
    while (lo + 1 < hi) {
        const m = (lo + hi) >> 1;
        if (isMax(m)) return m;
        const ls = cmp(lo + 1, lo), ms = cmp(m + 1, m);
        if (ls < ms || (ls === ms && ls === cmp(lo, m))) hi = m; else lo = m;
    }
    return lo;
}
// where the line through a and b meets the polygon: [-1, -1] it misses; [i, -1] it touches corner i only; [i, i] it runs
// along side i (from corner i to i + 1); [i, j] it crosses sides i and j
function lineHull(a, b, P) {
    const n = P.length, side = i => sgn(cr(a, P[i], b));              // which side of the line a -> b corner i is on (+1: right)
    let endA = extremeVertex(P, [-(a[1] - b[1]), a[0] - b[0]]), endB = extremeVertex(P, [-(b[1] - a[1]), b[0] - a[0]]);
    if (side(endA) < 0 || side(endB) > 0) return [-1, -1];             // the whole polygon is on one side
    const res = [0, 0];
    for (let k = 0; k < 2; k++) {
        let lo = endB, hi = endA;
        while ((lo + 1) % n !== hi) {                                  // binary search the chain from endB to endA
            const m = Math.floor((lo + hi + (lo < hi ? 0 : n)) / 2) % n;
            if (side(m) === side(endB)) lo = m; else hi = m;
        }
        res[k] = (lo + (side(hi) ? 0 : 1)) % n;
        [endA, endB] = [endB, endA];
    }
    if (res[0] === res[1]) return [res[0], -1];
    if (!side(res[0]) && !side(res[1])) {
        const d = (res[0] - res[1] + n + 1) % n;
        if (d === 0) return [res[0], res[0]];
        if (d === 2) return [res[1], res[1]];
    }
    return res;
}
// the chord: the stretch of the line inside the polygon, as two points (equal if it only touches), or null
function chord(a, b, P) {
    const [i, j] = lineHull(a, b, P), n = P.length;
    if (i < 0) return null;
    if (j < 0) return [P[i], P[i]];
    if (i === j) return [P[i], P[(i + 1) % n]];
    const meet = k => { const p = P[k], q = P[(k + 1) % n], d1 = cr(a, b, p), d2 = cr(a, b, q); return d1 === d2 ? p : [p[0] + (q[0] - p[0]) * d1 / (d1 - d2), p[1] + (q[1] - p[1]) * d1 / (d1 - d2)]; };
    return [meet(i), meet(j)];
}
// the O(n) checks: the farthest vertex by scanning, and the chord by clipping the line against every edge
function extremeLinear(P, dir) { let b = 0; P.forEach((p, i) => { if (dir[0] * p[0] + dir[1] * p[1] > dir[0] * P[b][0] + dir[1] * P[b][1]) b = i; }); return b; }
function chordLinear(a, b, P) {
    const n = P.length, d = [b[0] - a[0], b[1] - a[1]], ts = [];
    for (let k = 0; k < n; k++) {
        const p = P[k], q = P[(k + 1) % n], s1 = cr(a, b, p), s2 = cr(a, b, q);
        if (s1 === 0) ts.push(p); if (s1 * s2 < 0) ts.push([p[0] + (q[0] - p[0]) * s1 / (s1 - s2), p[1] + (q[1] - p[1]) * s1 / (s1 - s2)]);
    }
    if (!ts.length) return null;
    const t = p => (p[0] - a[0]) * d[0] + (p[1] - a[1]) * d[1];
    ts.sort((x, y) => t(x) - t(y));
    return [ts[0], ts[ts.length - 1]];
}
// END core
