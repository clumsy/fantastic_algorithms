// BEGIN core
// Simulated annealing: a random local search that sometimes accepts a worse move. A move that changes the cost
// by delta is accepted with probability min(1, exp(-delta / T)). At a fixed temperature T this is the
// Metropolis chain, whose long-run distribution is proportional to exp(-cost / T); lowering T slowly
// concentrates it on the cheapest states, while early high temperatures let it climb out of local minima.
function mulberry(seed) { return () => { seed |= 0; seed = seed + 0x6D2B79F5 | 0; let t = Math.imul(seed ^ seed >>> 15, 1 | seed); t = t + Math.imul(t ^ t >>> 7, 61 | t) ^ t; return ((t ^ t >>> 14) >>> 0) / 4294967296; }; }
function tourLength(P, tour) { let s = 0; for (let i = 0; i < tour.length; i++) { const a = P[tour[i]], b = P[tour[(i + 1) % tour.length]]; s += Math.hypot(a[0] - b[0], a[1] - b[1]); } return s; }
// annealing a travelling salesman tour with 2-opt moves: reverse the stretch tour[i+1..j], which swaps edges
// (a, b), (c, d) for (a, c), (b, d). Geometric cooling from T0 to T1 over the given number of moves. The annealer
// runs in chunks, run(k), so a demo can draw it as it cools.
function makeAnnealer(P, { moves = 2000000, T0 = null, T1 = null, seed = 1 } = {}) {
    const n = P.length, rnd = mulberry(seed), tour = Array.from({ length: n }, (_, i) => i);
    for (let i = n - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [tour[i], tour[j]] = [tour[j], tour[i]]; }
    const d = (u, v) => Math.hypot(P[u][0] - P[v][0], P[u][1] - P[v][1]);
    const st = { tour, len: tourLength(P, tour), best: 0, bestTour: tour.slice(), accepted: 0, uphill: 0, done: 0, moves, T: 0 };
    st.best = st.len;
    const mean = st.len / Math.max(1, n); T0 = T0 ?? 0.3 * mean; T1 = T1 ?? mean / 1000;
    const alpha = Math.pow(T1 / T0, 1 / moves); st.T = T0;
    st.run = k => {
        const end = Math.min(moves, st.done + k);
        if (n < 4) { st.done = moves; return st; }
        for (; st.done < end; st.done++, st.T *= alpha) {
            let i = Math.floor(rnd() * n), j = Math.floor(rnd() * n); if (i > j) [i, j] = [j, i];
            if (j - i < 1 || (i === 0 && j === n - 1)) continue;
            const a = tour[i], b = tour[i + 1], c = tour[j], e = tour[(j + 1) % n];
            const delta = d(a, c) + d(b, e) - d(a, b) - d(c, e);
            if (delta <= 0 || rnd() < Math.exp(-delta / st.T)) {
                for (let x = i + 1, y = j; x < y; x++, y--) [tour[x], tour[y]] = [tour[y], tour[x]];
                st.len += delta; st.accepted++; if (delta > 0) st.uphill++;
                if (st.len < st.best - 1e-12) { st.best = st.len; st.bestTour = tour.slice(); }
            }
        }
        return st;
    };
    return st;
}
function annealTour(P, opts = {}) {
    const st = makeAnnealer(P, opts).run(Infinity);
    return { tour: st.bestTour, length: tourLength(P, st.bestTour), accepted: st.accepted, uphill: st.uphill };
}
// for comparison: plain 2-opt descent, the T = 0 limit, from the same random start; stops at a local minimum
function twoOptDescent(P, seed = 1) {
    const n = P.length, rnd = mulberry(seed), tour = Array.from({ length: n }, (_, i) => i);
    for (let i = n - 1; i > 0; i--) { const j = Math.floor(rnd() * (i + 1)); [tour[i], tour[j]] = [tour[j], tour[i]]; }
    const d = (u, v) => Math.hypot(P[u][0] - P[v][0], P[u][1] - P[v][1]);
    for (let improved = true; improved;) {
        improved = false;
        for (let i = 0; i < n - 1; i++) for (let j = i + 2; j < n; j++) {
            if (i === 0 && j === n - 1) continue;
            const a = tour[i], b = tour[i + 1], c = tour[j], e = tour[(j + 1) % n];
            if (d(a, c) + d(b, e) < d(a, b) + d(c, e) - 1e-12) { for (let x = i + 1, y = j; x < y; x++, y--) [tour[x], tour[y]] = [tour[y], tour[x]]; improved = true; }
        }
    }
    return { tour, length: tourLength(P, tour) };
}
// the Metropolis chain at a fixed temperature on states 0..k-1 with energies E, proposing a uniform other state:
// returns how often each state was visited, which tends to exp(-E/T) normalised
function metropolisVisits(E, T, steps, seed = 1) {
    const rnd = mulberry(seed), k = E.length, visits = new Array(k).fill(0); let s = 0;
    for (let t = 0; t < steps; t++) {
        let x = Math.floor(rnd() * (k - 1)); if (x >= s) x++;
        if (rnd() < Math.exp(-(E[x] - E[s]) / T)) s = x;
        visits[s]++;
    }
    return visits.map(v => v / steps);
}
// END core
