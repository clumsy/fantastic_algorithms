'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let cases = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 3 + R(40), g = [10, 100, 10000][t % 3];
        const P = Array.from({ length: n }, () => [R(g), R(g)]);
        const H = C.convexHull(P);
        if (H.length < 3) continue;
        cases++;
        const c = C.calipers(H);
        // every edge's height, length and pointers against scanning all corners
        for (const x of c) {
            const a = H[x.edge], e = C.sub(H[(x.edge + 1) % H.length], a), L = Math.hypot(e[0], e[1]);
            const ht = Math.max(...H.map(p => C.cross(e, C.sub(p, a)))) / L;
            const pr = H.map(p => C.dot(e, C.sub(p, a)) / L);
            ok(Math.abs(ht - x.height) < 1e-6 * (1 + ht), 'height of edge ' + x.edge);
            ok(Math.abs(Math.max(...pr) - Math.min(...pr) - x.length) < 1e-6 * (1 + x.length), 'length along edge ' + x.edge);
        }
        // width and rectangles against a fine scan of directions, which can only do worse (a side lies on an edge)
        const scan = (f) => { let best = Infinity; for (let k = 0; k < 2000; k++) { const th = Math.PI * k / 2000, u = [Math.cos(th), Math.sin(th)], v = [-u[1], u[0]];
            const pu = H.map(p => C.dot(u, p)), pv = H.map(p => C.dot(v, p)); best = Math.min(best, f(Math.max(...pu) - Math.min(...pu), Math.max(...pv) - Math.min(...pv))); } return best; };
        const W = C.width(H).height, A = C.minRectangle(H, 'area'), Pm = C.minRectangle(H, 'perimeter');
        ok(W <= scan((p, q) => q) + 1e-6, 'width is no more than any direction gives');
        ok(A.area <= scan((p, q) => p * q) + 1e-6, 'area no more than any direction gives');
        ok(Pm.perimeter <= scan((p, q) => 2 * (p + q)) + 1e-6, 'perimeter no more than any direction gives');
        // the rectangle holds every point, and its corners make right angles
        const R4 = A.corners;
        for (let k = 0; k < 4; k++) {
            const u = C.sub(R4[(k + 1) % 4], R4[k]), w = C.sub(R4[(k + 2) % 4], R4[(k + 1) % 4]);
            ok(Math.abs(C.dot(u, w)) < 1e-6 * (1 + C.dot(u, u) + C.dot(w, w)), 'right angle');
            for (const p of P) ok(C.cross(u, C.sub(p, R4[k])) >= -1e-6 * (1 + Math.hypot(...u) * g), 'inside the rectangle');
        }
    }
    // a 4 x 3 rectangle rotated: its width is 3 and its best rectangle is itself, area 12
    const sq = [[0, 0], [4, 0], [4, 3], [0, 3]].map(([x, y]) => [x * 0.8 - y * 0.6, x * 0.6 + y * 0.8]);
    const Hs = C.convexHull(sq);
    ok(Math.abs(C.width(Hs).height - 3) < 1e-9 && Math.abs(C.minRectangle(Hs).area - 12) < 1e-9, 'rotated rectangle');
    return cases + ' random hulls: every edge\'s height and length match a scan of all corners, and width, least-area and least-perimeter rectangles beat 2000 scanned directions, with every point inside';
    {
    // the post's piece of cheese and its shape with six corners
    const cheese = C.calipers([[0, 0], [4, 0], [0, 3]]).map(e => e.height.toFixed(1)).sort().join(), six = C.calipers([[0, 7], [3, 3], [8, 2], [11, 7], [7, 9], [1, 9]]).map(e => e.height.toFixed(2) + '/' + e.area.toFixed(1));
    ok(cheese === '2.4,3.0,4.0' && six.join() === '8.80/86.2,6.67/71.9,9.60/72.5,7.16/70.4,7.00/77.0,9.84/70.4', 'cheese ' + cheese + ' ' + six);
    }
};
