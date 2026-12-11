// BEGIN core
// Plane geometry from two products of vectors. dot(u, v) = |u||v| cos θ measures how far v goes along u;
// cross(u, v) = |u||v| sin θ is the signed area of the parallelogram they span, positive when v is
// counter-clockwise from u. Points and vectors are [x, y]. With integer coordinates every test below is
// exact; only the intersection points themselves need division.
function sub(a, b) { return [a[0] - b[0], a[1] - b[1]]; }
function dot(u, v) { return u[0] * v[0] + u[1] * v[1]; }
function cross(u, v) { return u[0] * v[1] - u[1] * v[0]; }
// 1 if c is left of the directed line a -> b, -1 if right, 0 if the three points are collinear
function orient(a, b, c) { return Math.sign(cross(sub(b, a), sub(c, a))); }
// the angle from u to v in (-π, π], from both products: no division, no acos near ±1
function angle(u, v) { return Math.atan2(cross(u, v), dot(u, v)); }

// the line through p and q as a x + b y = c, with (a, b) a normal vector
function lineThrough(p, q) { const a = q[1] - p[1], b = p[0] - q[0]; return { a, b, c: a * p[0] + b * p[1] }; }

// where the lines p + t r and q + u s meet, for r = p2 - p1 and s = q2 - q1:
// cross both sides of p + t r = q + u s with s, and t = cross(q - p, s) / cross(r, s)
function lineIntersection(p1, p2, q1, q2) {
    const r = sub(p2, p1), s = sub(q2, q1), d = cross(r, s), w = sub(q1, p1);
    if (d === 0) return cross(w, r) === 0 ? { kind: 'same' } : { kind: 'parallel' };
    const t = cross(w, s) / d, u = cross(w, r) / d;
    return { kind: 'point', t, u, p: [p1[0] + t * r[0], p1[1] + t * r[1]] };
}

// is p on the segment a b? (collinear, and inside the bounding box)
function onSegment(a, b, p) {
    return orient(a, b, p) === 0 && Math.min(a[0], b[0]) <= p[0] && p[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= p[1] && p[1] <= Math.max(a[1], b[1]);
}

// do the closed segments a b and c d share a point? Four orientations, and the collinear cases
function segmentsIntersect(a, b, c, d) {
    const o1 = orient(a, b, c), o2 = orient(a, b, d), o3 = orient(c, d, a), o4 = orient(c, d, b);
    if (o1 * o2 < 0 && o3 * o4 < 0) return true;                     // a proper crossing
    return onSegment(a, b, c) || onSegment(a, b, d) || onSegment(c, d, a) || onSegment(c, d, b);
}

// what the closed segments a b and c d share: null, { kind: 'point', p } or { kind: 'segment', p, q }.
// Exact for integer input: the point is computed from exact integer numerators and one division each.
function segmentIntersection(a, b, c, d) {
    if (!segmentsIntersect(a, b, c, d)) return null;
    const r = sub(b, a), s = sub(d, c), den = cross(r, s);
    if (den !== 0) {                                                  // not parallel: one point, at t = cross(c - a, s) / den
        const t = cross(sub(c, a), s);
        return { kind: 'point', p: [a[0] + r[0] * t / den, a[1] + r[1] * t / den] };
    }
    // collinear and touching: the overlap runs from the larger of the two starts to the smaller of the two ends,
    // ordered along the line (by x, or by y for a vertical line)
    const key = p => (a[0] !== b[0] || c[0] !== d[0]) ? p[0] * 1e9 + p[1] : p[1];
    const lo = (p, q) => key(p) <= key(q) ? p : q, hi = (p, q) => key(p) <= key(q) ? q : p;
    const p = hi(lo(a, b), lo(c, d)), q = lo(hi(a, b), hi(c, d));
    return p[0] === q[0] && p[1] === q[1] ? { kind: 'point', p } : { kind: 'segment', p, q };
}

// the point of the segment a b closest to p: project p onto the line and clamp t to [0, 1]
function closestOnSegment(a, b, p) {
    const r = sub(b, a), len2 = dot(r, r);
    const t = len2 === 0 ? 0 : Math.max(0, Math.min(1, dot(sub(p, a), r) / len2));
    return [a[0] + t * r[0], a[1] + t * r[1]];
}
function distToSegment(a, b, p) { const q = closestOnSegment(a, b, p); return Math.hypot(p[0] - q[0], p[1] - q[1]); }
// distance from p to the whole line through a and b: the parallelogram's area over its base
function distToLine(a, b, p) { return Math.abs(cross(sub(b, a), sub(p, a))) / Math.hypot(b[0] - a[0], b[1] - a[1]); }
// distance between two segments: 0 if they meet, otherwise attained at one of the four endpoints
function segmentDistance(a, b, c, d) {
    if (segmentsIntersect(a, b, c, d)) return 0;
    return Math.min(distToSegment(c, d, a), distToSegment(c, d, b), distToSegment(a, b, c), distToSegment(a, b, d));
}

// sort vectors by angle from the positive x axis, counter-clockwise, without atan2: first split the plane
// into the upper half (angle in [0, π)) and the lower half, then compare by cross product within a half
function half(v) { return v[1] < 0 || (v[1] === 0 && v[0] < 0) ? 1 : 0; }
function byAngle(u, v) { return half(u) - half(v) || -Math.sign(cross(u, v)); }
// END core
