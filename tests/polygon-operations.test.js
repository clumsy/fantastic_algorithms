'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const inPoly = (P, q) => { let w = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] > q[1]) !== (b[1] > q[1]) && q[0] < a[0] + (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1])) w = !w; } return w; };
    // random simple polygons: star-shaped around the origin, counter-clockwise, integer corners
    const star = (n, s) => { const ang = Array.from({ length: n }, () => Math.random() * 2 * Math.PI).sort((a, b) => a - b); return ang.map(a => { const r = 1 + Math.random() * s; return [Math.round(r * Math.cos(a)), Math.round(r * Math.sin(a))]; }).filter((p, i, A) => i === 0 || p[0] !== A[i - 1][0] || p[1] !== A[i - 1][1]); };
    const simple = P => { const n = P.length; if (n < 3) return false; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { if (Math.abs(i - j) <= 1 || (i === 0 && j === n - 1)) continue; const [a, b, c, d] = [P[i], P[(i + 1) % n], P[j], P[(j + 1) % n]]; const o = (p, q, r) => Math.sign(C.cross3(p, q, r)); if (o(a, b, c) * o(a, b, d) <= 0 && o(c, d, a) * o(c, d, b) <= 0) return false; } return C.signedArea(P) > 0; };
    const randPoly = (n, s, dx = 0, dy = 0) => { for (;;) { const P = star(n, s).map(([x, y]) => [x + dx, y + dy]); if (simple(P)) return P; } };
    const grid = (inside, x0, x1, y0, y1, n) => { let c = 0; const hx = (x1 - x0) / n, hy = (y1 - y0) / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (inside([x0 + (i + 0.5) * hx + 1.3e-7, y0 + (j + 0.5) * hy + 2.9e-7])) c++; return c * hx * hy; };

    // cutting: the two sides add up to the whole, and each side's area matches counting grid cells
    let cuts = 0;
    for (let t = 0; t < 200; t++) {
        const P = randPoly(3 + R(10), 10), s = [R(21) - 10, R(21) - 10], e = [R(21) - 10, R(21) - 10];
        if (s[0] === e[0] && s[1] === e[1]) continue;
        const L = C.polygonCut(P, s, e), Rt = C.polygonCut(P, e, s), aL = L.length ? C.signedArea(L) : 0, aR = Rt.length ? C.signedArea(Rt) : 0;
        ok(Math.abs(aL + aR - C.signedArea(P)) < 1e-9, 'sides add up');
        const g = grid(q => inPoly(P, q) && C.cross3(s, e, q) > 0, -12, 12, -12, 12, 397);
        const per = Q => Q.reduce((t, p, i) => t + Math.hypot(p[0] - Q[(i + 1) % Q.length][0], p[1] - Q[(i + 1) % Q.length][1]), 0);
        ok(Math.abs(aL - g) < 0.06 * (per(P) + 34) / 2, 'left side ' + JSON.stringify([aL, g, P, s, e, L]));
        cuts++;
    }
    // centroids against the average of grid cells inside
    for (let t = 0; t < 100; t++) {
        const P = randPoly(3 + R(10), 10), c = C.centroid(P);
        let sx = 0, sy = 0, k = 0;
        const n = 300, x0 = Math.min(...P.map(p => p[0])), y0 = Math.min(...P.map(p => p[1])), wx = Math.max(...P.map(p => p[0])) - x0, wy = Math.max(...P.map(p => p[1])) - y0; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) { const q = [x0 + (i + 0.5) * wx / n + 1.3e-7, y0 + (j + 0.5) * wy / n + 2.9e-7]; if (inPoly(P, q)) { sx += q[0]; sy += q[1]; k++; } }
        ok(Math.hypot(c[0] - sx / k, c[1] - sy / k) < 0.01 * Math.max(wx, wy), 'centroid ' + [c, sx / k, sy / k]);
    }
    ok(C.centroid([[0, 0], [4, 0], [4, 2], [0, 2]]).join() === '2,1', 'rectangle centroid');
    // union areas against counting grid cells covered by any polygon, with overlapping and shared edges
    let worst = 0;
    for (let t = 0; t < 60; t++) {
        const k = 1 + R(4), polys = Array.from({ length: k }, () => randPoly(3 + R(8), 6, R(9) - 4, R(9) - 4));
        if (t % 4 === 0) polys.push(polys[0].map(p => [p[0], p[1]]));                         // an identical copy
        if (t % 4 === 1) polys.push([[-3, -3], [3, -3], [3, 3], [-3, 3]], [[3, -3], [6, -3], [6, 3], [3, 3]]);   // a shared edge
        const U = C.polygonUnionArea(polys), g = grid(q => polys.some(P => inPoly(P, q)), -12, 12, -12, 12, 499);
        ok(Math.abs(U - g) < 0.048 * polys.reduce((t, P) => t + P.reduce((u, p, i) => u + Math.hypot(p[0] - P[(i + 1) % P.length][0], p[1] - P[(i + 1) % P.length][1]), 0), 0) / 2, 'union ' + [U, g]);
        worst = Math.max(worst, Math.abs(U - g));
    }
    ok(Math.abs(C.polygonUnionArea([[[0, 0], [2, 0], [2, 2], [0, 2]], [[1, 1], [3, 1], [3, 3], [1, 3]]]) - 7) < 1e-12, 'two squares');
    ok(Math.abs(C.polygonUnionArea([[[0, 0], [2, 0], [2, 2], [0, 2]], [[0, 0], [2, 0], [2, 2], [0, 2]]]) - 4) < 1e-12, 'the same square twice');
    return cuts + ' cuts split random polygons into sides that add up and match a grid count; centroids matched the average of grid cells; union areas of up to 6 overlapping polygons, with copies and shared edges, matched a 499 x 499 grid count (worst difference ' + worst.toFixed(3) + ')';
    {
    // the post's L: area, balance point, the cut at height 3, and two squares that overlap
    const ell = [[0, 0], [6, 0], [6, 2], [2, 2], [2, 6], [0, 6]], bal = C.centroid(ell), low = C.polygonCut(ell, [9, 3], [-9, 3]), sq = (x, y) => [[x, y], [x + 4, y], [x + 4, y + 4], [x, y + 4]];
    ok(C.signedArea(ell) === 20 && bal.every(v => Math.abs(v - 2.2) < 1e-12) && Math.abs(C.signedArea(low) - 14) < 1e-12 && low.length === 6 && Math.abs(C.polygonUnionArea([sq(0, 0), sq(2, 2)]) - 28) < 1e-9, 'the L ' + bal + ' ' + JSON.stringify(low));
    }
};
