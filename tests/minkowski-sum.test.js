'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const randomConvex = (k, s, ox = 0, oy = 0) => { let pts = []; while (pts.length < 3) { pts = C.convexHull(Array.from({ length: k }, () => [ox + R(2 * s + 1) - s, oy + R(2 * s + 1) - s])); } return pts; };
    const area = P => Math.abs(P.reduce((a, [x, y], i) => { const [u, v] = P[(i + 1) % P.length]; return a + x * v - y * u; }, 0)) / 2;
    const key = P => C.lowestFirst(P).map(p => p.join(',')).join(' ');
    for (let t = 0; t < 2000; t++) {
        const P = randomConvex(3 + R(10), 1 + R(20)), Q = randomConvex(3 + R(10), 1 + R(20));
        const S = C.minkowski(P, Q), H = C.convexHull(S), want = C.convexHull(P.flatMap(p => Q.map(q => [p[0] + q[0], p[1] + q[1]])));
        ok(key(H) === key(want), 'sum = hull of all pairwise sums');
        ok(S.length <= P.length + Q.length, 'at most n + m vertices');
        ok(S.every((a, i) => C.cross(a, S[(i + 1) % S.length], S[(i + 2) % S.length]) >= 0), 'convex, counter-clockwise');
        // collision against a brute-force test: some vertex inside the other, or two edges crossing
        const Q2 = randomConvex(3 + R(6), 1 + R(10), R(41) - 20, R(41) - 20);
        const segX = (a, b, c, d) => { const d1 = C.cross(c, d, a), d2 = C.cross(c, d, b), d3 = C.cross(a, b, c), d4 = C.cross(a, b, d); if (((d1 > 0 && d2 < 0) || (d1 < 0 && d2 > 0)) && ((d3 > 0 && d4 < 0) || (d3 < 0 && d4 > 0))) return true; const on = (p, q, r) => C.cross(p, q, r) === 0 && Math.min(p[0], q[0]) <= r[0] && r[0] <= Math.max(p[0], q[0]) && Math.min(p[1], q[1]) <= r[1] && r[1] <= Math.max(p[1], q[1]); return on(c, d, a) || on(c, d, b) || on(a, b, c) || on(a, b, d); };
        const brute = P.some(p => C.insideConvex(Q2, p)) || Q2.some(q => C.insideConvex(P, q)) || P.some((a, i) => Q2.some((c, j) => segX(a, P[(i + 1) % P.length], c, Q2[(j + 1) % Q2.length])));
        ok(C.collide(P, Q2) === brute, 'collision');
    }
    // a square plus itself is the square scaled by 2: 4 times the area
    const sq = [[0, 0], [1, 0], [1, 1], [0, 1]];
    ok(area(C.minkowski(sq, sq)) === 4, 'square + square');
    {
    // the post's examples: two boxes, and a triangle with a square
    const box = (w, h) => [[0, 0], [w, 0], [w, h], [0, h]], tidy = P => C.convexHull(P);
    ok(JSON.stringify(tidy(C.minkowski(box(3, 1), box(1, 2)))) === JSON.stringify(tidy(box(4, 3))), 'boxes');
    ok(JSON.stringify(C.minkowski([[0, 0], [4, 1], [1, 3]], box(2, 2))) === '[[0,0],[2,0],[6,1],[6,3],[3,5],[1,5],[0,2]]', 'triangle and square');
    }
    return 'Minkowski sums of 2000 random convex pairs equal the hull of all pairwise sums, with at most n + m vertices; collision tests match brute force';
};
