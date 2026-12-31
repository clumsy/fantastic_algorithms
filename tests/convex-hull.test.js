'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(30), g = t % 2 ? 6 : 1000, P = Array.from({ length: n }, () => [R(g), R(g)]);
        const H = C.convexHull(P), uniq = [...new Set(P.map(p => p.join()))].map(s => s.split(',').map(Number));
        // brute force: a point is a hull vertex iff it is not inside or on any triangle / segment of other points
        // instead check: every point is inside or on the hull, the hull is strictly convex and ccw, and its vertices are input points
        const h = H.length;
        if (uniq.length >= 3 && !uniq.every(p => C.cross(uniq[0], uniq[1], p) === 0)) {
            for (let i = 0; i < h; i++) ok(C.cross(H[i], H[(i + 1) % h], H[(i + 2) % h]) > 0, 'strictly convex, counter-clockwise');
            for (const p of uniq) for (let i = 0; i < h; i++) ok(C.cross(H[i], H[(i + 1) % h], p) >= 0, 'all points inside');
        }
        for (const p of H) ok(uniq.some(q => q.join() === p.join()), 'vertices are input points');
        if (uniq.length === n && n >= 3) { const fr = C.hullSteps(P), last = fr[fr.length - 1], idx = last.lower.concat(last.upper); ok(idx.map(i => P[i].join()).join('|') === H.map(p => p.join()).join('|'), 'steps give the same hull'); }
        // diameter against all pairs
        let best = 0; for (const a of uniq) for (const b of uniq) best = Math.max(best, Math.hypot(a[0] - b[0], a[1] - b[1]));
        ok(Math.abs(C.diameter(H).d - best) < 1e-9, 'diameter ' + C.diameter(H).d + ' vs ' + best);
    }
    const n = 200000, P = Array.from({ length: n }, () => { const a = Math.random() * 2 * Math.PI, r = Math.sqrt(Math.random()); return [r * Math.cos(a), r * Math.sin(a)]; });
    {
    // the post's six nails, and the turn at B
    const nails = { A: [0, 2], B: [2, 0], C: [3, 1], D: [3, 4], E: [5, 0], F: [6, 3] }, band = C.convexHull(Object.values(nails)).map(p => Object.keys(nails).find(k => nails[k].join() === p.join())).join('');
    ok('ABEFDABEFD'.includes(band) && band.length === 5 && C.cross(nails.A, nails.B, nails.C) === 4, 'six nails ' + band);
    }
    return '2e5 points in a disk: ' + C.convexHull(P).length + ' hull vertices';
};
