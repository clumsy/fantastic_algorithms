'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const hull = pts => { const p = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), lo = [], hi = []; for (const q of p) { while (lo.length >= 2 && C.cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); } for (const q of p.reverse()) { while (hi.length >= 2 && C.cr(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); } return [...lo.slice(0, -1), ...hi.slice(0, -1)]; };
    const dot = (d, p) => d[0] * p[0] + d[1] * p[1], near = (p, q) => Math.hypot(p[0] - q[0], p[1] - q[1]) < 1e-7;
    let lines = 0, misses = 0, touches = 0, sides = 0;
    for (let t = 0; t < 1500; t++) {
        const s = 2 + R(30), P = hull(Array.from({ length: 3 + R(40) }, () => [R(2 * s + 1) - s, R(2 * s + 1) - s]));
        if (P.length < 3) continue;
        // rotate the starting corner, since the searches treat index 0 specially
        const r = R(P.length), Q = [...P.slice(r), ...P.slice(0, r)];
        for (let k = 0; k < 20; k++) {
            const d = [R(21) - 10, R(21) - 10]; if (!d[0] && !d[1]) continue;
            ok(dot(d, Q[C.extremeVertex(Q, d)]) === dot(d, Q[C.extremeLinear(Q, d)]), 'extreme vertex');
            // lines through random points, through corners, and along sides
            const a = k % 4 === 0 ? Q[R(Q.length)] : [R(2 * s + 5) - s - 2, R(2 * s + 5) - s - 2];
            let b = k % 4 === 1 ? Q[(Q.indexOf(a) + 1) % Q.length] || [a[0] + d[0], a[1] + d[1]] : [a[0] + d[0], a[1] + d[1]];
            if (b[0] === a[0] && b[1] === a[1]) continue;
            const got = C.chord(a, b, Q), want = C.chordLinear(a, b, Q);
            ok((got === null) === (want === null), 'hit or miss ' + JSON.stringify([a, b, Q, got, want]));
            if (got) { const [p, q] = got, t = x => (x[0] - a[0]) * d[0] + (x[1] - a[1]) * d[1], A = t(p) <= t(q) ? [p, q] : [q, p]; ok(near(A[0], want[0]) || near(A[1], want[0]) , 'chord ' + JSON.stringify([a, b, Q, got, want])); ok(near(got[0], want[0]) && near(got[1], want[1]) || near(got[0], want[1]) && near(got[1], want[0]), 'chord ends ' + JSON.stringify([a, b, Q, got, want])); }
            const h = C.lineHull(a, b, Q); if (h[0] < 0) misses++; else if (h[1] < 0) touches++; else if (h[0] === h[1]) sides++;
            lines++;
        }
    }
    ok(misses > 1000 && touches > 100 && sides > 100, 'cases ' + [misses, touches, sides]);
    // a polygon with 100,000 corners on a parabola: the search takes O(log n) steps
    const N = 100000, big = Array.from({ length: N }, (_, i) => [i, i * i]), t0 = Date.now();
    for (let k = 0; k < 2000; k++) { const x = R(N); C.lineHull([x, -1], [x + 1, 2 * x + 1e9], big); }
    {
    // the post's table with eight corners and the line 5y - x = 16
    const eight = [[2, 0], [6, 0], [8, 2], [8, 6], [6, 8], [2, 8], [0, 6], [0, 2]];
    ok(eight.map(([x, y]) => 5 * y - x).join() === '-2,-6,2,22,34,38,30,10' && C.extremeVertex(eight, [-1, 5]) === 5 && C.extremeVertex(eight, [1, -5]) === 1 && C.lineHull([-1, 3], [9, 5], eight).slice().sort().join() === '2,6', 'eight corners');
    }
    return 'extreme vertices and chords matched an O(n) scan and clipping for ' + lines.toLocaleString('en-US') + ' lines against 1,500 random convex polygons, including ' + misses + ' misses, ' + touches + ' lines touching one corner and ' + sides + ' along a side; 2,000 lines against a polygon of 100,000 corners took ' + (Date.now() - t0) + ' ms';
};
