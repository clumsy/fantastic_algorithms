// BEGIN core
// Unions of intervals on a line by one sweep over the sorted endpoints, keeping a count of the intervals that cover the
// current position: the length covered is the total of the stretches where the count is positive; the most intervals
// covering one point is the largest count; merging overlapping intervals reports each stretch of positive count.
// Intervals are [l, r] with l <= r, closed at both ends.
// events: +1 at every left end, -1 at every right end; at equal positions, starts come first, so touching intervals merge
function events(I) { return I.flatMap(([l, r]) => [[l, 1], [r, -1]]).sort((a, b) => a[0] - b[0] || b[1] - a[1]); }
function unionLength(I) {
    let count = 0, start = 0, len = 0;
    for (const [x, d] of events(I)) { if (d > 0 && count++ === 0) start = x; if (d < 0 && --count === 0) len += x - start; }
    return len;
}
function mergeIntervals(I) {
    const out = [];
    let count = 0, start = 0;
    for (const [x, d] of events(I)) { if (d > 0 && count++ === 0) start = x; if (d < 0 && --count === 0) out.push([start, x]); }
    return out;
}
// the largest number of intervals that share a point, and one such point: the number of rooms a set of meetings needs
function maxOverlap(I) {
    let count = 0, best = 0, at = null;
    for (const [x, d] of events(I)) { count += d; if (count > best) { best = count; at = x; } }
    return { depth: best, at };
}
// the fewest points such that every interval contains one: sort by right end, and take a right end whenever the current
// interval contains no point yet (the greedy choice is optimal by the exchange argument)
function stabbingPoints(I) {
    const pts = []; let last = -Infinity;
    for (const [l, r] of I.slice().sort((a, b) => a[1] - b[1])) if (l > last) { last = r; pts.push(r); }
    return pts;
}
// END core
