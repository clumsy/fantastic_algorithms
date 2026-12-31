'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const minDist = P => { let m = Infinity; for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) m = Math.min(m, Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1])); return m; };
    // gaps: the share of the rectangle further than r from every point (where another point would fit)
    const gaps = (P, w, h, r, probes = 4000) => { let g = 0; for (let t = 0; t < probes; t++) { const x = Math.random() * w, y = Math.random() * h; if (P.every(p => Math.hypot(p[0] - x, p[1] - y) >= r)) g++; } return g / probes; };
    let worstGap = 0;
    for (let t = 0; t < 40; t++) {
        const w = 20 + R(80), h = 20 + R(80), r = 2 + R(8);
        const { points: P } = C.poissonDisk(w, h, r);
        ok(minDist(P) >= r - 1e-9, 'minimum distance ' + minDist(P) + ' < ' + r);
        ok(P.every(([x, y]) => x >= 0 && y >= 0 && x < w && y < h), 'inside');
        worstGap = Math.max(worstGap, gaps(P, w, h, r));
    }
    ok(worstGap < 0.03, 'almost maximal: gaps cover ' + worstGap);
    // density: about the same as dart throwing run to saturation
    const a = C.poissonDisk(100, 100, 3).points.length, b = C.dartThrowing(100, 100, 3, 20000).points.length;
    ok(Math.abs(a - b) / b < 0.1, 'density ' + a + ' vs ' + b);
    // every add comes from an active point within [r, 2r]
    const steps = []; const S = C.poissonDisk(60, 40, 4, 30, Math.random, s => steps.push(s));
    for (const s of steps) if (s.kind === 'add') { const d = Math.hypot(S.points[s.point][0] - S.points[s.from][0], S.points[s.point][1] - S.points[s.from][1]); ok(d >= 4 - 1e-9 && d <= 8 + 1e-9, 'ring'); }
    ok(steps.filter(s => s.kind === 'add').length === S.points.length - 1 && steps.filter(s => s.kind === 'retire').length === S.points.length, 'each point added once and retired once');
    {
    // the post's distances, and about one tree for every 14 square metres
    ok([[8, 6], [4, 9], [2, 4]].map(p => Math.hypot(p[0] - 5, p[1] - 5).toFixed(1)).join() === '3.2,4.1,3.2', 'distances');
    { const area = 300 * 300 / C.poissonDisk(300, 300, 3).points.length; ok(area > 12.5 && area < 15.5, 'one tree for ' + area); }
    }
    return 'no two points closer than r; at most ' + (100 * worstGap).toFixed(2) + '% of the area has room for another point; ' + a + ' points in 100 x 100 at r = 3, dart throwing ' + b;
};
