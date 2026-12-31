'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's numbers: 75 heads three ways and exactly, the page that 60% like, voting, and a thousand coins
    ok(C.markov(50, 75) === 2 / 3 && C.chebyshev(5, 5) === 1 / 25 && Math.round(Math.exp(2 * 100 * 0.25 ** 2) / 1000) === 268 && (1e-6 / C.binomialTail(100, 0.5, 75)).toFixed(1) === '3.5', '75 heads');
    ok([10, 100, 1000].map(n => Math.exp(-2 * n * 0.01).toPrecision(3)).join() === '0.819,0.135,2.06e-9' && Math.round(1e-6 / Math.exp(-20)) === 485, 'the new page');
    ok([1, 11, 51, 101].map(r => Math.round(1 / C.majorityFailure(2 / 3, r))).join() === '3,8,145,3671' && Math.round(1 / C.binomialTail(100, 0.5, 65)) === 569, 'votes and a thousand coins');
    const rnd = Math.random;
    // each bound is above the exact tail of a binomial, and they get tighter in order
    let rows = [];
    for (const [n, p] of [[100, 0.5], [1000, 0.1], [400, 0.3]]) for (const k of [1.2, 1.5, 2]) {
        const mu = n * p, a = k * mu, exact = C.binomialTail(n, p, a), sd = Math.sqrt(n * p * (1 - p));
        const mk = C.markov(mu, a), ch = C.chebyshev(sd, (a - mu) / sd), cf = C.chernoffUpper(mu, k - 1), hf = C.hoeffding(n, (a - mu) / n);
        ok(exact <= mk + 1e-12 && exact <= ch + 1e-12 && exact <= cf + 1e-12 && exact <= hf + 1e-12, 'bounds hold ' + [n, p, k]);
        ok(ch <= mk, 'Chebyshev tighter than Markov'); if (k >= 1.5) ok(cf <= ch, 'Chernoff tighter than Chebyshev far from the mean ' + [n, p, k, ch, cf]);
        rows.push([n, p, k, exact, mk, ch, cf]);
    }
    // exact binomial against simulation
    let hits = 0; for (let t = 0; t < 20000; t++) { let s = 0; for (let i = 0; i < 50; i++) s += rnd() < 0.3 ? 1 : 0; if (s >= 21) hits++; }
    ok(Math.abs(hits / 20000 - C.binomialTail(50, 0.3, 21)) < 0.006, 'binomial tail');
    // one-sided repetition: success 2 / (n (n - 1)) as in Karger, n = 10; ln(1/eps) / p repeats reach eps
    const p = 2 / 90, r = C.repeatsNeeded(p, 1e-3);
    ok(C.repeatFailure(p, r) <= 1e-3 && C.repeatFailure(p, r - 1) > 1e-3 && r <= Math.ceil(Math.log(1000) / p), 'repeats ' + r);
    let fails = 0; for (let t = 0; t < 20000; t++) { let any = false; for (let i = 0; i < 100 && !any; i++) any = rnd() < p; if (!any) fails++; }
    ok(Math.abs(fails / 20000 - C.repeatFailure(p, 100)) < 0.01, 'repeat simulation');
    // majority of 2/3-correct runs: failure falls exponentially and stays below the Hoeffding bound
    let prev = 1;
    for (const k of [1, 11, 31, 61, 101]) {
        const f = C.majorityFailure(2 / 3, k), b = Math.exp(-2 * k * (2 / 3 - 0.5) ** 2);
        ok(f <= b + 1e-12 && f <= prev, 'majority ' + k + ' ' + f + ' ' + b); prev = f;
    }
    // median trick: one noisy estimate is within 0.25 of the mean 1 only part of the time; medians of more are far more often
    const rate = r => { let good = 0; for (let t = 0; t < 4000; t++) if (C.medianTrial(C.noisyMean, r, 1, 0.25, rnd)) good++; return good / 4000; };
    const r1 = rate(1), r9 = rate(9), r31 = rate(31);
    ok(r1 < 0.8 && r9 > r1 + 0.1 && r31 > 0.99, 'median trick ' + r1 + ' ' + r9 + ' ' + r31);
    const fmt = x => x < 1e-3 ? x.toExponential(1) : x.toFixed(3);
    const [n, pp, k, ex, mk, ch, cf] = rows[5];
    return 'for 9 binomial tails every bound held, Chebyshev beat Markov, and Chernoff beat Chebyshev from 1.5 times the mean; at n = 1,000, p = 0.1, twice the mean: exact ' + fmt(ex) + ', Markov ' + fmt(mk) + ', Chebyshev ' + fmt(ch) + ', Chernoff ' + fmt(cf) + '; Karger-style success 2/90 needs ' + r + ' repeats for failure 1e-3; the majority of 101 runs each right 2/3 of the time is wrong with probability ' + fmt(C.majorityFailure(2 / 3, 101)) + '; the median trick lifted a 0.25-accurate estimate from ' + (100 * r1).toFixed(0) + '% to ' + (100 * r9).toFixed(0) + '% with 9 copies and ' + (100 * r31).toFixed(1) + '% with 31';
};
