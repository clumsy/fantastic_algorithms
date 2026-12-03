// BEGIN core
// Delaunay triangulation by Bowyer-Watson: insert points one at a time; the
// triangles whose circumcircle contains the new point form a cavity, which is
// re-triangulated by joining its boundary to the point. Starts from a "super
// triangle" around everything and drops the triangles that touch it at the end.
function circumcircle(a, b, c) {
    const d = 2 * (a[0] * (b[1] - c[1]) + b[0] * (c[1] - a[1]) + c[0] * (a[1] - b[1]));
    const a2 = a[0] * a[0] + a[1] * a[1], b2 = b[0] * b[0] + b[1] * b[1], c2 = c[0] * c[0] + c[1] * c[1];
    const x = (a2 * (b[1] - c[1]) + b2 * (c[1] - a[1]) + c2 * (a[1] - b[1])) / d;
    const y = (a2 * (c[0] - b[0]) + b2 * (a[0] - c[0]) + c2 * (b[0] - a[0])) / d;
    return { x, y, r2: (a[0] - x) ** 2 + (a[1] - y) ** 2 };
}

// The three corners of the starting triangle are points at infinity, in the directions
// DIRS. A circle through one or two of them is a half-plane, so the inside-the-circle
// test stays exact for any input, with no "big enough" super triangle to choose.
const DIRS = [[0, 1], [-0.8660254, -0.5], [0.8660254, -0.5]];
const orient2 = (a, b, c) => (b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0]);

function delaunay(points, trace = null) {        // returns triangles as index triples
    const n = points.length;
    if (n < 3) return [];
    const real = v => v < n;
    const inside = (t, p) => {                    // is p strictly inside t's circumcircle?
        const inf = t.v.filter(v => !real(v)), fin = t.v.filter(real);
        if (inf.length === 0) return (p[0] - t.cc.x) ** 2 + (p[1] - t.cc.y) ** 2 < t.cc.r2;
        if (inf.length === 3) return true;
        if (inf.length === 1) {                   // the half-plane beyond the real edge, towards the infinite corner
            const [a, b] = fin.map(v => points[v]), w = DIRS[inf[0] - n], far = [a[0] + w[0], a[1] + w[1]];
            return orient2(a, b, p) * orient2(a, b, far) > 0;
        }
        const a = points[fin[0]], w1 = DIRS[inf[0] - n], w2 = DIRS[inf[1] - n];     // two infinite corners
        const b = [a[0] + w2[0] - w1[0], a[1] + w2[1] - w1[1]], far = [a[0] + w1[0], a[1] + w1[1]];
        return orient2(a, b, p) * orient2(a, b, far) > 0;
    };
    const make = (a, b, c) => ({ v: [a, b, c], cc: real(a) && real(b) && real(c) ? circumcircle(points[a], points[b], points[c]) : null });
    let tris = [make(n, n + 1, n + 2)];
    for (let i = 0; i < n; i++) {
        const p = points[i], bad = [], keep = [];
        for (const t of tris) (inside(t, p) ? bad : keep).push(t);
        const edges = new Map();                  // cavity boundary: edges of exactly one bad triangle
        for (const t of bad) for (let k = 0; k < 3; k++) {
            const a = t.v[k], b = t.v[(k + 1) % 3], key = a < b ? a + ',' + b : b + ',' + a;
            edges.set(key, edges.has(key) ? null : [a, b]);
        }
        tris = keep;
        const fresh = [...edges.values()].filter(Boolean).map(e => make(e[0], e[1], i));
        tris.push(...fresh);
        if (trace) trace.push({ point: i, removed: bad.map(t => t.v), added: fresh.map(t => t.v) });
    }
    return tris.filter(t => t.v.every(real)).map(t => t.v);
}

// the Voronoi diagram is dual: each Delaunay edge becomes the segment between the
// circumcentres of its two triangles
function voronoiEdges(points, tris) {
    const byEdge = new Map(), out = [];
    tris.forEach(t => {
        const c = circumcircle(points[t[0]], points[t[1]], points[t[2]]);
        for (let k = 0; k < 3; k++) { const a = t[k], b = t[(k + 1) % 3], key = a < b ? a + ',' + b : b + ',' + a; (byEdge.get(key) || byEdge.set(key, []).get(key)).push([c.x, c.y]); }
    });
    for (const cs of byEdge.values()) if (cs.length === 2) out.push(cs);
    return out;
}
// END core
