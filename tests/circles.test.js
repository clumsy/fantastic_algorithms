'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const dist = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]);
    const onCircle = (K, p, e = 1e-7) => Math.abs(dist(K.c, p) - K.r) <= e * (1 + K.r);
    const lineDist = (a, b, p) => Math.abs(C.cross(C.sub(b, a), C.sub(p, a))) / dist(a, b);
    const circ = s => ({ c: [R(2 * s + 1) - s, R(2 * s + 1) - s], r: 1 + R(s) });

    // circle and line: the number of points from the integer discriminant, each point on both
    let cl = [0, 0, 0];
    for (let t = 0; t < 20000; t++) {
        const K = circ(8), a = [R(25) - 12, R(25) - 12], b = [R(25) - 12, R(25) - 12];
        if (a[0] === b[0] && a[1] === b[1]) continue;
        const P = C.circleLine(K, a, b), d = C.sub(b, a), w = C.sub(K.c, a);
        const disc = K.r * K.r * C.dot(d, d) - C.cross(d, w) ** 2;          // > 0 two points, = 0 tangent, < 0 none
        ok(P.length === (disc > 0 ? 2 : disc === 0 ? 1 : 0), 'circleLine count ' + JSON.stringify([K, a, b, P]));
        P.forEach(p => ok(onCircle(K, p) && lineDist(a, b, p) < 1e-7, 'circleLine point'));
        if (P.length === 2) ok(C.dot(C.sub(P[1], P[0]), d) > 0, 'ordered along the line');
        cl[P.length]++;
    }
    // two circles: the count from integer comparisons of d² with (r1 ± r2)², each point on both
    let cc = [0, 0, 0], same = 0;
    for (let t = 0; t < 20000; t++) {
        const A = circ(6), B = circ(6), X = C.circleCircle(A, B), d2 = C.dot(C.sub(B.c, A.c), C.sub(B.c, A.c));
        if (d2 === 0 && A.r === B.r) { ok(X.kind === 'same', 'same circle'); same++; continue; }
        const n = d2 === 0 || d2 > (A.r + B.r) ** 2 || d2 < (A.r - B.r) ** 2 ? 0 : d2 === (A.r + B.r) ** 2 || d2 === (A.r - B.r) ** 2 ? 1 : 2;
        ok(X.points.length === n, 'circleCircle count ' + JSON.stringify([A, B, X]));
        X.points.forEach(p => ok(onCircle(A, p) && onCircle(B, p), 'circleCircle point ' + JSON.stringify([A, B, p])));
        cc[n]++;
    }
    ok(cl.every(c => c > 100) && cc.every(c => c > 300) && same > 10, 'cases covered ' + [cl, cc, same]);

    // tangents from a point: each touches the circle at a right angle to the radius
    for (let t = 0; t < 5000; t++) {
        const K = circ(8), p = [R(41) - 20, R(41) - 20], T = C.tangentsFromPoint(K, p), d2 = C.dot(C.sub(p, K.c), C.sub(p, K.c));
        ok(T.length === (d2 > K.r * K.r ? 2 : d2 === K.r * K.r ? 1 : 0), 'tangent count');
        if (T.length === 2) T.forEach(q => ok(onCircle(K, q) && Math.abs(C.dot(C.sub(q, K.c), C.sub(p, q))) < 1e-7 * (1 + d2), 'right angle'));
    }
    // common tangents: 4, 3, 2, 1 or 0 by how the circles sit; every one touches both at the radius's right angle
    const byCase = {};
    for (let t = 0; t < 20000; t++) {
        const A = circ(6), B = circ(6), d2 = C.dot(C.sub(B.c, A.c), C.sub(B.c, A.c));
        if (d2 === 0) continue;
        const T = C.commonTangents(A, B), s2 = (A.r + B.r) ** 2, f2 = (A.r - B.r) ** 2;
        const want = d2 > s2 ? 4 : d2 === s2 ? 3 : d2 > f2 ? 2 : d2 === f2 ? 1 : 0;
        ok(T.length === want, 'tangent count ' + JSON.stringify([A, B, T.length, want]));
        byCase[want] = (byCase[want] || 0) + 1;
        for (const { p, q, inner } of T) {
            ok(onCircle(A, p) && onCircle(B, q), 'touch points on the circles');
            if (dist(p, q) > 1e-9) {
                ok(Math.abs(lineDist(p, q, A.c) - A.r) < 1e-7 && Math.abs(lineDist(p, q, B.c) - B.r) < 1e-7, 'tangent to both');
                const sa = Math.sign(C.cross(C.sub(q, p), C.sub(A.c, p))), sb = Math.sign(C.cross(C.sub(q, p), C.sub(B.c, p)));
                ok(inner ? sa !== sb : sa === sb, 'inner tangents separate the centres, outer ones do not');
            }
        }
    }
    ok([0, 1, 2, 3, 4].every(k => byCase[k] > 50), 'all tangent cases ' + JSON.stringify(byCase));

    // areas against counting the centres of a fine grid of cells
    const grid = (inside, x0, x1, y0, y1, n) => { let c = 0; const hx = (x1 - x0) / n, hy = (y1 - y0) / n; for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (inside([x0 + (i + 0.5) * hx, y0 + (j + 0.5) * hy])) c++; return c * hx * hy; };
    const inPoly = (P, q) => { let w = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) if ((P[i][1] > q[1]) !== (P[j][1] > q[1]) && q[0] < P[i][0] + (P[j][0] - P[i][0]) * (q[1] - P[i][1]) / (P[j][1] - P[i][1])) w = !w; return w; };
    let worst = 0;
    for (let t = 0; t < 60; t++) {
        const A = circ(5), B = circ(5), L = C.lensArea(A, B), g = grid(p => dist(p, A.c) <= A.r && dist(p, B.c) <= B.r, -11, 11, -11, 11, 600);
        ok(Math.abs(L - g) < 0.05 + 0.002 * g, 'lens ' + [L, g]);
        // a random star-shaped polygon, in either orientation
        const n = 3 + R(9), K = circ(5), P = Array.from({ length: n }, (_, i) => { const a = 2 * Math.PI * (i + Math.random() * 0.8) / n, rr = 1 + Math.random() * 9; return [rr * Math.cos(a), rr * Math.sin(a)]; });
        if (t % 2) P.reverse();
        const A2 = C.circlePolygonArea(K, P), g2 = grid(p => dist(p, K.c) <= K.r && inPoly(P, p), -11, 11, -11, 11, 600);
        ok(Math.abs(A2 - g2) < 0.05 + 0.002 * g2, 'circle in polygon ' + [A2, g2]);
        worst = Math.max(worst, Math.abs(A2 - g2));
    }
    // limits: a polygon inside the circle gives its own area, a circle inside the polygon gives πr²
    ok(Math.abs(C.circlePolygonArea({ c: [0, 0], r: 10 }, [[-1, -1], [2, -1], [0, 3]]) - 6) < 1e-12, 'polygon inside');
    ok(Math.abs(C.circlePolygonArea({ c: [0, 0], r: 1 }, [[-5, -5], [5, -5], [5, 5], [-5, 5]]) - Math.PI) < 1e-12, 'circle inside');
    {
        // the post's numbers: the string, the path under water, the two masts, the belts and the areas
        const pond = { c: [0, 0], r: 5 }, near = (x, y) => Math.abs(x - y) < 1e-9;
        ok(C.circleLine(pond, [-10, 3], [10, 3]).map(p => p.join()).join(' ') === '-4,3 4,3', 'path');
        ok(C.circleCircle({ c: [0, 0], r: 13 }, { c: [14, 0], r: 15 }).points.map(p => p.join()).join(' ') === '5,-12 5,12', 'masts');
        ok(C.commonTangents({ c: [0, 0], r: 8 }, { c: [13, 0], r: 3 }).map(t => dist(t.p, t.q)).every((d, i) => near(d, i < 2 ? 12 : Math.sqrt(48))), 'belts');
        ok(near(dist(C.tangentsFromPoint({ c: [0, 0], r: 3 }, [5, 0])[0], [5, 0]), 4) && (25 * Math.acos(0.6)).toFixed(1) === '23.2' && C.lensArea({ c: [0, 0], r: 13 }, { c: [14, 0], r: 15 }).toFixed(0) === '239', 'areas');
    }
    return 'circle-line and circle-circle counts matched integer tests (' + cl.join('/') + ' with 0/1/2 line points, ' + cc.join('/') + ' circle points, ' + same + ' identical); common tangents numbered 0 to 4 as the circles sit (' + [0, 1, 2, 3, 4].map(k => byCase[k]).join('/') + ') and each touched both circles; lens and circle-polygon areas matched a 600 x 600 grid count (worst difference ' + worst.toFixed(3) + ')';
};
