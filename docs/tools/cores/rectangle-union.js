// BEGIN core
// Area of a union of axis-parallel rectangles by a sweep line: move a vertical
// line left to right over the rectangle edges, and keep, in a segment tree over
// the distinct y coordinates, how much of the line is covered. O(n log n).
function unionArea(rects) {                       // rects: [x1, y1, x2, y2] with x1 < x2, y1 < y2
    const ys = [...new Set(rects.flatMap(r => [r[1], r[3]]))].sort((a, b) => a - b);
    const m = ys.length - 1;
    if (m < 1) return 0;
    const yi = new Map(ys.map((y, i) => [y, i]));
    const events = [];
    for (const [x1, y1, x2, y2] of rects) { events.push([x1, 1, yi.get(y1), yi.get(y2)], [x2, -1, yi.get(y1), yi.get(y2)]); }
    events.sort((a, b) => a[0] - b[0]);
    // node v covers elementary intervals [lo, hi); count = rectangles covering all of it,
    // len = covered length inside it
    const count = new Int32Array(4 * m), len = new Float64Array(4 * m);
    const update = (v, lo, hi, a, b, d) => {
        if (b <= lo || hi <= a) return;
        if (a <= lo && hi <= b) count[v] += d;
        else { const mid = (lo + hi) >> 1; update(2 * v, lo, mid, a, b, d); update(2 * v + 1, mid, hi, a, b, d); }
        len[v] = count[v] > 0 ? ys[hi] - ys[lo] : (hi - lo === 1 ? 0 : len[2 * v] + len[2 * v + 1]);
    };
    let area = 0, prevX = events[0][0];
    for (const [x, d, a, b] of events) {
        area += len[1] * (x - prevX);             // the covered length times the distance swept
        prevX = x;
        update(1, 0, m, a, b, d);
    }
    return area;
}
// END core
