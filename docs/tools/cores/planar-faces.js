// BEGIN core
// Faces of a planar straight-line graph, and point location among them. Sort each vertex's neighbours by angle;
// then walking along a directed edge u -> v and leaving v by the edge just clockwise of v -> u keeps one face
// on the left, so every directed edge lies on exactly one face's boundary walk. Point location cuts the plane
// into vertical slabs at the vertices' x coordinates: inside a slab no two edges cross, so they are sorted by
// height, and two binary searches find the edge just below a point and so the face it is in.
function orient(a, b, c) { return Math.sign((b[0] - a[0]) * (c[1] - a[1]) - (b[1] - a[1]) * (c[0] - a[0])); }
function half(v) { return v[1] < 0 || (v[1] === 0 && v[0] < 0) ? 1 : 0; }
function angleCmp(u, v) { return half(u) - half(v) || -Math.sign(u[0] * v[1] - u[1] * v[0]); }

// faces: a list of boundary walks, each a list of vertex indices; edgeFace[u][k] is the face to the left of
// u -> adj[u][k]. Bounded faces have positive area (counter-clockwise walks); each connected component also has
// one outer walk, with negative area, or zero for a tree.
function planarFaces(points, edges) {
    const n = points.length, adj = Array.from({ length: n }, () => []);
    for (const [u, v] of edges) { adj[u].push(v); adj[v].push(u); }
    const dir = (u, v) => [points[v][0] - points[u][0], points[v][1] - points[u][1]];
    adj.forEach((A, u) => A.sort((a, b) => angleCmp(dir(u, a), dir(u, b))));                // counter-clockwise
    const pos = adj.map((A, u) => new Map(A.map((v, k) => [v, k])));                      // where v sits around u
    const edgeFace = adj.map(A => new Array(A.length).fill(-1)), faces = [], area = [];
    for (let u = 0; u < n; u++) for (let k = 0; k < adj[u].length; k++) {
        if (edgeFace[u][k] >= 0) continue;
        const f = faces.length, walk = [];
        let a = u, i = k, s = 0;
        while (edgeFace[a][i] < 0) {
            edgeFace[a][i] = f; walk.push(a);
            const b = adj[a][i], j = pos[b].get(a), deg = adj[b].length;
            s += points[a][0] * points[b][1] - points[b][0] * points[a][1];
            a = b; i = (j - 1 + deg) % deg;                     // the edge just clockwise of b -> a, around b
        }
        faces.push(walk); area.push(s / 2);
    }
    return { faces, area, adj, edgeFace };
}

// slabs: for each gap between consecutive distinct vertex x's, the edges spanning it, sorted from bottom to top,
// each with the face above it (the face left of the edge directed rightwards). O(n²) memory in the worst case;
// a persistent search tree shares the slabs' common parts and brings it to O(n) (Sarnak and Tarjan).
function buildLocator(points, edges, P = planarFaces(points, edges)) {
    const xs = [...new Set(points.map(p => p[0]))].sort((a, b) => a - b), slabs = [];
    const faceAbove = (u, v) => P.edgeFace[u][P.adj[u].indexOf(v)];                      // u left of v
    for (let s = 0; s + 1 < xs.length; s++) {
        const xm = (xs[s] + xs[s + 1]) / 2, list = [];
        for (const [a, b] of edges) {
            const [u, v] = points[a][0] < points[b][0] ? [a, b] : [b, a];
            if (points[u][0] <= xs[s] && points[v][0] >= xs[s + 1]) {
                const y = points[u][1] + (points[v][1] - points[u][1]) * (xm - points[u][0]) / (points[v][0] - points[u][0]);
                list.push({ u, v, y, face: faceAbove(u, v) });
            }
        }
        list.sort((p, q) => p.y - q.y);
        slabs.push(list);
    }
    return { xs, slabs, points, faces: P };
}

// the face containing q, or -1 for the unbounded face, in a connected graph (where the walk with area <= 0 is the
// unbounded face); points on an edge or a slab boundary report the face just above or to the right. Two binary
// searches: O(log n).
function locatePoint(L, q) {
    const { xs, slabs, points } = L;
    let lo = 0, hi = xs.length - 1;
    if (!(q[0] >= xs[0] && q[0] < xs[hi])) return -1;
    while (hi - lo > 1) { const m = (lo + hi) >> 1; if (xs[m] <= q[0]) lo = m; else hi = m; }
    const S = slabs[lo];
    let a = -1, b = S.length;                                  // the last edge with q on or above it
    while (b - a > 1) { const m = (a + b) >> 1; if (orient(points[S[m].u], points[S[m].v], q) >= 0) a = m; else b = m; }
    return a < 0 || L.faces.area[S[a].face] <= 0 ? -1 : S[a].face;
}
// END core
