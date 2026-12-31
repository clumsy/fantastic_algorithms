'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's five incomes: all 3,125 possible rounds, and how often each one is in the middle
    const pay = [1800, 2200, 2500, 3100, 7000], often = {};
    for (let k = 0; k < 3125; k++) { const d = []; for (let i = 0, t = k; i < 5; i++, t = Math.floor(t / 5)) d.push(pay[t % 5]); const m = C.median(d); often[m] = (often[m] || 0) + 1; }
    ok(pay.map(p => Math.round(often[p] / 3.125)).join() === '58,260,365,260,58', 'five incomes ' + JSON.stringify(often));
    const rnd = () => (R(1 << 30) + 0.5) / (1 << 30);
    const expo = n => Array.from({ length: n }, () => -Math.log(rnd()));          // mean 1, median ln 2
    const unif = n => Array.from({ length: n }, rnd);                             // maximum 1
    ok(C.quantile([1, 2, 3, 4], 0.5) === 2.5 && C.median([3, 1, 2]) === 2, 'quantiles');
    const cover = (gen, stat, truth, interval, T = 400, B = 600) => {
        let hit = 0;
        for (let t = 0; t < T; t++) { const a = gen(), [lo, hi] = interval(a, C.bootstrap(a, stat, B, rnd)); if (lo <= truth && truth <= hi) hit++; }
        return hit / T;
    };
    const pct = (a, b) => C.percentileInterval(b), basic = (a, b, s) => C.basicInterval(s(a), b);
    const res = {
        meanPct: cover(() => expo(30), C.mean, 1, pct),
        meanT: cover(() => expo(30), C.mean, 1, a => C.tInterval95(a), 400, 1),
        medPct: cover(() => expo(30), C.median, Math.LN2, pct),
        maxPct: cover(() => unif(30), C.maximum, 1, pct, 300, 500),
        maxBasic: cover(() => unif(30), C.maximum, 1, (a, b) => C.basicInterval(C.maximum(a), b), 300, 500),
    };
    ok(res.meanPct > 0.88 && res.meanPct < 0.97 && res.medPct > 0.88 && res.medPct < 0.99, 'reasonable coverage ' + JSON.stringify(res));
    ok(res.maxPct === 0, 'the percentile interval for the maximum never reaches 1');
    // the bootstrap standard error of the mean is close to s / sqrt(n)
    const a = expo(100), se = C.stdev(C.bootstrap(a, C.mean, 4000, rnd)), want = C.stdev(a) / 10;
    ok(Math.abs(se / want - 1) < 0.08, 'standard error ' + se + ' vs ' + want);
    const f = x => (100 * x).toFixed(1) + '%';
    return '95% intervals, 400 samples of 30 exponential values each: percentile bootstrap for the mean covers ' + f(res.meanPct) + ', the t interval ' + f(res.meanT) +
        ', bootstrap for the median ' + f(res.medPct) + '; for the maximum of 30 uniform values, the percentile interval covers ' + f(res.maxPct) + ' and the basic one ' + f(res.maxBasic) +
        '; bootstrap standard error of a mean ' + se.toFixed(4) + ' against s/sqrt(n) = ' + want.toFixed(4);
};
