'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rnd = s => [R(2 * s + 1) - s, R(2 * s + 1) - s, R(2 * s + 1) - s];
    // brute force: a triple is a hull face when every other point is strictly on one side of its plane
    const brute = P => { const F = new Set(); for (let a = 0; a < P.length; a++) for (let b = a + 1; b < P.length; b++) for (let c = b + 1; c < P.length; c++) { let pos = 0, neg = 0; for (let d = 0; d < P.length; d++) if (d !== a && d !== b && d !== c) { const o = C.orient3(P[a], P[b], P[c], P[d]); if (o > 0) pos++; else if (o < 0) neg++; } if (!pos || !neg) F.add([a, b, c].join()); } return F; };
    const generic = P => { for (let a = 0; a < P.length; a++) for (let b = a + 1; b < P.length; b++) for (let c = b + 1; c < P.length; c++) for (let d = c + 1; d < P.length; d++) if (C.orient3(P[a], P[b], P[c], P[d]) === 0) return false; return true; };
    let sets = 0;
    for (let t = 0; t < 300; t++) {
        const P = Array.from({ length: 4 + R(16) }, () => rnd(1000));
        if (!generic(P)) continue;
        const F = C.hull3d(P), want = brute(P);
        ok(F.length === want.size && F.every(f => want.has(f.slice().sort((x, y) => x - y).join())), 'faces');
        // outward and closed: every point is on or below every face, each edge appears once in each direction
        ok(F.every(([a, b, c]) => P.every((p, i) => C.orient3(P[a], P[b], P[c], p) <= 0)), 'outward');
        const E = new Set(); F.forEach(([a, b, c]) => [[a, b], [b, c], [c, a]].forEach(e => E.add(e.join())));
        ok([...E].every(e => E.has(e.split(',').reverse().join())) && E.size === 3 * F.length, 'closed surface');
        const V = new Set(F.flat()).size; ok(V - E.size / 2 + F.length === 2, 'Euler');
        sets++;
    }
    // volumes and areas of known solids: a cube of side 2 (with a nudged corner to stay generic) and a big random hull
    const cube = [[0, 0, 0], [200, 0, 1], [0, 200, 2], [0, 3, 200], [200, 200, 3], [200, 5, 200], [7, 200, 200], [200, 200, 200]], F = C.hull3d(cube);
    ok(Math.abs(C.polyhedronVolume(cube, F) - 8e6) < 8e6 * 0.05 && Math.abs(C.polyhedronArea(cube, F) - 24e4) < 24e4 * 0.05, 'cube');
    // points on a sphere are all on the hull
    const S = Array.from({ length: 300 }, () => { let v; do v = rnd(1000); while (Math.hypot(...v) < 100); const k = 100000 / Math.hypot(...v); return v.map(x => Math.round(x * k)); });
    const FS = C.hull3d(S), on = new Set(FS.flat()).size;
    ok(on > 290, 'sphere points ' + on);
    {
        // the post's pyramid: P is inside, Q sees one face and R two, and each new corner brings two faces
        const pyr = [[0, 0, 0], [6, 0, 0], [0, 6, 0], [0, 0, 6]], F0 = C.hull3d(pyr), sees = p => F0.filter(f => C.orient3(...f.map(i => pyr[i]), p) > 0).length;
        ok([[1, 1, 1], [3, 3, 3], [4, 4, -1]].map(p => sees(p) + ' ' + C.hull3d([...pyr, p]).length).join() === '0 4,1 6,2 6', 'pyramid');
    }
    return 'the incremental hull matched the brute-force face list on ' + sets + ' random point sets, with outward faces, a closed surface and V - E + F = 2 every time; a cube of side 200 with its corners nudged off the grid had volume ' + C.polyhedronVolume(cube, F).toFixed(0) + ' (8,000,000 unnudged) and area ' + C.polyhedronArea(cube, F).toFixed(0) + ' (240,000); ' + on + ' of 300 points on a sphere were hull vertices, with ' + FS.length + ' faces';
};
