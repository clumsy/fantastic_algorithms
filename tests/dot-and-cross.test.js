'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const P = s => [R(2 * s + 1) - s, R(2 * s + 1) - s];
    const near = (a, b, e = 1e-9) => Math.abs(a - b) <= e * (1 + Math.abs(a) + Math.abs(b));

    // the walk of the post from (0, 0) to (3, 1): tree, stone and well, dog and lamp, the fence and the distance
    const to = [3, 1], tree = [1, 2], stone = [2, 0], here = [0, 0];
    ok([tree, stone, [6, 2]].map(p => C.cross(to, p)).join() === '5,-2,0' && [tree, [-1, 1], [-1, 3]].map(p => C.dot(to, p)).join() === '5,-2,0' && C.orient([2, 1], [5, 2], [3, 3]) === 1, 'left, right, in front, behind');
    ok(C.cross(C.sub(stone, tree), C.sub(here, tree)) === -4 && C.cross(C.sub(stone, tree), C.sub(to, tree)) === 3, 'seen along the fence');
    const hit = C.segmentIntersection(here, to, tree, stone); ok(near(hit.p[0], 12 / 7) && near(hit.p[1], 4 / 7) && near(hit.p[0], 1 + 5 / 7), 'where you hit the fence');
    ok(near(C.distToLine(here, to, tree), 5 / Math.sqrt(10)) && C.distToLine(here, to, tree).toFixed(2) === '1.58' && C.closestOnSegment(here, to, tree).join() === '1.5,0.5' && near(C.angle(to, tree), Math.PI / 4), 'distance and angle');
    ok(C.cross([0.3, 0.1], [0.9, 0.3]) < 0 && C.cross([0.1, 0.3], [0.3, 0.9]) > 0 && C.cross([3, 1], [9, 3]) === 0, 'rounding makes 0 into left or right');

    // segment tests against an independent rule: solve a + t r = c + u s with integers, then compare
    // t and u against [0, 1] without dividing; parallel segments by overlapping projections onto r
    function brute(a, b, c, d) {
        const r = C.sub(b, a), s = C.sub(d, c), den = C.cross(r, s), w = C.sub(c, a);
        if (r[0] === 0 && r[1] === 0 && s[0] === 0 && s[1] === 0) return a[0] === c[0] && a[1] === c[1];
        if (r[0] === 0 && r[1] === 0) return C.onSegment(c, d, a);
        if (s[0] === 0 && s[1] === 0) return C.onSegment(a, b, c);
        if (den === 0) {
            if (C.cross(w, r) !== 0) return false;                       // parallel, different lines
            const rr = C.dot(r, r), t0 = C.dot(w, r), t1 = C.dot(C.sub(d, a), r);
            return Math.max(Math.min(t0, t1), 0) <= Math.min(Math.max(t0, t1), rr);
        }
        let tn = C.cross(w, s), un = C.cross(w, r), dd = den;
        if (dd < 0) { tn = -tn; un = -un; dd = -dd; }
        return tn >= 0 && tn <= dd && un >= 0 && un <= dd;
    }
    const onBoth = (p, a, b, c, d) => [[a, b], [c, d]].every(([x, y]) => C.distToSegment(x, y, p) < 1e-9);
    let tests = 0, hits = 0, overlaps = 0, parallel = 0;
    for (let t = 0; t < 60000; t++) {
        const s = 1 + R(t < 30000 ? 4 : 40), a = P(s), b = P(s), c = P(s), d = P(s);
        if (t % 5 === 0) { c[0] = a[0] + (b[0] - a[0]) * R(3) - (b[0] - a[0]); c[1] = a[1] + (b[1] - a[1]) * R(3) - (b[1] - a[1]); }   // force collinear cases
        const want = brute(a, b, c, d), got = C.segmentsIntersect(a, b, c, d);
        ok(got === want, 'segmentsIntersect ' + JSON.stringify([a, b, c, d]) + ' ' + got);
        tests++;
        const x = C.segmentIntersection(a, b, c, d);
        ok((x !== null) === want, 'segmentIntersection agrees');
        if (C.cross(C.sub(b, a), C.sub(d, c)) === 0) parallel++;
        if (x) {
            hits++;
            ok(onBoth(x.p, a, b, c, d), 'point on both ' + JSON.stringify([a, b, c, d, x]));
            if (x.kind === 'segment') {
                overlaps++;
                ok(onBoth(x.q, a, b, c, d), 'overlap end on both');
                // nothing of the two segments' common part lies outside p q: the midpoints just beyond fail
                const m = [(x.p[0] + x.q[0]) / 2, (x.p[1] + x.q[1]) / 2];
                ok(onBoth(m, a, b, c, d), 'overlap midpoint');
                const e = C.sub(x.q, x.p), out1 = [x.q[0] + e[0] * 0.01, x.q[1] + e[1] * 0.01], out2 = [x.p[0] - e[0] * 0.01, x.p[1] - e[1] * 0.01];
                ok(!onBoth(out1, a, b, c, d) && !onBoth(out2, a, b, c, d), 'overlap is maximal ' + JSON.stringify([a, b, c, d, x]));
            }
        }
        // distance between segments against sampling both of them finely
        if (t < 3000) {
            const D = C.segmentDistance(a, b, c, d);
            let m = Infinity;
            for (let i = 0; i <= 200; i++) { const p = [a[0] + (b[0] - a[0]) * i / 200, a[1] + (b[1] - a[1]) * i / 200]; m = Math.min(m, C.distToSegment(c, d, p)); }
            ok(D <= m + 1e-9 && (want ? D === 0 : D > 0), 'segmentDistance lower bound ' + [D, m]);
            ok(m - D < 0.2 * s, 'segmentDistance close to sampled');
            // the closest point on a segment against sampling it
            const q = P(s), cp = C.closestOnSegment(a, b, q);
            let best = Infinity;
            for (let i = 0; i <= 1000; i++) { const p = [a[0] + (b[0] - a[0]) * i / 1000, a[1] + (b[1] - a[1]) * i / 1000]; best = Math.min(best, Math.hypot(p[0] - q[0], p[1] - q[1])); }
            const dq = Math.hypot(cp[0] - q[0], cp[1] - q[1]);
            ok(dq <= best + 1e-9 && best - dq < 0.01 * s, 'closestOnSegment ' + [dq, best]);
            if (a[0] !== b[0] || a[1] !== b[1]) ok(C.distToLine(a, b, q) <= dq + 1e-9, 'line distance at most segment distance');
        }
    }
    ok(hits > 15000 && overlaps > 300 && parallel > 3000, 'cases covered ' + [hits, overlaps, parallel]);

    // lines: the equation holds at both points, the intersection is on both lines, and t, u locate it
    let lines = 0;
    for (let t = 0; t < 5000; t++) {
        const a = P(50), b = P(50), c = P(50), d = P(50);
        if (a[0] === b[0] && a[1] === b[1]) continue;
        const L = C.lineThrough(a, b);
        ok(L.a * a[0] + L.b * a[1] === L.c && L.a * b[0] + L.b * b[1] === L.c, 'lineThrough');
        if (c[0] === d[0] && c[1] === d[1]) continue;
        const x = C.lineIntersection(a, b, c, d);
        if (x.kind === 'point') {
            lines++;
            ok(C.distToLine(a, b, x.p) < 1e-7 && C.distToLine(c, d, x.p) < 1e-7, 'meet on both lines');
            ok(near(c[0] + x.u * (d[0] - c[0]), x.p[0], 1e-7) && near(c[1] + x.u * (d[1] - c[1]), x.p[1], 1e-7), 'u parameter');
        } else ok(C.cross(C.sub(b, a), C.sub(d, c)) === 0, 'parallel only when the directions are');
    }

    // the angle from both products matches atan2 differences; sorting by angle without atan2
    for (let t = 0; t < 5000; t++) {
        const u = P(30), v = P(30);
        if ((u[0] === 0 && u[1] === 0) || (v[0] === 0 && v[1] === 0)) continue;
        let w = Math.atan2(v[1], v[0]) - Math.atan2(u[1], u[0]);
        if (w <= -Math.PI) w += 2 * Math.PI; if (w > Math.PI) w -= 2 * Math.PI;
        ok(Math.abs(C.angle(u, v) - w) < 1e-12, 'angle');
        ok(C.dot(u, v) === 0 ? Math.abs(Math.abs(C.angle(u, v)) - Math.PI / 2) < 1e-12 : true, 'perpendicular');
    }
    const ang = v => { const a = Math.atan2(v[1], v[0]); return a < 0 ? a + 2 * Math.PI : a; };
    for (let t = 0; t < 300; t++) {
        const V = Array.from({ length: 2 + R(40) }, () => P(20)).filter(v => v[0] || v[1]);
        const A = V.slice().sort(C.byAngle), B = V.slice().sort((p, q) => ang(p) - ang(q));
        ok(A.every((p, i) => ang(p) === ang(B[i])), 'byAngle order');
    }
    // the cross product is twice the triangle's area and its sign is the turn; |cross|^2 + dot^2 = |u|^2 |v|^2
    for (let t = 0; t < 2000; t++) {
        const u = P(1000), v = P(1000);
        ok(C.cross(u, v) ** 2 + C.dot(u, v) ** 2 === C.dot(u, u) * C.dot(v, v), 'Lagrange identity');
        ok(C.orient([0, 0], u, v) === -C.orient([0, 0], v, u), 'antisymmetric');
    }
    // exactness: points 1e7 apart and a third almost on their line are told apart without rounding
    ok(C.orient([0, 0], [10000000, 10000001], [20000000, 20000002]) === 0 && C.orient([0, 0], [10000000, 10000001], [20000000, 20000003]) === 1, 'exact orientation');
    return tests + ' segment pairs matched an integer parameter test (' + hits + ' meeting, ' + overlaps + ' overlapping along a line, ' + parallel + ' parallel); ' + lines + ' line intersections lie on both lines; distances matched sampling; angles matched atan2';
};
