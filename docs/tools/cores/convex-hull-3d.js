// BEGIN core
// The convex hull in three dimensions, incrementally: start with a tetrahedron, then add the points one by one. A new
// point outside the hull sees some faces (it is on their outer side); those are removed, and the boundary of the
// removed patch, its horizon, is joined to the new point by new triangles. O(n^2) as written, O(n log n) expected with
// a conflict graph in random order (Clarkson and Shor, 1989). Points are integer [x, y, z]; no four are assumed coplanar,
// as in KACTL's version. Faces are triangles [a, b, c] of point indices, counter-clockwise seen from outside.
const sub3 = (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]];
const cross3 = (u, v) => [u[1] * v[2] - u[2] * v[1], u[2] * v[0] - u[0] * v[2], u[0] * v[1] - u[1] * v[0]];
const dot3 = (u, v) => u[0] * v[0] + u[1] * v[1] + u[2] * v[2];
// six times the signed volume of the tetrahedron a b c d: positive when d is on the side the normal of a b c points to
const orient3 = (a, b, c, d) => dot3(cross3(sub3(b, a), sub3(c, a)), sub3(d, a));
function hull3d(P) {
    const n = P.length;
    if (n < 4) return null;
    // a first tetrahedron from four points that are not coplanar
    let i0 = 0, i1 = 1, i2 = -1, i3 = -1;
    for (let k = 2; k < n && i2 < 0; k++) { const c = cross3(sub3(P[i1], P[i0]), sub3(P[k], P[i0])); if (c[0] || c[1] || c[2]) i2 = k; }
    for (let k = 2; k < n && i3 < 0 && i2 >= 0; k++) if (orient3(P[i0], P[i1], P[i2], P[k]) !== 0) i3 = k;
    if (i3 < 0) return null;
    const faces = new Map(); let nextId = 0;
    const addFace = (a, b, c) => faces.set(nextId++, [a, b, c]);
    if (orient3(P[i0], P[i1], P[i2], P[i3]) > 0) [i1, i2] = [i2, i1];     // make i3 lie below face i0 i1 i2
    addFace(i0, i1, i2); addFace(i0, i3, i1); addFace(i1, i3, i2); addFace(i2, i3, i0);
    for (let p = 0; p < n; p++) {
        if (p === i0 || p === i1 || p === i2 || p === i3) continue;
        const visible = [...faces].filter(([, [a, b, c]]) => orient3(P[a], P[b], P[c], P[p]) > 0);
        if (!visible.length) continue;                                 // inside the hull
        // the horizon: edges of visible faces whose reverse is not an edge of another visible face
        const edges = new Set(); visible.forEach(([, [a, b, c]]) => [[a, b], [b, c], [c, a]].forEach(([u, v]) => edges.add(u + ',' + v)));
        visible.forEach(([id]) => faces.delete(id));
        for (const e of edges) { const [u, v] = e.split(',').map(Number); if (!edges.has(v + ',' + u)) addFace(u, v, p); }
    }
    return [...faces.values()];
}
// volume and surface area: the signed volumes of the tetrahedra from the origin to every face add up to the volume
function polyhedronVolume(P, faces) { return faces.reduce((s, [a, b, c]) => s + dot3(P[a], cross3(P[b], P[c])), 0) / 6; }
function polyhedronArea(P, faces) { return faces.reduce((s, [a, b, c]) => { const v = cross3(sub3(P[b], P[a]), sub3(P[c], P[a])); return s + Math.hypot(...v) / 2; }, 0); }
// END core
