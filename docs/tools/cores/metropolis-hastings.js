// BEGIN core
// Metropolis-Hastings: samples from a density p known only up to a constant. From x,
// propose y ~ q(y | x) and move there with probability min(1, p(y) q(x | y) / (p(x) q(y | x)));
// otherwise stay at x. The chain's stationary distribution is p, because the acceptance
// rule makes the flow from x to y equal to the flow back (detailed balance).
function gaussian(rand = Math.random) {           // Box-Muller
    let u = 0; while (u === 0) u = rand();
    return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rand());
}

// random-walk Metropolis on the real line: q symmetric, so the q terms cancel
function metropolis(logp, x0, steps, step, rand = Math.random) {
    const chain = new Float64Array(steps);
    let x = x0, lx = logp(x), accepted = 0;
    for (let t = 0; t < steps; t++) {
        const y = x + step * gaussian(rand), ly = logp(y);
        if (Math.log(rand()) < ly - lx) { x = y; lx = ly; accepted++; }
        chain[t] = x;
    }
    return { chain, acceptance: accepted / steps };
}

// the general rule on a finite state space, as a transition matrix: P[x][y] for a proposal
// matrix Q and unnormalised weights w; used to check that w is stationary
function mhMatrix(w, Q) {
    const n = w.length, P = Array.from({ length: n }, () => new Array(n).fill(0));
    for (let x = 0; x < n; x++) {
        let stay = 1;
        for (let y = 0; y < n; y++) if (y !== x && Q[x][y] > 0) {
            const a = Math.min(1, (w[y] * Q[y][x]) / (w[x] * Q[x][y]));
            P[x][y] = Q[x][y] * a; stay -= P[x][y];
        }
        P[x][x] = stay;
    }
    return P;
}

// effective sample size from the autocorrelations, summed until they first turn negative
function effectiveSize(chain) {
    const n = chain.length; let mean = 0; for (const v of chain) mean += v; mean /= n;
    let v0 = 0; for (const v of chain) v0 += (v - mean) ** 2; v0 /= n;
    if (!v0) return 1;
    let tau = 1;
    for (let lag = 1; lag < n / 2; lag++) {
        let c = 0; for (let t = 0; t + lag < n; t++) c += (chain[t] - mean) * (chain[t + lag] - mean);
        const rho = c / ((n - lag) * v0);
        if (rho < 0) break;
        tau += 2 * rho;
    }
    return n / tau;
}
// END core
