'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: every pairwise intersection point (and box corner) inside all half-planes; their hull's area
    const brute = (lines, box) => {
        const all = [...lines, C.halfPlane(-box, -box, box, -box), C.halfPlane(box, -box, box, box), C.halfPlane(box, box, -box, box), C.halfPlane(-box, box, -box, -box)];
        const pts = [];
        for (let i = 0; i < all.length; i++) for (let j = i + 1; j < all.length; j++) {
            const d = all[i].dx * all[j].dy - all[i].dy * all[j].dx; if (Math.abs(d) < 1e-12) continue;
            const [x, y] = C.meet(all[i], all[j]);
            if (all.every(L => C.side(L, x, y) > -1e-6 * Math.hypot(L.dx, L.dy))) pts.push([x, y]);
        }
        if (pts.length < 3) return 0;
        pts.sort((a, b) => a[0] - b[0] || a[1] - b[1]);
        const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
        const lo = [], hi = [];
        for (const p of pts) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }
        for (const p of pts.slice().reverse()) { while (hi.length >= 2 && cr(hi[hi.length - 2], hi[hi.length - 1], p) <= 0) hi.pop(); hi.push(p); }
        return C.polygonArea([...lo.slice(0, -1), ...hi.slice(0, -1)]);
    };
    let empty = 0, full = 0;
    for (let t = 0; t < 2000; t++) {
        const n = 1 + R(12), box = 100, lines = [];
        for (let i = 0; i < n; i++) {
            // lines through random points with random directions, biased to keep a region around the origin
            const x = R(161) - 80, y = R(161) - 80, a = Math.random() * 2 * Math.PI;
            let L = C.halfPlane(x, y, x + Math.cos(a), y + Math.sin(a));
            if (R(3) && C.side(L, 0, 0) < 0) L = C.halfPlane(x, y, x - Math.cos(a), y - Math.sin(a));
            lines.push(L);
        }
        const P = C.intersectHalfPlanes(lines, box), want = brute(lines, box), got = P.length ? C.polygonArea(P) : 0;
        ok(Math.abs(got - want) < 1e-6 * Math.max(1, want), 'area ' + got + ' vs ' + want + ' for ' + JSON.stringify(lines.map(L => [L.x, L.y, +L.dx.toFixed(3), +L.dy.toFixed(3)])));
        if (P.length) { full++; ok(P.every(([x, y]) => lines.every(L => C.side(L, x, y) > -1e-6)), 'corners inside'); } else empty++;
    }
    // parallel and duplicate lines, and the kernel of a star-shaped polygon
    const sq = [[0, 0], [10, 0], [10, 10], [0, 10]];
    ok(Math.abs(C.polygonArea(C.kernel(sq)) - 100) < 1e-9, 'kernel of a square is itself');
    const star = Array.from({ length: 10 }, (_, i) => { const r = i % 2 ? 4 : 10, a = Math.PI * i / 5; return [r * Math.cos(a), r * Math.sin(a)]; });
    const K = C.kernel(star);
    const edges = star.map(([x, y], i) => C.halfPlane(x, y, ...star[(i + 1) % 10]));
    ok(K.length === 10 && Math.abs(C.polygonArea(K) - brute(edges, 1e6)) < 1e-6, 'kernel of a five-pointed star, area ' + C.polygonArea(K) + ' vs ' + brute(edges, 1e6));
    ok(C.intersectHalfPlanes([C.halfPlane(0, 0, 1, 0), C.halfPlane(0, -1, -1, -1)]).length === 0, 'two facing-away half-planes');
    {
    // the post's two rooms, like an L and like a U
    ok(C.polygonArea(C.kernel([[0, 0], [6, 0], [6, 3], [3, 3], [3, 6], [0, 6]])) === 9 && C.kernel([[0, 0], [6, 0], [6, 5], [4, 5], [4, 2], [2, 2], [2, 5], [0, 5]]).length === 0, 'two rooms');
    }
    return 'areas match brute force over all pairwise intersections on 2000 random sets (' + full + ' non-empty, ' + empty + ' empty); the kernel of a fat five-pointed star is a decagon of area ' + C.polygonArea(K).toFixed(2) + ', a third of the star';
};
