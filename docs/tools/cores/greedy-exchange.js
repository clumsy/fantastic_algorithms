// BEGIN core
// Greedy algorithms and the exchange argument, on single-machine scheduling. A greedy rule commits to one choice
// at a time and never revisits it. It is right when any optimal solution can be changed, one swap at a time, into
// the greedy one without getting worse. Jobs are { p: processing time, w: weight, d: due date }.
function completionTimes(order, jobs) { let t = 0; return order.map(i => (t += jobs[i].p)); }
function weightedCompletion(order, jobs) { const C = completionTimes(order, jobs); return order.reduce((s, i, k) => s + jobs[i].w * C[k], 0); }
function maxLateness(order, jobs) { const C = completionTimes(order, jobs); return order.reduce((m, i, k) => Math.max(m, C[k] - jobs[i].d), -Infinity); }
// Smith's rule (1956): order by p / w ascending, i.e. compare p_i w_j < p_j w_i to avoid dividing. Swapping two
// adjacent jobs i, j changes the total by p_j w_i - p_i w_j, so any order with an adjacent pair out of ratio order
// can be improved, or at least not worsened, by swapping it.
function smithOrder(jobs) { return jobs.map((_, i) => i).sort((i, j) => jobs[i].p * jobs[j].w - jobs[j].p * jobs[i].w || i - j); }
// Jackson's rule (1955): earliest due date first minimises the maximum lateness
function eddOrder(jobs) { return jobs.map((_, i) => i).sort((i, j) => jobs[i].d - jobs[j].d || i - j); }
// the exchange argument made visible: start from any order and bubble adjacent pairs into Smith order, recording
// the objective after each swap; it never increases
function exchangeSteps(order, jobs) {
    const o = order.slice(), steps = [{ order: o.slice(), cost: weightedCompletion(o, jobs) }];
    for (let pass = 0; pass < o.length; pass++) for (let k = 0; k + 1 < o.length; k++) {
        const i = o[k], j = o[k + 1];
        if (jobs[j].p * jobs[i].w < jobs[i].p * jobs[j].w) { o[k] = j; o[k + 1] = i; steps.push({ order: o.slice(), cost: weightedCompletion(o, jobs), swapped: k }); }
    }
    return steps;
}
// two greedy rules that look as reasonable and are wrong for the weighted sum: shortest first and heaviest first
function sptOrder(jobs) { return jobs.map((_, i) => i).sort((i, j) => jobs[i].p - jobs[j].p || i - j); }
function heaviestOrder(jobs) { return jobs.map((_, i) => i).sort((i, j) => jobs[j].w - jobs[i].w || i - j); }
// brute force over all orders, for checking
function bestOrder(jobs, f) {
    const n = jobs.length, idx = jobs.map((_, i) => i);
    let best = Infinity, arg = null;
    const perm = (k) => {
        if (k === n) { const c = f(idx, jobs); if (c < best) { best = c; arg = idx.slice(); } return; }
        for (let i = k; i < n; i++) { [idx[k], idx[i]] = [idx[i], idx[k]]; perm(k + 1); [idx[k], idx[i]] = [idx[i], idx[k]]; }
    };
    perm(0);
    return { cost: best, order: arg };
}
// where greedy fails: making change with the largest coin first is optimal for 1, 2, 5, 10, ... but not for 1, 3, 4
function greedyChange(coins, amount) {
    const cs = coins.slice().sort((a, b) => b - a), used = [];
    for (const c of cs) while (amount >= c) { amount -= c; used.push(c); }
    return amount === 0 ? used : null;
}
function fewestCoins(coins, amount) {                // dynamic programming, for comparison
    const best = new Array(amount + 1).fill(Infinity), last = new Array(amount + 1).fill(-1); best[0] = 0;
    for (let v = 1; v <= amount; v++) for (const c of coins) if (c <= v && best[v - c] + 1 < best[v]) { best[v] = best[v - c] + 1; last[v] = c; }
    if (best[amount] === Infinity) return null;
    const used = []; for (let v = amount; v > 0; v -= last[v]) used.push(last[v]);
    return used;
}
// the smallest amount where largest-first is not optimal, or 0 if none below the bound
function firstGreedyFailure(coins, upTo) {
    for (let v = 1; v <= upTo; v++) { const g = greedyChange(coins, v), d = fewestCoins(coins, v); if (d && (!g || g.length > d.length)) return v; }
    return 0;
}
// END core
