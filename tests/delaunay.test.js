'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const hullSize = P => { const S = P.slice().sort((a, b) => a[0] - b[0] || a[1] - b[1]), cr = (o, a, b) => (a[0] - o[0]) * (b[1] - o[1]) - (a[1] - o[1]) * (b[0] - o[0]);
        const lo = [], up = []; for (const p of S) { while (lo.length > 1 && cr(lo[lo.length - 2], lo[lo.length - 1], p) <= 0) lo.pop(); lo.push(p); }
        for (const p of S.reverse()) { while (up.length > 1 && cr(up[up.length - 2], up[up.length - 1], p) <= 0) up.pop(); up.push(p); } return lo.length + up.length - 2; };
    for (let t = 0; t < 3000; t++) {
        const n = 3 + R(40), P = Array.from({ length: n }, () => [Math.random() * 1000, Math.random() * 1000]), T = C.delaunay(P);
        ok(T.length === 2 * n - 2 - hullSize(P), 'triangle count 2n - 2 - h: ' + T.length);
        for (const tr of T) {                     // the empty circle property
            const c = C.circumcircle(P[tr[0]], P[tr[1]], P[tr[2]]);
            for (let i = 0; i < n; i++) if (!tr.includes(i)) ok((P[i][0] - c.x) ** 2 + (P[i][1] - c.y) ** 2 > c.r2 * (1 - 1e-9), 'empty circumcircle');
        }
        const area = T.reduce((s, [a, b, c]) => s + Math.abs((P[b][0] - P[a][0]) * (P[c][1] - P[a][1]) - (P[b][1] - P[a][1]) * (P[c][0] - P[a][0])) / 2, 0);
        ok(area > 0, 'non-empty');
    }
    const n = 3000, P = Array.from({ length: n }, () => [Math.random(), Math.random()]), T = C.delaunay(P);
    return n + ' random points: ' + T.length + ' triangles (2n - 2 - h), ' + C.voronoiEdges(P, T).length + ' Voronoi edges between them';
    {
    // the post's four gauges, west, east, north and south: the cut goes from north to south
    const net = C.delaunay([[-3, 0], [3, 0], [0, 1], [0, -1]]); ok(net.length === 2 && net.every(t => t.includes(2) && t.includes(3)), 'the diamond ' + JSON.stringify(net));
    }
};
