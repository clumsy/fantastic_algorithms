// BEGIN core
// The Minkowski sum of two convex polygons P and Q, {p + q}, is a convex polygon whose edges
// are the edges of P and Q together, sorted by angle. Start both at their lowest vertex
// (smallest y, then x) and merge the two edge sequences like two sorted lists: O(n + m).
// P and Q collide exactly when the origin lies in P + (-Q).
function cross(o, a, b) { return (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]); }
function lowestFirst(P) {                         // rotate a counter-clockwise polygon to start at its lowest vertex
    let k = 0;
    for (let i = 1; i < P.length; i++) if (P[i][1] < P[k][1] || (P[i][1] === P[k][1] && P[i][0] < P[k][0])) k = i;
    return [...P.slice(k), ...P.slice(0, k)];
}
function minkowski(P0, Q0) {
    const P = lowestFirst(P0), Q = lowestFirst(Q0), n = P.length, m = Q.length, out = [];
    let i = 0, j = 0;
    while (i < n || j < m) {
        out.push([P[i % n][0] + Q[j % m][0], P[i % n][1] + Q[j % m][1]]);
        const e = [P[(i + 1) % n][0] - P[i % n][0], P[(i + 1) % n][1] - P[i % n][1]], f = [Q[(j + 1) % m][0] - Q[j % m][0], Q[(j + 1) % m][1] - Q[j % m][1]];
        const c = i >= n ? -1 : j >= m ? 1 : e[0] * f[1] - e[1] * f[0];   // which edge turns less
        if (c >= 0) i++;
        if (c <= 0) j++;
    }
    return out;
}

function negate(P) { return P.map(([x, y]) => [-x, -y]); }       // still counter-clockwise: a half turn

function convexHull(points) {                     // Andrew's monotone chain, counter-clockwise, no collinear points
    const p = points.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]);
    if (p.length < 3) return p;
    const lo = [], hi = [];
    for (const q of p) { while (lo.length >= 2 && cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of p.reverse()) { while (hi.length >= 2 && cross(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); }
    return [...lo.slice(0, -1), ...hi.slice(0, -1)];
}

function insideConvex(P, pt) { return P.every((a, i) => cross(a, P[(i + 1) % P.length], pt) >= 0); }   // O(n), on the boundary counts

function collide(P, Q) { return insideConvex(minkowski(P, negate(Q)), [0, 0]); }   // collinear vertices are harmless here
// END core
