// BEGIN core
// Circles meet lines and other circles. Every question reduces to a right triangle: project the centre onto
// the line (or onto the line of centres), and Pythagoras gives how far the meeting points are from that foot.
// Points are [x, y]; a circle is { c: [x, y], r }.
function sub(a, b) { return [a[0] - b[0], a[1] - b[1]]; }
function dot(u, v) { return u[0] * v[0] + u[1] * v[1]; }
function cross(u, v) { return u[0] * v[1] - u[1] * v[0]; }
function along(p, v, t) { return [p[0] + v[0] * t, p[1] + v[1] * t]; }
function perp(v) { return [-v[1], v[0]]; }

// where the line through a and b meets the circle: 0, 1 (tangent) or 2 points, in order along a -> b
function circleLine(C, a, b) {
    const d = sub(b, a), dd = dot(d, d), t = dot(sub(C.c, a), d) / dd;      // the foot of the centre on the line
    const foot = along(a, d, t), h2 = C.r * C.r - dot(sub(C.c, foot), sub(C.c, foot));
    if (h2 < -1e-12 * C.r * C.r) return [];
    if (h2 <= 1e-12 * C.r * C.r) return [foot];
    const h = Math.sqrt(h2 / dd);
    return [along(foot, d, -h), along(foot, d, h)];
}

// where two circles meet. Subtracting their equations leaves a line (the radical axis), at distance
// x = (d² + r1² - r2²) / 2d from the first centre along the line of centres; the points are h = √(r1² - x²) off it.
function circleCircle(A, B) {
    const v = sub(B.c, A.c), d2 = dot(v, v);
    if (d2 === 0) return A.r === B.r ? { kind: 'same' } : { kind: 'none', points: [] };
    const sum = A.r + B.r, dif = A.r - B.r;
    if (d2 > sum * sum || d2 < dif * dif) return { kind: 'none', points: [] };     // apart, or one inside the other
    const x = (d2 + A.r * A.r - B.r * B.r) / (2 * d2), foot = along(A.c, v, x), h2 = A.r * A.r - x * x * d2;
    if (d2 === sum * sum || d2 === dif * dif || h2 <= 0) return { kind: 'points', points: [foot] };   // touching
    const h = Math.sqrt(h2 / d2), w = perp(v);
    return { kind: 'points', points: [along(foot, w, -h), along(foot, w, h)] };
}

// the tangent lines from a point outside the circle touch it where the radius meets the line at a right angle
function tangentsFromPoint(C, p) {
    const v = sub(p, C.c), d2 = dot(v, v), r2 = C.r * C.r;
    if (d2 < r2) return [];
    if (d2 === r2) return [p];
    const a = r2 / d2, h = C.r * Math.sqrt(d2 - r2) / d2, base = along(C.c, v, a), w = perp(v);
    return [along(base, w, -h), along(base, w, h)];
}

// common tangents of two circles, as pairs [touch point on A, touch point on B]. For outer tangents both
// centres are on the same side; for inner ones, opposite sides, which is the same computation with -r2.
// A unit normal n of the tangent satisfies n · (c2 - c1) = r1 - r2 (or r1 + r2): two solutions, or one if equal.
function commonTangents(A, B) {
    const out = [];
    for (const s of [1, -1]) {
        const d = sub(B.c, A.c), d2 = dot(d, d), dr = A.r - s * B.r, h2 = d2 - dr * dr;
        if (d2 === 0 || h2 < 0) continue;
        for (const sign of h2 === 0 ? [1] : [-1, 1]) {
            const h = Math.sqrt(h2), n = [(d[0] * dr + -d[1] * h * sign) / d2, (d[1] * dr + d[0] * h * sign) / d2];
            out.push({ inner: s < 0, p: along(A.c, n, A.r), q: along(B.c, n, s * B.r) });
        }
    }
    return out;
}

// the area two circles share: two circular segments, one cut from each circle by their common chord
function lensArea(A, B) {
    const d = Math.hypot(B.c[0] - A.c[0], B.c[1] - A.c[1]);
    if (d >= A.r + B.r) return 0;
    if (d <= Math.abs(A.r - B.r)) return Math.PI * Math.min(A.r, B.r) ** 2;
    const seg = (r, R) => { const a = Math.acos((d * d + r * r - R * R) / (2 * d * r)); return r * r * (a - Math.sin(2 * a) / 2); };
    return seg(A.r, B.r) + seg(B.r, A.r);
}

// the area of a circle inside a polygon (any simple polygon, either orientation): sum, over the edges p q,
// of the signed area that the disc shares with the triangle (centre, p, q). Each piece is a sector where the
// edge is outside the circle, plus a triangle for the part of the edge inside it.
function circlePolygonArea(C, poly) {
    const r = C.r, ang = (u, v) => Math.atan2(cross(u, v), dot(u, v));
    const piece = (p, q) => {
        const d = sub(q, p), dd = dot(d, d);
        if (dd === 0) return 0;
        const a = dot(d, p) / dd, b = (dot(p, p) - r * r) / dd, det = a * a - b;
        if (det <= 0) return ang(p, q) * r * r / 2;                          // the line misses the circle: a sector
        const s = Math.max(0, -a - Math.sqrt(det)), t = Math.min(1, -a + Math.sqrt(det));
        if (t < 0 || s >= 1) return ang(p, q) * r * r / 2;                   // the segment misses it
        const u = along(p, d, s), v = along(p, d, t);
        return ang(p, u) * r * r / 2 + cross(u, v) / 2 + ang(v, q) * r * r / 2;
    };
    let area = 0;
    for (let i = 0; i < poly.length; i++) area += piece(sub(poly[i], C.c), sub(poly[(i + 1) % poly.length], C.c));
    return Math.abs(area);
}
// END core
