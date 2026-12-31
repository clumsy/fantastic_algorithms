'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const hull = pts => { const p = pts.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), lo = [], hi = []; for (const q of p) { while (lo.length >= 2 && C.cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); } for (const q of p.reverse()) { while (hi.length >= 2 && C.cross(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); } return [...lo.slice(0, -1), ...hi.slice(0, -1)]; };
    let counts = [0, 0, 0];
    for (let t = 0; t < 3000; t++) {
        const s = 1 + R(15), P = hull(Array.from({ length: 3 + R(25) }, () => [R(2 * s + 1) - s, R(2 * s + 1) - s]));
        if (P.length < 3) continue;
        const qs = [...P, ...Array.from({ length: 30 }, () => [R(2 * s + 5) - s - 2, R(2 * s + 5) - s - 2])];
        P.forEach((a, i) => { const b = P[(i + 1) % P.length]; qs.push([(a[0] + b[0]) / 2, (a[1] + b[1]) / 2]); });   // points on edges
        for (const q of qs) { const w = C.locateLinear(P, q), g = C.locate(P, q); ok(g === w, 'locate ' + JSON.stringify(q) + ' in ' + JSON.stringify(P) + ': ' + g + ' vs ' + w); counts[w + 1]++; }
    }
    ok(counts.every(c => c > 1000), 'all three outcomes are tested: ' + counts);
    // big polygons: O(log n) steps
    const N = 100000, P = C.parabolaPolygon(N);
    ok(P.every((a, i) => C.cross(a, P[(i + 1) % P.length], P[(i + 2) % P.length]) > 0), 'strictly convex');
    let steps = 0;
    for (let t = 0; t < 2000; t++) { const x = R(N + 10) - 5, q = [x, x * x + R(2 * N) - N]; let k = 0; const g = C.locate(P, q, () => k++); steps = Math.max(steps, k); if (t < 200) ok(g === C.locateLinear(P, q), 'big polygon'); }
    ok(steps <= 18, 'binary search steps ' + steps);
    {
    // the post's meadow: looks at 4, 2 and 3, and the sheep is inside
    const M = [[2, 0], [7, 0], [10, 3], [10, 6], [7, 9], [3, 9], [0, 6], [0, 3]], looks = [];
    ok(C.locate(M, [8, 6], s => { if (s.mid >= 0) looks.push(s.mid); }) === 1 && looks.join() === '4,2,3', 'the sheep ' + looks);
    }
    return 'inside, boundary and outside answers match the O(n) test on 3000 random polygons (' + counts.join(' / ') + ' outside / boundary / inside); 100000 corners take at most ' + steps + ' steps';
};
