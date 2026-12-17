// BEGIN core
// Confidence intervals from counting alone. A sample's quantiles: the number of values below the true median is
// binomial(n, 1/2) whatever the distribution, so two order statistics bracket it with a known probability. A rate
// from successes in trials: Wilson's interval inverts the normal test instead of plugging in the estimate, and
// Clopper-Pearson inverts the exact binomial test. Zero successes in n trials: the rule of three, about 3/n.
function binomPmf(n, p) {                          // [P(X = 0), ..., P(X = n)] for X ~ binomial(n, p)
    const out = new Array(n + 1).fill(0);
    if (p <= 0 || p >= 1) { out[p <= 0 ? 0 : n] = 1; return out; }
    let lg = n * Math.log(1 - p); out[0] = Math.exp(lg);
    for (let k = 1; k <= n; k++) { lg += Math.log((n - k + 1) / k) + Math.log(p / (1 - p)); out[k] = Math.exp(lg); }
    return out;
}
function binomCdf(k, n, p) { const f = binomPmf(n, p); let s = 0; for (let i = 0; i <= Math.min(k, n); i++) s += f[i]; return s; }
function quantileInterval(n, q = 0.5, alpha = 0.05) {   // ranks [i, j] (1-based) with P(x_(i) <= true q-quantile <= x_(j)) >= 1 - alpha
    const f = binomPmf(n, q), cdf = []; let s = 0; for (let k = 0; k <= n; k++) { s += f[k]; cdf.push(s); }
    let i = 0; while (i < n && cdf[i] <= alpha / 2) i++;                    // values below the quantile: fewer than i with prob <= alpha/2
    let j = n; while (j > 1 && 1 - cdf[j - 2] <= alpha / 2) j--;            // values below it: at least j with prob <= alpha/2
    const cover = (j >= 1 ? cdf[j - 1] : 0) - (i >= 1 ? cdf[i - 1] : 0);
    return { lo: i, hi: j, cover };                                         // lo = 0 or hi = n + 1 would mean unbounded
}
function wald(x, n, z = 1.96) { const p = x / n, h = z * Math.sqrt(p * (1 - p) / n); return [p - h, p + h]; }
function wilson(x, n, z = 1.96) {
    const p = x / n, d = 1 + z * z / n, c = (p + z * z / (2 * n)) / d, h = z * Math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d;
    return [c - h, c + h];
}
function clopperPearson(x, n, alpha = 0.05) {      // exact: the p at which each one-sided binomial test just rejects
    const solve = (f, target) => { let lo = 0, hi = 1; for (let it = 0; it < 60; it++) { const m = (lo + hi) / 2; if (f(m) > target) lo = m; else hi = m; } return (lo + hi) / 2; };
    const lo = x === 0 ? 0 : solve(p => 1 - (1 - binomCdf(x - 1, n, p)), 1 - alpha / 2);
    const hi = x === n ? 1 : solve(p => binomCdf(x, n, p), alpha / 2);
    return [lo, hi];
}
function zeroEventUpper(n, alpha = 0.05) { return 1 - Math.pow(alpha, 1 / n); }   // no events in n trials; about 3/n for 95%
function exactCoverage(interval, n, p) {           // P(the interval from X ~ binomial(n, p) contains p)
    const f = binomPmf(n, p); let s = 0;
    for (let x = 0; x <= n; x++) { const [a, b] = interval(x, n); if (a <= p && p <= b) s += f[x]; }
    return s;
}
// END core
