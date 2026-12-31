// BEGIN core
// Smallest enclosing circle by Welzl's randomized incremental method: add the
// points in random order; when one falls outside the current circle, the new
// circle must pass through it, so rebuild with that point fixed on the boundary.
// Expected O(n) time.
function circleFrom2(a, b) {
    const x = (a[0] + b[0]) / 2, y = (a[1] + b[1]) / 2;
    return { x, y, r: Math.hypot(a[0] - x, a[1] - y) };
}

function circleFrom3(a, b, c) {                   // circumcircle, or null for collinear points
    const bx = b[0] - a[0], by = b[1] - a[1], cx = c[0] - a[0], cy = c[1] - a[1];
    const d = 2 * (bx * cy - by * cx);
    if (Math.abs(d) < 1e-12) return null;
    const ux = (cy * (bx * bx + by * by) - by * (cx * cx + cy * cy)) / d;
    const uy = (bx * (cx * cx + cy * cy) - cx * (bx * bx + by * by)) / d;
    return { x: a[0] + ux, y: a[1] + uy, r: Math.hypot(ux, uy) };
}

function inside(c, p) { return Math.hypot(p[0] - c.x, p[1] - c.y) <= c.r * (1 + 1e-12) + 1e-12; }

function enclosingCircle(points, stats = null) {
    const P = points.slice();
    for (let i = P.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [P[i], P[j]] = [P[j], P[i]]; }
    const test = (c, p) => { if (stats) stats.tests++; return inside(c, p); };
    if (!P.length) return null;
    let c = { x: P[0][0], y: P[0][1], r: 0 };
    for (let i = 1; i < P.length; i++) {
        if (test(c, P[i])) continue;
        c = { x: P[i][0], y: P[i][1], r: 0 };                    // P[i] is on the boundary
        for (let j = 0; j < i; j++) {
            if (test(c, P[j])) continue;
            c = circleFrom2(P[i], P[j]);                         // so are P[i] and P[j]
            for (let k = 0; k < j; k++) {
                if (test(c, P[k])) continue;
                c = circleFrom3(P[i], P[j], P[k]) ||             // and P[k]; collinear: the outer pair
                    [circleFrom2(P[i], P[k]), circleFrom2(P[j], P[k])].reduce((u, v) => (u.r > v.r ? u : v));
            }
        }
    }
    return c;
}
// the same loops on the points in the given order (no shuffle), one frame per
// in-circle test, for the step-through figure
function welzlSteps(P) {
    const frames = [];
    if (!P.length) return frames;
    const copy = c => c && { x: c.x, y: c.y, r: c.r };
    let c = { x: P[0][0], y: P[0][1], r: 0 }, fixed = [0];
    const snap = (line, test, note) => frames.push({ line, test, c: copy(c), fixed: fixed.slice(), note });
    snap(0, -1, 'The mast stands right at house 1.');
    for (let i = 1; i < P.length; i++) {
        if (inside(c, P[i])) { snap(1, i, 'House ' + (i + 1) + ' is inside. Nothing changes.'); continue; }
        c = { x: P[i][0], y: P[i][1], r: 0 }; fixed = [i];
        snap(2, i, 'House ' + (i + 1) + ' is outside. So it lies on the edge of the new circle. Begin again from the front.');
        for (let j = 0; j < i; j++) {
            if (inside(c, P[j])) { snap(3, j, 'House ' + (j + 1) + ' is inside.'); continue; }
            c = circleFrom2(P[i], P[j]); fixed = [i, j];
            snap(4, j, 'House ' + (j + 1) + ' is outside, so it is on the edge too. Now ' + (i + 1) + ' and ' + (j + 1) + ' lie opposite each other.');
            for (let k = 0; k < j; k++) {
                if (inside(c, P[k])) { snap(5, k, 'House ' + (k + 1) + ' is inside.'); continue; }
                c = circleFrom3(P[i], P[j], P[k]) || [circleFrom2(P[i], P[k]), circleFrom2(P[j], P[k])].reduce((u, v) => (u.r > v.r ? u : v));
                fixed = [i, j, k];
                snap(6, k, 'House ' + (k + 1) + ' is outside. Now there are three on the edge, and they fix the circle.');
            }
        }
    }
    snap(7, -1, 'That is the smallest circle. You asked ' + (frames.length - 1) + ' times whether a house is inside.');
    return frames;
}
// END core
