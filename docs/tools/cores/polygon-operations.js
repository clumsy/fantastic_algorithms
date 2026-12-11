// BEGIN core
// Three polygon operations from contest notebooks, each one pass over the edges with cross products:
// cutting a polygon by a line, its centroid, and the area of a union of polygons, which adds up only the
// stretches of each edge that no other polygon covers. Points are [x, y]; polygons are counter-clockwise.
function cross3(o, a, b) { return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); }
function signedArea(P) { let s = 0; P.forEach((p, i) => { const q = P[(i + 1) % P.length]; s += p[0] * q[1] - q[0] * p[1]; }); return s / 2; }

// the part of P on the left of the directed line s -> e (Sutherland-Hodgman with one clipping line). A concave
// polygon cut into several pieces comes back as one polygon joined along the line, with the right area.
function polygonCut(P, s, e) {
    const out = [];
    P.forEach((cur, i) => {
        const prev = P[(i + P.length - 1) % P.length], a = cross3(s, e, cur), b = cross3(s, e, prev);
        if ((a < 0) !== (b < 0)) { const t = a / (a - b); out.push([cur[0] + (prev[0] - cur[0]) * t, cur[1] + (prev[1] - cur[1]) * t]); }
        if (a >= 0) out.push(cur);
    });
    return out;
}

// the centroid: each edge's triangle with the origin weighs its signed area and pulls towards its own centroid
function centroid(P) {
    let x = 0, y = 0, A = 0;
    P.forEach((p, i) => { const q = P[(i + 1) % P.length], c = p[0] * q[1] - q[0] * p[1]; x += (p[0] + q[0]) * c; y += (p[1] + q[1]) * c; A += c; });
    return [x / (3 * A), y / (3 * A)];
}

// area of the union of counter-clockwise polygons. The union's boundary is made of the stretches of edges that
// lie outside every other polygon, and the shoelace sum over the boundary is the area. For each edge A B, record
// where other polygons' edges cross it (entering or leaving them), keep the uncovered stretches, and add their
// share of cross(A, B). Edges that overlap along a line are counted once, for the polygon with the lower index.
function polygonUnionArea(polys) {
    const sgn = v => (v > 0) - (v < 0);
    let total = 0;
    polys.forEach((P, i) => P.forEach((A, v) => {
        const B = P[(v + 1) % P.length], segs = [[0, 0], [1, 0]];
        polys.forEach((Q, j) => {
            if (i === j) return;
            Q.forEach((Cp, u) => {
                const D = Q[(u + 1) % Q.length], sc = sgn(cross3(A, B, Cp)), sd = sgn(cross3(A, B, D));
                if (sc !== sd) {
                    const sa = cross3(Cp, D, A), sb = cross3(Cp, D, B);
                    if (Math.min(sc, sd) < 0) segs.push([sa / (sa - sb), sgn(sc - sd)]);
                } else if (sc === 0 && sd === 0 && j < i && (B[0] - A[0]) * (D[0] - Cp[0]) + (B[1] - A[1]) * (D[1] - Cp[1]) > 0) {
                    const rat = (p, q) => q[0] !== 0 ? p[0] / q[0] : p[1] / q[1], ab = [B[0] - A[0], B[1] - A[1]];
                    segs.push([rat([Cp[0] - A[0], Cp[1] - A[1]], ab), 1], [rat([D[0] - A[0], D[1] - A[1]], ab), -1]);
                }
            });
        });
        segs.sort((p, q) => p[0] - q[0] || p[1] - q[1]);
        for (const s of segs) s[0] = Math.min(Math.max(s[0], 0), 1);
        let free = 0, cnt = segs[0][1];
        for (let k = 1; k < segs.length; k++) { if (!cnt) free += segs[k][0] - segs[k - 1][0]; cnt += segs[k][1]; }
        total += (A[0] * B[1] - A[1] * B[0]) * free;
    }));
    return total / 2;
}
// END core
