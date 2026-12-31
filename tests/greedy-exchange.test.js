'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's three machines in all orders, the deadlines of the demo, the two repairs, and the coins
    const shop = [{ p: 1, w: 1, d: 6 }, { p: 2, w: 3, d: 4 }, { p: 3, w: 4, d: 3 }];
    ok([[0, 1, 2], [2, 1, 0], [1, 2, 0]].map(o => C.weightedCompletion(o, shop)).join() === '34,33,32' && C.smithOrder(shop).join('') === '120' && C.bestOrder(shop, C.weightedCompletion).cost === 32, 'the workshop');
    ok(C.eddOrder(shop).join('') === '210' && C.maxLateness([2, 1, 0], shop) === 1 && C.smithOrder([{ p: 4, w: 6 }, { p: 1, w: 1 }]).join('') === '01', 'deadlines');
    let trials = 0, sptWorse = 0, heavyWorse = 0;
    for (let t = 0; t < 2000; t++) {
        const n = 1 + R(7), jobs = Array.from({ length: n }, () => ({ p: 1 + R(10), w: 1 + R(10), d: R(40) }));
        const best = C.bestOrder(jobs, C.weightedCompletion), lmax = C.bestOrder(jobs, C.maxLateness);
        ok(C.weightedCompletion(C.smithOrder(jobs), jobs) === best.cost, "Smith's rule is optimal");
        ok(C.maxLateness(C.eddOrder(jobs), jobs) === lmax.cost, "Jackson's rule is optimal");
        if (C.weightedCompletion(C.sptOrder(jobs), jobs) > best.cost) sptWorse++;
        if (C.weightedCompletion(C.heaviestOrder(jobs), jobs) > best.cost) heavyWorse++;
        // exchange steps from a random order never increase the cost and end at the optimum
        const start = jobs.map((_, i) => i).sort(() => Math.random() - 0.5), steps = C.exchangeSteps(start, jobs);
        for (let k = 1; k < steps.length; k++) ok(steps[k].cost <= steps[k - 1].cost, 'a swap never hurts');
        ok(steps[steps.length - 1].cost === best.cost, 'ends optimal');
        trials++;
    }
    ok(sptWorse > 100 && heavyWorse > 100, 'the wrong rules are often wrong ' + sptWorse + ' ' + heavyWorse);
    // coins: largest first is optimal for canonical systems, not for 1, 3, 4
    for (const coins of [[1, 2, 5, 10, 20, 50, 100, 200], [1, 5, 10, 25]]) ok(C.firstGreedyFailure(coins, 1000) === 0, 'canonical ' + coins);
    ok(C.firstGreedyFailure([1, 3, 4], 100) === 6 && C.greedyChange([1, 3, 4], 6).length === 3 && C.fewestCoins([1, 3, 4], 6).length === 2, '6 = 4 + 1 + 1 = 3 + 3');
    ok(C.firstGreedyFailure([1, 10, 25], 100) === 30, '30 = 25 + 5 ones = 3 tens');
    for (let t = 0; t < 200; t++) {
        const coins = [1, ...Array.from({ length: 1 + R(4) }, () => 2 + R(30))], v = R(200), d = C.fewestCoins(coins, v), g = C.greedyChange(coins, v);
        ok(d.reduce((a, b) => a + b, 0) === v && g.reduce((a, b) => a + b, 0) === v && d.length <= g.length, 'change sums');
    }
    return "Smith's rule (weighted completion time) and Jackson's rule (maximum lateness) equal the best of all orders on " + trials + ' random instances of up to 7 jobs; shortest-first was worse on ' + sptWorse + ' and heaviest-first on ' + heavyWorse + '; adjacent exchanges never raised the cost; largest-coin-first is optimal up to 1,000 for euro and US coins and first fails at 6 for 1, 3, 4 and at 30 for 1, 10, 25';
};
