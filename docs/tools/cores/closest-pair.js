// BEGIN core
// Closest pair of points by divide and conquer, O(n log n): split at the median
// x, solve both halves, and check only the points within d of the dividing line,
// sorted by y; each needs comparing with at most the next 7 of them.
function closestPair(points, stats = null) {
    const P = points.map((p, i) => [p[0], p[1], i]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    let best = Infinity, pair = null;
    const consider = (a, b) => { if (stats) stats.distances++; const d = Math.hypot(a[0] - b[0], a[1] - b[1]); if (d < best) { best = d; pair = [a[2], b[2]]; } };
    const tmp = new Array(P.length);
    const solve = (lo, hi) => {                    // sorts P[lo..hi) by y on the way out (merge sort)
        if (hi - lo <= 3) {
            for (let i = lo; i < hi; i++) for (let j = i + 1; j < hi; j++) consider(P[i], P[j]);
            P.slice(lo, hi).sort((a, b) => a[1] - b[1]).forEach((p, k) => P[lo + k] = p);
            return;
        }
        const mid = (lo + hi) >> 1, midX = P[mid][0];
        solve(lo, mid); solve(mid, hi);
        let i = lo, j = mid, k = lo;              // merge the halves by y
        while (i < mid || j < hi) tmp[k++] = (j >= hi || (i < mid && P[i][1] <= P[j][1])) ? P[i++] : P[j++];
        for (k = lo; k < hi; k++) P[k] = tmp[k];
        const strip = [];                          // points near the dividing line, in y order
        for (k = lo; k < hi; k++) if (Math.abs(P[k][0] - midX) < best) {
            for (let s = strip.length - 1; s >= 0 && P[k][1] - strip[s][1] < best; s--) consider(P[k], strip[s]);
            strip.push(P[k]);
        }
    };
    if (P.length >= 2) solve(0, P.length);
    return { distance: best, pair };
}
// the top level of the recursion, for the live figure: the two halves' answers,
// the strip within d of the dividing line, and the best pair across it
function closestSplit(points) {
    const idx = points.map((p, i) => i).sort((a, b) => points[a][0] - points[b][0] || points[a][1] - points[b][1]);
    const mid = idx.length >> 1, midX = (points[idx[mid - 1]][0] + points[idx[mid]][0]) / 2;      // halfway between the two in the middle
    const half = ids => { const r = closestPair(ids.map(i => points[i])); return { distance: r.distance, pair: r.pair && r.pair.map(k => ids[k]) }; };
    const L = idx.slice(0, mid), Rt = idx.slice(mid), left = half(L), right = half(Rt);
    const d = Math.min(left.distance, right.distance);
    const strip = idx.filter(i => Math.abs(points[i][0] - midX) < d);
    let cross = null, cd = d;
    const onLeft = new Set(L);
    for (const a of strip) for (const b of strip) if (onLeft.has(a) && !onLeft.has(b)) {
        const e = Math.hypot(points[a][0] - points[b][0], points[a][1] - points[b][1]);
        if (e < cd) { cd = e; cross = [a, b]; }
    }
    return { midX, left, right, d, strip, cross, distance: cd, pair: cross || (left.distance <= right.distance ? left.pair : right.pair) };
}
// END core
