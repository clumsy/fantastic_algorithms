'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the small triangle: its three terms, its area, and its dots
    const small = [[1, 1], [4, 1], [1, 3]], terms = small.map(([x, y], i) => { const [u, v] = small[(i + 1) % 3]; return x * v - u * y; });
    ok(terms.join() === '-3,11,-2' && C.signedArea(small) === 3 && C.latticeCounts(small).interior === 1 && C.latticeCounts(small).boundary === 6 && C.pointInPolygon(small, [2, 2]) === 1 && C.signedArea(small.slice().reverse()) === -3, 'the small triangle ' + JSON.stringify(C.latticeCounts(small)));
    // random simple lattice polygons: a star-shaped polygon around a centre, vertices sorted by angle
    for (let t = 0; t < 300; t++) {
        const n = 3 + R(8), cx = 10, cy = 10;
        let pts = Array.from({ length: n }, () => [R(21), R(21)]).filter(([x, y]) => x !== cx || y !== cy);
        pts = [...new Map(pts.map(p => [Math.atan2(p[1] - cy, p[0] - cx).toFixed(9), p])).values()].sort((a, b) => Math.atan2(a[1] - cy, a[0] - cx) - Math.atan2(b[1] - cy, b[0] - cx));
        if (pts.length < 3) continue;
        // sorted by angle, the polygon is simple only if it surrounds the centre: every angular gap below pi
        const ang = pts.map(p => Math.atan2(p[1] - cy, p[0] - cx));
        if (ang.some((x, i) => ((i + 1 < ang.length ? ang[i + 1] : ang[0] + 2 * Math.PI) - x) >= Math.PI)) continue;
        const { area, boundary, interior } = C.latticeCounts(pts);
        let I = 0, B = 0, cells = 0;
        for (let x = -1; x <= 22; x++) for (let y = -1; y <= 22; y++) { const r = C.pointInPolygon(pts, [x, y]); if (r === 1) I++; else if (r === 0) B++; }
        for (let x = 0; x < 21; x++) for (let y = 0; y < 21; y++) { let k = 0; const S = 8; for (let a = 0; a < S; a++) for (let b = 0; b < S; b++) if (C.pointInPolygon(pts, [x + (a + 0.5) / S, y + (b + 0.5) / S]) === 1) k++; cells += k / (S * S); }
        if (Math.abs(C.signedArea(pts)) < 1e-9) continue;          // degenerate (all on a line)
        ok(B === boundary, 'boundary points ' + B + ' vs ' + boundary);
        ok(I === interior, 'interior points ' + I + ' vs Pick ' + interior);
        ok(Math.abs(cells - area) < 0.08 * Math.max(1, area) + 1, 'area ' + area + ' vs sampled ' + cells);
        ok(C.signedArea(pts) > 0 && C.signedArea(pts.slice().reverse()) < 0, 'orientation sign');
    }
    ok(C.signedArea([[0, 0], [4, 0], [4, 3]]) === 6, 'triangle');
    for (let t = 0; t < 200; t++) {                // the step-through ends with the same area and Pick count
        const n = 3 + R(8), P = Array.from({ length: n }, () => [R(15), R(15)]), fr = C.shoelaceSteps(P), last = fr[fr.length - 1];
        ok(fr.length === n + 2 && last.sum === C.signedArea(P) && fr[n].sum === last.sum, 'shoelace steps');
        ok(last.note.endsWith('I = |A| - B/2 + 1 = ' + C.latticeCounts(P).interior), 'Pick in the last step');
    }
    // the volume of boxes anywhere in space, with quadrilateral faces counter-clockwise from outside
    const boxFaces = [[0, 3, 2, 1], [4, 5, 6, 7], [0, 1, 5, 4], [2, 3, 7, 6], [1, 2, 6, 5], [0, 4, 7, 3]];
    ok(C.polyhedronVolume([[0,0,0],[2,0,0],[2,3,0],[0,3,0],[0,0,4],[2,0,4],[2,3,4],[0,3,4]], boxFaces) === 24, 'the 2 x 3 x 4 box');
    for (let t = 0; t < 300; t++) {
        const o = [R(41) - 20, R(41) - 20, R(41) - 20], d = [1 + R(9), 1 + R(9), 1 + R(9)];
        const P = [[0,0,0],[1,0,0],[1,1,0],[0,1,0],[0,0,1],[1,0,1],[1,1,1],[0,1,1]].map(q => q.map((v, k) => o[k] + v * d[k]));
        ok(C.polyhedronVolume(P, boxFaces) === d[0] * d[1] * d[2], 'box volume');
        ok(C.polyhedronVolume(P, boxFaces.map(f => f.slice().reverse())) === -d[0] * d[1] * d[2], 'inside-out box');
    }
    const tet = [[0, 2, 1], [0, 1, 3], [1, 2, 3], [0, 3, 2]];      // Reeve's tetrahedra: volume r / 6
    for (let r = 1; r <= 20; r++) ok(Math.abs(C.polyhedronVolume([[0,0,0],[1,0,0],[0,1,0],[1,1,r]], tet) - r / 6) < 1e-12, 'Reeve r = ' + r);
};
