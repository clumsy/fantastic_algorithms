'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const same = (a, b) => a.p[0] === b.p[0] && a.p[1] === b.p[1] && a.q[0] === b.q[0] && a.q[1] === b.q[1];
    const rnd = () => R(1 << 30) / (1 << 30);
    let maps = 0, queries = 0, segs = 0;
    for (let t = 0; t < 300; t++) {
        const n = R(60), size = [40, 400, 20000][t % 3];
        const S = C.randomSegments(n, size, rnd);
        const M = C.buildMap(S, rnd), T = C.trapezoids(M), m = S.length;
        ok(T.length === 3 * m + 1, 'trapezoids ' + T.length + ' for ' + m + ' segments');
        // every query point: the trapezoid found has the segments directly above and below it and spans its x
        const segsN = S.map(([a, b]) => C.seg(a, b));
        for (let k = 0; k < 60; k++) {
            const q = [R(size) + 0.5, R(size) + 0.25];       // never on an endpoint's vertical
            if (q[0] <= M.box[0] || q[0] >= M.box[2] || q[1] <= M.box[1] || q[1] >= M.box[3]) continue;
            if (segsN.some(s => s.p[0] < q[0] && q[0] < s.q[0] && Math.abs(C.yAt(s, q[0]) - q[1]) < 1e-9)) continue;
            const tr = C.locate(M, q);
            let up = null, dn = null;
            for (const s of segsN) if (s.p[0] < q[0] && q[0] < s.q[0]) {
                const y = C.yAt(s, q[0]);
                if (y > q[1] && (!up || y < C.yAt(up, q[0]))) up = s;
                if (y < q[1] && (!dn || y > C.yAt(dn, q[0]))) dn = s;
            }
            ok(tr.leftp[0] < q[0] && q[0] < tr.rightp[0], 'x range');
            ok(up ? same(tr.top, up) : tr.top.p[1] === M.box[3], 'segment above');
            ok(dn ? same(tr.bottom, dn) : tr.bottom.p[1] === M.box[1], 'segment below');
            queries++;
        }
        // the trapezoids tile the box: their areas add up to the box's
        const area = T.reduce((a, tr) => { const c = C.corners(tr); return a + (c[1][0] - c[0][0]) * ((c[3][1] - c[0][1]) + (c[2][1] - c[1][1])) / 2; }, 0);
        const [L, B, Rr, Tp] = M.box;
        ok(Math.abs(area - (Rr - L) * (Tp - B)) < 1e-6 * (Rr - L) * (Tp - B), 'areas ' + area);
        for (const tr of T) for (const c of [tr.leftp, tr.rightp])
            ok(C.yAt(tr.bottom, c[0]) <= c[1] + 1e-9 && c[1] <= C.yAt(tr.top, c[0]) + 1e-9, 'corner inside');
        maps++; segs += m;
    }
    const big = C.randomSegments(1000, 1 << 20, rnd, 1 << 16), Mb = C.buildMap(big, rnd);
    ok(C.trapezoids(Mb).length === 3 * big.length + 1, 'big map');
    let steps = 0, worst = 0;
    for (let k = 0; k < 10000; k++) { const path = []; C.locate(Mb, [R(1 << 20) + 0.5, R(1 << 20) + 0.25], path); steps += path.length; worst = Math.max(worst, path.length); }
    const Hn = Array.from({ length: big.length }, (_, i) => 1 / (i + 1)).reduce((a, b) => a + b);
    ok(steps / 10000 < 12 * Hn, 'mean search path');
    const stack = Array.from({ length: 300 }, (_, i) => [[i, 2 * i], [10000 - i, 2 * i + 1]]);
    const keep = () => 0.999999;                           // j = i at every step: the given order
    const Ms = C.buildMap(stack, keep), Mr = C.buildMap(stack, rnd);
    ok(C.depth(Ms) >= 300 && C.depth(Mr) < 80, 'stack depths ' + C.depth(Ms) + ' and ' + C.depth(Mr));
    return maps + ' random maps with ' + segs + ' segments: 3n + 1 trapezoids each, tiling the box, and ' + queries +
        ' located points have the segments directly above and below; ' + big.length + ' segments give depth ' + C.depth(Mb) + ', ' + C.dagSize(Mb) + ' DAG nodes and a mean search path of ' + (steps / 10000).toFixed(1) +
        ' nodes (longest ' + worst + ', bound 12 H_n = ' + (12 * Hn).toFixed(1) + '); 300 stacked segments give depth ' + C.depth(Ms) + ' in the given order, ' + C.depth(Mr) + ' shuffled';
    {
    // the post's two fences: 7 pieces, and (6, 3) is found with five questions
    const two = C.startMap(0, 0, 14, 10); for (const [a, b] of [[[2, 6], [9, 8]], [[4, 2], [12, 5]]]) C.insert(two, C.seg(a, b));
    const path = [], piece = C.locate(two, [6, 3], path);
    ok(C.trapezoids(two).length === 7 && path.length === 5 && piece.leftp[0] === 4 && piece.rightp[0] === 9, 'two fences');
    }
};
