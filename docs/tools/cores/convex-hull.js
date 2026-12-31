// BEGIN core
// Andrew's monotone chain: the convex hull in O(n log n). Sort the points by x,
// then build the lower and the upper hull with a stack, popping the last point
// while it would make a clockwise (or straight) turn.
function cross(o, a, b) { return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); }

function convexHull(points, stats = null) {      // returns the hull counter-clockwise, without repeats
    const P = points.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    if (P.length < 3) return [...new Map(P.map(p => [p.join(), p])).values()];
    const half = list => {
        const h = [];
        for (const p of list) {
            while (h.length >= 2 && cross(h[h.length - 2], h[h.length - 1], p) <= 0) { h.pop(); if (stats) stats.pops++; }
            h.push(p);
        }
        h.pop();                                  // the last point starts the other half
        return h;
    };
    const hull = half(P).concat(half(P.slice().reverse()));
    return hull.length ? hull : [P[0]];
}

// rotating calipers on the hull: the diameter (farthest pair) in O(h)
function diameter(hull) {
    const h = hull.length;
    if (h === 1) return { d: 0, pair: [hull[0], hull[0]] };
    if (h === 2) return { d: Math.hypot(hull[0][0] - hull[1][0], hull[0][1] - hull[1][1]), pair: hull };
    let best = 0, pair = null, j = 1;
    for (let i = 0; i < h; i++) {
        const a = hull[i], b = hull[(i + 1) % h];
        while (Math.abs(cross(a, b, hull[(j + 1) % h])) > Math.abs(cross(a, b, hull[j]))) j = (j + 1) % h;
        for (const p of [a, b]) { const d = Math.hypot(p[0] - hull[j][0], p[1] - hull[j][1]); if (d > best) { best = d; pair = [p, hull[j]]; } }
    }
    return { d: best, pair };
}
// the monotone chain step by step, for the player. Lines: 0 sort, 1 consider p,
// 2 pop a point that does not turn left, 3 push p, 4 join the halves.
// Points carry their input index so the figure can show which is which.
function hullSteps(points) {
    const P = points.map((p, i) => [p[0], p[1], i]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    const frames = [{ line: 0, lower: [], upper: [], cur: -1, half: 'lower', note: 'sort the ' + P.length + ' nails from left to right' }];
    const done = { lower: [], upper: [] };
    for (const half of ['lower', 'upper']) {
        const list = half === 'lower' ? P : P.slice().reverse(), h = [];
        const snap = (line, cur, note, popped) => frames.push({ line, half, cur, popped, lower: half === 'lower' ? h.map(p => p[2]) : done.lower, upper: half === 'upper' ? h.map(p => p[2]) : [], note });
        for (const p of list) {
            snap(1, p[2], 'the next nail for the ' + half + ' half');
            while (h.length >= 2 && cross(h[h.length - 2], h[h.length - 1], p) <= 0) {
                const q = h.pop();
                snap(2, p[2], 'at the last nail you wouldn\'t turn left, so it goes', q[2]);
            }
            h.push(p);
            snap(3, p[2], 'only left turns, so take it');
        }
        h.pop();
        done[half] = h.map(p => p[2]);
    }
    frames.push({ line: 4, half: 'done', cur: -1, lower: done.lower, upper: done.upper, note: 'the rubber band has ' + (done.lower.length + done.upper.length) + ' corners' });
    return frames;
}
// END core
