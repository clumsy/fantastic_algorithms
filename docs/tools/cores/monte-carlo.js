// BEGIN core
// Monte Carlo estimation: the mean of n independent samples of f(X) estimates E[f(X)]. The law of large numbers
// says it converges; the central limit theorem says how fast: the error is about sigma / sqrt(n), normally
// distributed, so mean +- 1.96 s / sqrt(n) is a 95% confidence interval, with s the sample standard deviation.
// Running mean and variance by Welford's update, so one pass and no stored samples.
function makeRng(seed) {                         // mulberry32, so runs repeat
    let s = seed >>> 0;
    return () => { s = (s + 0x6d2b79f5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; };
}
function estimate(sample, n, rng, z = 1.959964) {
    let mean = 0, m2 = 0;
    for (let k = 1; k <= n; k++) { const x = sample(rng), d = x - mean; mean += d / k; m2 += d * (x - mean); }
    const sd = n > 1 ? Math.sqrt(m2 / (n - 1)) : 0, se = sd / Math.sqrt(n);
    return { mean, sd, se, lo: mean - z * se, hi: mean + z * se, n };
}
// pi from points in the unit square: P(inside the quarter circle) = pi / 4, so 4 times the indicator
const piSample = rng => { const x = rng(), y = rng(); return x * x + y * y <= 1 ? 4 : 0; };
// an integral over [0, 1] as the mean of f at uniform points
const integralSample = f => rng => f(rng());
// antithetic pairs: average f(u) and f(1 - u); for monotone f the two are negatively correlated
const antitheticSample = f => rng => { const u = rng(); return (f(u) + f(1 - u)) / 2; };
// control variate: subtract c (g(u) - E[g]) for a g with known mean that tracks f; c = cov(f, g) / var(g)
function controlVariate(f, g, gMean, n, rng) {
    const fs = [], gs = [];
    for (let i = 0; i < n; i++) { const u = rng(); fs.push(f(u)); gs.push(g(u)); }
    const mf = fs.reduce((a, b) => a + b, 0) / n, mg = gs.reduce((a, b) => a + b, 0) / n;
    let cov = 0, vg = 0; for (let i = 0; i < n; i++) { cov += (fs[i] - mf) * (gs[i] - mg); vg += (gs[i] - mg) ** 2; }
    const c = vg ? cov / vg : 0, adj = fs.map((v, i) => v - c * (gs[i] - gMean));
    const mean = adj.reduce((a, b) => a + b, 0) / n, sd = Math.sqrt(adj.reduce((a, b) => a + (b - mean) ** 2, 0) / (n - 1));
    return { mean, sd, se: sd / Math.sqrt(n), c };
}
// importance sampling: to estimate a rare probability P(X > t) for X standard normal, sample from a normal
// shifted to t and reweight each sample by the density ratio phi(x) / phi(x - t) = exp(t^2 / 2 - t x)
function normal(rng) { let u = 0; while (u === 0) u = rng(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rng()); }
const tailPlain = t => rng => normal(rng) > t ? 1 : 0;
const tailImportance = t => rng => { const x = normal(rng) + t; return x > t ? Math.exp(t * t / 2 - t * x) : 0; };
function normalTail(t) {                         // P(Z > t) by the complementary error function (Numerical Recipes erfcc)
    const z = t / Math.SQRT2, a = Math.abs(z), k = 1 / (1 + 0.5 * a);
    const r = k * Math.exp(-a * a - 1.26551223 + k * (1.00002368 + k * (0.37409196 + k * (0.09678418 + k * (-0.18628806 + k * (0.27886807 + k * (-1.13520398 + k * (1.48851587 + k * (-0.82215223 + k * 0.17087277)))))))));
    return (z >= 0 ? r : 2 - r) / 2;
}
// heavy tails: the mean of Cauchy samples is itself Cauchy, with the same spread, however many there are
const cauchySample = rng => Math.tan(Math.PI * (rng() - 0.5));
// END core
