'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(31), gauss = () => { let u = 0; while (u === 0) u = r(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * r()); };
    const blobs = (k, per, spread, dim = 2) => { const out = []; for (let c = 0; c < k; c++) { const m = Array.from({ length: dim }, () => r() * 100); for (let i = 0; i < per; i++) out.push(m.map(v => v + spread * gauss())); } return out; };
    // Lloyd never increases the cost
    for (let t = 0; t < 50; t++) { const P = blobs(5, 40, 4), res = C.kmeans(P, 5, t % 2 ? 'random' : 'plusplus', r); ok(res.history.every((c, i) => i === 0 || c <= res.history[i - 1] + 1e-9), 'monotone'); }
    // on a line, Lloyd ends at or above the exact optimum, and k-means++ from several starts usually finds it
    let hit = 0;
    for (let t = 0; t < 100; t++) {
        const xs = blobs(4, 15, 3, 1).map(p => p[0]), opt = C.kmeans1DOptimal(xs, 4), P = xs.map(x => [x]);
        let best = Infinity; for (let s = 0; s < 5; s++) best = Math.min(best, C.kmeans(P, 4, 'plusplus', r).cost);
        ok(best >= opt - 1e-6, 'not below the optimum');
        if (best < opt * (1 + 1e-9) + 1e-9) hit++;
    }
    // seeding alone: on 25 random blobs, k-means++ starts far closer to the optimum than random picks, and
    // after Lloyd's algorithm the gap remains: random starts get stuck with two centres in one blob
    let seedPP = 0, seedR = 0, endPP = 0, endR = 0;
    const trials = 40;
    for (let t = 0; t < trials; t++) {
        const P = blobs(25, 20, 1.5), ref = C.cost(P, Array.from({ length: 25 }, (_, c) => { const pts = P.slice(c * 20, c * 20 + 20); return pts[0].map((_, d) => pts.reduce((s, p) => s + p[d], 0) / 20); }));
        seedPP += C.cost(P, C.seedPlusPlus(P, 25, r)) / ref / trials; seedR += C.cost(P, C.seedRandom(P, 25, r)) / ref / trials;
        endPP += C.kmeans(P, 25, 'plusplus', r).cost / ref / trials; endR += C.kmeans(P, 25, 'random', r).cost / ref / trials;
    }
    ok(seedPP < seedR / 3 && endPP < endR, 'k-means++ ' + [seedPP, seedR, endPP, endR]);
    // fewer distinct points than k
    ok(C.seedPlusPlus([[1, 1], [1, 1], [2, 2]], 3, r).length === 2, 'duplicates');
    {
    // the post's four houses: the stations and the cost in three rounds, and the lots for the second station
    const road = [[1], [2], [9], [10]]; let at = [[1], [2]]; const log = []; for (let i = 0; i < 4; i++) { log.push(at.join(' ') + ' ' + C.cost(road, at)); at = C.lloydStep(road, at).centres; }
    ok(log.join() === '1 2 113,1 7 14,1.5 9.5 1,1.5 9.5 1' && road.map(h => C.d2(h, [1])).join() === '0,1,64,81', 'four houses ' + log);
    }
    return 'Lloyd\'s algorithm never raised the cost; on points on a line it never went below the exact optimum from dynamic programming, and the best of 5 k-means++ runs reached it in ' + hit + ' of 100 cases; on 25 random blobs the seeding alone cost ' + seedPP.toFixed(1) + ' times the true clustering with k-means++ against ' + seedR.toFixed(1) + ' times with random starts, and after Lloyd ' + endPP.toFixed(2) + ' against ' + endR.toFixed(2);
};
