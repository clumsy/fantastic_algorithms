'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // greedy is maximal, so at least half the maximum; Ranking too, and always a valid matching
    for (let t = 0; t < 1500; t++) {
        const nR = 1 + R(12), nL = 1 + R(12), arr = Array.from({ length: nL }, () => [...Array(nR).keys()].filter(() => Math.random() < 0.3));
        const M = C.maxBipartite(nR, arr), g = C.greedyOnline(nR, arr), r = C.ranking(nR, arr);
        ok(2 * g >= M && 2 * r.size >= M && r.size <= M, 'at least half the maximum');
        const matched = r.mate.filter(u => u >= 0); ok(new Set(matched).size === matched.length && r.mate.every((u, v) => u < 0 || arr[u].includes(v)), 'a valid matching');
    }
    // the triangle: greedy that takes the last free slot matches about n/2; Ranking averages about (1 - 1/e) n
    const n = 400, T = C.triangleInstance(n);
    ok(C.maxBipartite(n, T) === n, 'perfect matching exists');
    const bad = C.greedyOnline(n, T, free => free[free.length - 1]);
    let sum = 0; const trials = 200; for (let k = 0; k < trials; k++) sum += C.ranking(n, T).size;
    const avg = sum / trials / n;
    ok(Math.abs(bad / n - 0.5) < 0.01, 'bad greedy ' + bad / n);
    ok(avg > 1 - 1 / Math.E - 0.01 && avg < 0.7, 'Ranking ratio ' + avg);
    {
    // the post's four guests: 2 with the last free room, and 2.79 on average over all 24 orders
    const four = C.triangleInstance(4), orders = []; (function go(left, acc) { if (!left.length) orders.push(acc); left.forEach((x, i) => go([...left.slice(0, i), ...left.slice(i + 1)], [...acc, x])); })([0, 1, 2, 3], []);
    const got = o => C.greedyOnline(4, four, f => o.find(r => f.includes(r))), num = r => typeof r === 'number' ? r : r.size;
    ok(num(C.greedyOnline(4, four, f => f[f.length - 1])) === 2 && num(got([1, 3, 0, 2])) === 3 && (orders.reduce((s, o) => s + num(got(o)), 0) / 24).toFixed(2) === '2.79', 'four guests');
    }
    return 'greedy and Ranking always get at least half the maximum on 1500 random graphs; on the 400 x 400 upper triangle, adversarial greedy gets ' + (bad / n).toFixed(3) + ' of the maximum, Ranking averages ' + avg.toFixed(3) + ' over 200 random orders (1 - 1/e = ' + (1 - 1 / Math.E).toFixed(3) + ')';
};
