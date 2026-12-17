// BEGIN core
// The bootstrap (Efron 1979): to see how much a statistic would vary over new samples, draw new samples from the
// one you have, n values with replacement, and recompute the statistic each time. The spread of those values
// stands in for the unknown sampling distribution; its percentiles give a confidence interval for almost any
// statistic, with no formula for its standard error.
function resample(a, random = Math.random) { return Array.from(a, () => a[Math.floor(random() * a.length)]); }
function bootstrap(a, stat, B = 2000, random = Math.random) { return Array.from({ length: B }, () => stat(resample(a, random))); }
function quantile(sorted, p) {                     // linear interpolation between order statistics
    const h = (sorted.length - 1) * p, i = Math.floor(h);
    return i + 1 < sorted.length ? sorted[i] + (h - i) * (sorted[i + 1] - sorted[i]) : sorted[i];
}
function percentileInterval(boot, alpha = 0.05) {  // the middle 1 - alpha of the bootstrap values
    const s = boot.slice().sort((x, y) => x - y);
    return [quantile(s, alpha / 2), quantile(s, 1 - alpha / 2)];
}
function basicInterval(estimate, boot, alpha = 0.05) {   // reflected: estimate minus the bootstrap errors
    const [lo, hi] = percentileInterval(boot, alpha);
    return [2 * estimate - hi, 2 * estimate - lo];
}
const mean = a => a.reduce((s, x) => s + x, 0) / a.length;
function median(a) { const s = a.slice().sort((x, y) => x - y); return quantile(s, 0.5); }
function maximum(a) { return a.reduce((m, x) => (x > m ? x : m), -Infinity); }
function stdev(a) { const m = mean(a); return Math.sqrt(a.reduce((s, x) => s + (x - m) ** 2, 0) / (a.length - 1)); }
function tInterval95(a) {                          // the textbook interval for a mean, for comparison (t quantiles for 95%)
    const T = { 9: 2.262, 19: 2.093, 29: 2.045, 49: 2.010, 99: 1.984 }, t = T[a.length - 1] || 1.96;
    const m = mean(a), h = t * stdev(a) / Math.sqrt(a.length);
    return [m - h, m + h];
}
// END core
