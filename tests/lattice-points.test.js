'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const B = x => BigInt(x);
    for (let t = 0; t < 3000; t++) {
        const n = B(R(60)), m = B(1 + R(40)), a = B(R(100)), b = B(R(100));
        ok(C.floorSum(n, m, a, b) === C.floorSumNaive(n, m, a, b), 'floor sum ' + [n, m, a, b]);
    }
    // Pick and Ehrhart against counting the points of random lattice polygons (convex, so the count is easy)
    const inside = (P, x, y) => { let s = 0; for (let i = 0; i < P.length; i++) { const [x1, y1] = P[i], [x2, y2] = P[(i + 1) % P.length]; const c = (x2 - x1) * (y - y1) - (y2 - y1) * (x - x1); if (c < 0) return -1; if (c === 0) s = 1; } return s ? 0 : 1; };
    for (let t = 0; t < 400; t++) {
        const pts = Array.from({ length: 3 + R(8) }, () => [R(25), R(25)]).sort((a, b) => a[0] - b[0] || a[1] - b[1]);
        const cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]), lo = [], hi = [];
        for (const q of pts) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
        for (const q of pts.slice().reverse()) { while (hi.length >= 2 && cr(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); }
        const P = [...lo.slice(0, -1), ...hi.slice(0, -1)]; if (P.length < 3) continue;
        let I = 0, Bd = 0; for (let x = 0; x <= 24; x++) for (let y = 0; y <= 24; y++) { const r = inside(P, x, y); if (r > 0) I++; else if (r === 0) Bd++; }
        const k = C.pick(P.map(([x, y]) => [B(x), B(y)]));
        ok(k.interior === B(I) && k.boundary === B(Bd), 'Pick ' + JSON.stringify(P));
        const s = 1 + R(3), Ps = P.map(([x, y]) => [x * s, y * s]); let all = 0; for (let x = 0; x <= 24 * s; x++) for (let y = 0; y <= 24 * s; y++) if (inside(Ps, x, y) >= 0) all++;
        ok(C.ehrhart(P.map(([x, y]) => [B(x), B(y)]), s) === B(all), 'Ehrhart at t = ' + s);
    }
    // huge: the triangle (0,0), (p,0), (p,q) via the floor sum agrees with Pick
    for (let t = 0; t < 200; t++) {
        const p = B(1 + R(1e9)) * B(1 + R(1e9)), q = B(1 + R(1e9)) * B(1 + R(1e9));
        const k = C.pick([[0n, 0n], [p, 0n], [p, q]]), all = k.interior + k.boundary;
        const viaFloor = C.floorSum(p + 1n, p, q, 0n) + p + 1n;   // columns x = 0..p: floor(q x / p) + 1 points each
        ok(viaFloor === all, 'triangle via floor sum');
    }
    const big = C.floorSum(10n ** 18n, 999999937n, 123456789n, 42n);
    {
    // the post's five days, the picture with eleven columns, and the triangle, once and twice as large
    const F = (...v) => C.floorSum(...v.map(x => BigInt(x))); ok(F(5, 8, 11, 0) === 12n && F(5, 8, 3, 0) === 2n && F(11, 8, 5, 3) === 34n, 'five days');
    const tri = [[0n, 0n], [4n, 0n], [4n, 3n]], pk = C.pick(tri); ok(pk.area2 === 12n && pk.boundary === 8n && pk.interior === 3n && C.ehrhart(tri, 2) === 33n, 'triangle');
    }
    return 'floor sums match brute force on 3000 inputs; Pick and Ehrhart match point counts on 400 random lattice polygons; triangles with 18-digit sides agree with Pick; the sum for n = 10^18 has ' + big.toString().length + ' digits';
};
