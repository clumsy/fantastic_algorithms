// BEGIN core
// Point in a convex polygon in O(log n). Fix the corner P[0] and cut the polygon into a fan of
// triangles (P[0], P[i], P[i + 1]). A binary search on the angle from P[0] finds the one wedge
// that could contain the point, and a single cross product decides. Precompute nothing: the
// corners in counter-clockwise order are enough.
function cross(o, a, b) { return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); }

// 1: strictly inside, 0: on the boundary, -1: outside
function locate(P, q, onStep = null) {
    const n = P.length, o = P[0];
    if (cross(o, P[1], q) < 0 || cross(o, P[n - 1], q) > 0) return -1;            // outside the fan's two outer rays
    let lo = 1, hi = n - 1;                        // find the wedge: P[lo] .. P[lo + 1] with q between their rays
    while (hi - lo > 1) {
        const mid = (lo + hi) >> 1;
        if (onStep) onStep({ lo, hi, mid });
        if (cross(o, P[mid], q) >= 0) lo = mid; else hi = mid;
    }
    if (onStep) onStep({ lo, hi, mid: -1 });
    const c = cross(P[lo], P[lo + 1], q);
    if (c < 0) return -1;
    if (c === 0) return 0;                         // on the far edge
    if (cross(o, P[1], q) === 0 && lo === 1) return 0;          // on the first edge from P[0]
    if (cross(o, P[n - 1], q) === 0 && lo === n - 2) return 0;  // on the last edge into P[0]
    return 1;
}

function locateLinear(P, q) {                     // O(n): the sign of every edge
    let zero = false;
    for (let i = 0; i < P.length; i++) { const c = cross(P[i], P[(i + 1) % P.length], q); if (c < 0) return -1; if (c === 0) zero = true; }
    return zero ? 0 : 1;
}

function parabolaPolygon(n) {                     // n integer corners on y = x^2: strictly convex, counter-clockwise
    return Array.from({ length: n }, (_, i) => [i, i * i]);
}
// END core
