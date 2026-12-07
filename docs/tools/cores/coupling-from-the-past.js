// BEGIN core
// Coupling from the past (Propp and Wilson, 1996): an exact sample from a Markov chain's stationary
// distribution, with no burn-in to guess. Write the chain as x <- f(x, u) with random numbers u_t for every
// time t <= -1. Run every possible starting state from time -T to 0 with the same u's; if they have all met by
// time 0, that common state is an exact sample. If not, double T and retry, reusing the same u_t for the times
// already drawn. For a monotone chain it is enough to run the top and bottom states.
// Counter-based random numbers, so u_t is a function of (seed, t) and never stored: splitmix32 of the index.
function uniformAt(seed, t, k = 0) {
    let z = (Math.imul(seed, 0x9E3779B9) ^ Math.imul(t, 0x85EBCA6B) ^ Math.imul(k + 1, 0xC2B2AE35)) >>> 0;
    z = Math.imul(z ^ (z >>> 16), 0x85EBCA6B) >>> 0; z = Math.imul(z ^ (z >>> 13), 0xC2B2AE35) >>> 0; z = (z ^ (z >>> 16)) >>> 0;
    return (z + 0.5) / 4294967296;
}
// CFTP over all states of a small chain: f(state, u) -> state, states 0..n-1
function cftpAll(n, f, seed) {
    for (let T = 1; ; T *= 2) {
        let xs = [...Array(n).keys()];
        for (let t = -T; t < 0; t++) { const u = uniformAt(seed, -t); xs = xs.map(x => f(x, u)); }
        if (xs.every(x => x === xs[0])) return { state: xs[0], T };
    }
}
// the tempting shortcut, coupling into the future: run forward from all states until they meet, output that.
// It is biased (for the chain below it always outputs the same state).
function forwardCoupling(n, f, seed) {
    let xs = [...Array(n).keys()];
    for (let t = 1; ; t++) { const u = uniformAt(seed, t); xs = xs.map(x => f(x, u)); if (xs.every(x => x === xs[0])) return xs[0]; }
}
// the Ising model on an L x L torus: spins +-1, P(s) proportional to exp(beta * sum over neighbours s_i s_j).
// Heat-bath update of a random site is monotone (more + neighbours never makes + less likely), so the chains
// from all + and all - sandwich every other one; when they meet, everything has met.
function isingCFTP(L, beta, seed, maxSweeps = 1 << 14) {
    const n = L * L, up = new Int8Array(n), dn = new Int8Array(n);
    const pPlus = [-4, -2, 0, 2, 4].map(s => 1 / (1 + Math.exp(-2 * beta * s)));   // by neighbour sum
    const step = (s, i, u) => {
        const x = i % L, y = (i - x) / L;
        const sum = s[y * L + (x + 1) % L] + s[y * L + (x + L - 1) % L] + s[((y + 1) % L) * L + x] + s[((y + L - 1) % L) * L + x];
        s[i] = u < pPlus[(sum + 4) / 2] ? 1 : -1;
    };
    for (let T = 1; T <= maxSweeps; T *= 2) {
        up.fill(1); dn.fill(-1);
        for (let t = -T * n; t < 0; t++) {
            const i = Math.floor(uniformAt(seed, -t, 0) * n), u = uniformAt(seed, -t, 1);
            step(up, i, u); step(dn, i, u);
        }
        let same = true;
        for (let i = 0; i < n; i++) if (up[i] !== dn[i]) { same = false; break; }
        if (same) return { spins: up, sweeps: T };
    }
    return null;                               // did not coalesce within maxSweeps
}
// END core
