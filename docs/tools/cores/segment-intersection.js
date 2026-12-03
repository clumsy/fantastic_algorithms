// BEGIN core
// Do any two of n line segments intersect? Shamos and Hoey (1976): sweep a vertical
// line from left to right, keeping the segments it crosses in order from bottom to
// top. Two segments can only intersect after becoming neighbours in that order, so
// each event tests at most two new neighbouring pairs. O(n log n) with a balanced
// tree for the order; this version keeps it in an array, with binary search.
// Segments are [[x1, y1], [x2, y2]] with integer coordinates; touching counts.
const orient = (a, b, c) => Math.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]));
const onSeg = (a, b, p) => Math.min(a[0], b[0]) <= p[0] && p[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= p[1] && p[1] <= Math.max(a[1], b[1]);

function intersects(s, t) {
    const [a, b] = s, [c, d] = t, o1 = orient(a, b, c), o2 = orient(a, b, d), o3 = orient(c, d, a), o4 = orient(c, d, b);
    if (o1 !== o2 && o3 !== o4) return true;
    return (o1 === 0 && onSeg(a, b, c)) || (o2 === 0 && onSeg(a, b, d)) || (o3 === 0 && onSeg(c, d, a)) || (o4 === 0 && onSeg(c, d, b));
}

function anyIntersection(segs, stats = null, trace = null) {
    const S = segs.map(([p, q]) => (p[0] < q[0] || (p[0] === q[0] && p[1] <= q[1]) ? [p, q] : [q, p]));
    const events = [];
    S.forEach(([p, q], i) => { events.push([p[0], 0, p[1], i]); events.push([q[0], 1, q[1], i]); });
    events.sort((e, f) => e[0] - f[0] || e[1] - f[1] || e[2] - f[2]);   // at one x: insertions first, bottom to top
    const status = [];                            // segment indices, bottom to top at the sweep line
    // is segment j below the new segment i where i starts, the current sweep position?
    const belowNew = (j, i) => {
        const [p, q] = S[i], [a, b] = S[j];
        if (a[0] === b[0]) return b[1] < p[1];      // j vertical: below if it ends below p
        const o = orient(a, b, p);
        if (o !== 0) return o > 0;                // p is above the line of j
        return orient(a, b, q) > 0;               // i starts on j: decide by where i goes
    };
    const check = (i, j, at) => {
        if (stats) stats.tests++;
        const hit = intersects(S[i], S[j]);
        if (trace) trace.push({ x: at, op: 'test', status: status.slice(), pair: [i, j], hit });
        return hit ? { pair: [i, j].sort((x, y) => x - y), x: at } : null;
    };
    for (const [x, kind, , i] of events) {
        if (kind === 0) {
            let lo = 0, hi = status.length;
            while (lo < hi) { const m = (lo + hi) >> 1; if (belowNew(status[m], i)) lo = m + 1; else hi = m; }
            status.splice(lo, 0, i);
            if (trace) trace.push({ x, op: 'insert', seg: i, status: status.slice() });
            for (const k of [lo - 1, lo + 1]) if (k >= 0 && k < status.length) { const r = check(i, status[k], x); if (r) return r; }
        } else {
            const k = status.indexOf(i);
            status.splice(k, 1);
            if (trace) trace.push({ x, op: 'remove', seg: i, status: status.slice() });
            if (k > 0 && k < status.length) { const r = check(status[k - 1], status[k], x); if (r) return r; }
        }
    }
    return null;
}

function anyIntersectionBrute(segs) {
    for (let i = 0; i < segs.length; i++) for (let j = i + 1; j < segs.length; j++) if (intersects(segs[i], segs[j])) return [i, j];
    return null;
}
// END core
