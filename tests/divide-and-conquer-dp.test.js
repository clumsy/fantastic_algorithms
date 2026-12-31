'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const close = (a, b) => Math.abs(a - b) <= 1e-7 * Math.max(1, Math.abs(b));
    // brute force over every way to cut n sorted points into at most k groups
    function brute(x, k) {
        const n = x.length, cost = C.clusterCost(x);
        let best = Infinity;
        const go = (start, left, acc) => {
            if (start === n) { best = Math.min(best, acc); return; }
            if (!left) return;
            for (let e = start + 1; e <= n; e++) go(e, left - 1, acc + cost(start, e));
        };
        go(0, k, 0);
        return n ? best : 0;
    }
    for (let t = 0; t < 1500; t++) {
        const n = R(11), k = 1 + R(5);
        const x = Array.from({ length: n }, () => R(3) ? R(100) : R(5)).sort((a, b) => a - b);
        const want = brute(x, k), q = C.kmeansQuadratic(x, k), d = C.kmeansDC(x, k);
        ok(close(q.cost, want) && close(d.cost, want), 'k-means ' + JSON.stringify([x, k]) + ': ' + q.cost + ' ' + d.cost + ' vs ' + want);
        // the groups really cost that much
        const cost = C.clusterCost(x), g = d.groups, total = g.reduce((s, st, i) => s + cost(st, i + 1 < g.length ? g[i + 1] : n), 0);
        ok(g.length === k && g[0] === 0 && g.every((v, i) => !i || v >= g[i - 1]) && close(total, want), 'groups ' + JSON.stringify([x, k, g]));
    }
    // larger inputs: the two DPs agree, and the work is n log n per layer, not n^2
    let ratio = 0;
    for (const n of [200, 1000, 3000]) {
        const x = Array.from({ length: n }, () => Math.random() * 1000).sort((a, b) => a - b), k = 8;
        const q = C.kmeansQuadratic(x, k), d = C.kmeansDC(x, k);
        ok(close(q.cost, d.cost), 'large ' + n);
        ok(d.work <= (k - 1) * (n + 1) * (Math.log2(n + 1) + 2), 'work ' + d.work + ' at n = ' + n);
        ratio = ((k - 1) * (n + 1) * (n + 2) / 2) / d.work;
    }
    {
    // the post's eight houses: the second box takes over at 2 2 4 4 4 4 6, and the table for five houses
    const road = [1, 2, 3, 7, 8, 13, 14, 15], c1 = C.clusterCost(road), over = [];
    for (let i = 2; i <= 8; i++) { let b = Infinity, at = 0; for (let j = 1; j < i; j++) { const v = c1(0, j) + c1(j, i); if (v < b - 1e-12) { b = v; at = j + 1; } } over.push(at); }
    ok(over.join() === '2,2,4,4,4,4,6' && [1, 2, 3, 4].map(j => (c1(0, j) + c1(j, 5)).toFixed(1)).join() === '26.0,14.5,2.5,20.8' && C.kmeansDC(road, 3).groups.join() === '0,3,5', 'eight houses ' + over);
    }
    return 'cuts into k groups match brute force; at n = 3000, k = 8 the quadratic DP evaluates ' + ratio.toFixed(0) + ' times as many candidates';
};
