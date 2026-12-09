// BEGIN core
// Tail bounds: how unlikely is a random variable to be far from its mean? Markov needs only the mean, Chebyshev the
// variance, Chernoff-Hoeffding independence, and each step buys an exponentially better bound. Amplification uses
// them: repeat a randomised algorithm and take the best, the majority or the median, and failure shrinks
// geometrically with the repetitions.
const markov = (mean, a) => Math.min(1, mean / a);                 // P(X >= a) for X >= 0
const chebyshev = (sd, k) => Math.min(1, 1 / (k * k));             // P(|X - mean| >= k sd)
const hoeffding = (n, t) => Math.min(1, 2 * Math.exp(-2 * n * t * t));   // P(|mean of n in [0,1] - mu| >= t)
const chernoffUpper = (mu, delta) => Math.exp(-mu * delta * delta / (2 + delta));   // P(X >= (1 + delta) mu), X a sum of independent bits
function binomialTail(n, p, k) {                 // exact P(Bin(n, p) >= k), summing log-space terms
    let s = 0;
    const lf = [0]; for (let i = 1; i <= n; i++) lf.push(lf[i - 1] + Math.log(i));
    for (let j = Math.max(0, Math.ceil(k)); j <= n; j++) s += Math.exp(lf[n] - lf[j] - lf[n - j] + j * Math.log(p) + (n - j) * Math.log1p(-p));
    return Math.min(1, s);
}
// amplification of one-sided error: an algorithm that succeeds with probability p, repeated r times
const repeatFailure = (p, r) => Math.pow(1 - p, r);
const repeatsNeeded = (p, eps) => Math.ceil(Math.log(eps) / Math.log(1 - p));
// two-sided error: each run is right with probability p > 1/2; the majority of r runs is wrong only if at least
// half are wrong, a binomial tail that Chernoff bounds by exp(-2 r (p - 1/2)^2)
const majorityFailure = (p, r) => binomialTail(r, 1 - p, Math.ceil(r / 2));
// the median trick: an estimator within the target with probability 3/4 (from Chebyshev); the median of r copies
// is outside only if half the copies are, so again exponentially unlikely
function medianOf(xs) { const s = xs.slice().sort((a, b) => a - b), m = s.length >> 1; return s.length % 2 ? s[m] : (s[m - 1] + s[m]) / 2; }
function medianTrial(estimator, r, truth, tol, rng) {
    const xs = []; for (let i = 0; i < r; i++) xs.push(estimator(rng));
    return Math.abs(medianOf(xs) - truth) <= tol;
}
// a noisy estimator for the median trick: the mean of 10 exponentials (heavy enough that a single copy often misses)
function noisyMean(rng) { let s = 0; for (let i = 0; i < 10; i++) s += -Math.log(1 - rng()); return s / 10; }
// END core
