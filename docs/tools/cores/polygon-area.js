// BEGIN core
// Polygons given as vertex lists. The shoelace formula gives the signed area
// (positive when counter-clockwise); Pick's theorem counts lattice points; the
// crossing-number test decides whether a point is inside.
function signedArea(poly) {
    let s = 0;
    for (let i = 0, n = poly.length; i < n; i++) {
        const [x1, y1] = poly[i], [x2, y2] = poly[(i + 1) % n];
        s += x1 * y2 - x2 * y1;                    // twice the signed area of the triangle (0, p_i, p_i+1)
    }
    return s / 2;
}

function gcd(a, b) { a = Math.abs(a); b = Math.abs(b); while (b) [a, b] = [b, a % b]; return a; }

// lattice polygon: boundary points B, and interior points I from Pick's theorem A = I + B/2 - 1
function latticeCounts(poly) {
    let B = 0;
    for (let i = 0, n = poly.length; i < n; i++) { const [x1, y1] = poly[i], [x2, y2] = poly[(i + 1) % n]; B += gcd(x2 - x1, y2 - y1); }
    const A = Math.abs(signedArea(poly));
    return { area: A, boundary: B, interior: A - B / 2 + 1 };
}

// 1 inside, 0 on the boundary, -1 outside
function pointInPolygon(poly, p) {
    let inside = false;
    for (let i = 0, n = poly.length; i < n; i++) {
        const a = poly[i], b = poly[(i + 1) % n];
        const c = (b[0] - a[0]) * (p[1] - a[1]) - (b[1] - a[1]) * (p[0] - a[0]);
        if (c === 0 && Math.min(a[0], b[0]) <= p[0] && p[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= p[1] && p[1] <= Math.max(a[1], b[1])) return 0;
        // count edges crossing the horizontal ray to the right of p (half-open in y)
        if ((a[1] > p[1]) !== (b[1] > p[1])) {
            const x = a[0] + (p[1] - a[1]) * (b[0] - a[0]) / (b[1] - a[1]);
            if (x > p[0]) inside = !inside;
        }
    }
    return inside ? 1 : -1;
}
// the shoelace sum one edge at a time, for the step-through figure
function shoelaceSteps(poly) {
    const n = poly.length, frames = [{ line: 0, edge: -1, sum: 0, note: 'start with A = 0' }];
    let s = 0;
    for (let i = 0; i < n; i++) {
        const [x1, y1] = poly[i], [x2, y2] = poly[(i + 1) % n], t = x1 * y2 - x2 * y1;
        s += t;
        frames.push({ line: 1, edge: i, term: t / 2, sum: s / 2, note: 'edge ' + (i + 1) + ': the triangle from the origin has signed area ' + t / 2 + ' (' + (t > 0 ? 'counter-clockwise, added' : t < 0 ? 'clockwise, subtracted' : 'flat') + '); A = ' + s / 2 });
    }
    const L = n >= 3 ? latticeCounts(poly) : { boundary: 0, interior: 0 };
    frames.push({ line: 2, edge: -1, sum: s / 2, note: 'A = ' + s / 2 + (s > 0 ? ', counter-clockwise' : s < 0 ? ', clockwise' : '') + '; B = ' + L.boundary + ' from the gcds, so Pick gives I = |A| - B/2 + 1 = ' + L.interior });
    return frames;
}
// the shoelace sum in three dimensions: faces are lists of corner indices, counter-clockwise seen from outside;
// each face is cut into a fan of triangles (a, b, c), and each with the origin is a tetrahedron of volume a . (b x c) / 6
function polyhedronVolume(P, faces) {
    let s = 0;
    for (const f of faces)
        for (let k = 1; k + 1 < f.length; k++) {
            const [a, b, c] = [P[f[0]], P[f[k]], P[f[k + 1]]];
            s += a[0] * (b[1] * c[2] - b[2] * c[1]) + a[1] * (b[2] * c[0] - b[0] * c[2]) + a[2] * (b[0] * c[1] - b[1] * c[0]);
        }
    return s / 6;
}
// END core
