// BEGIN core
// Multiplicative weights (Hedge; Littlestone and Warmuth 1994, Freund and Schapire 1997): keep a weight for each
// of n options ("experts"); play option i with probability w_i / sum w; after seeing every option's loss in
// [0, 1], multiply w_i by exp(-eta loss_i). Against any sequence of losses, chosen even by an adversary who
// sees the weights, the expected total loss exceeds the best single option's by at most ln(n)/eta + eta T / 8,
// which is sqrt(T ln(n) / 2) for eta = sqrt(8 ln(n) / T).
function hedge(lossRounds, eta) {             // lossRounds: arrays of n losses in [0, 1]; returns the expected losses
    const n = lossRounds[0].length;
    let logw = new Array(n).fill(0);          // log weights, so long runs do not underflow
    const played = [];
    for (const loss of lossRounds) {
        const top = Math.max(...logw), w = logw.map(l => Math.exp(l - top)), S = w.reduce((a, b) => a + b, 0);
        played.push(w.reduce((s, wi, i) => s + wi / S * loss[i], 0));
        logw = logw.map((l, i) => l - eta * loss[i]);
    }
    return played;
}
// a zero-sum matrix game (row player maximises A[i][j]) by Freund and Schapire's scheme: the row player runs
// multiplicative weights on its payoffs, the column player answers each mixed strategy with a best response.
// The averages are an epsilon-equilibrium; lower and upper bounds on the game value come for free.
function mwZeroSum(A, T) {
    const m = A.length, n = A[0].length;
    let lo = Math.min(...A.flat()), hi = Math.max(...A.flat());
    const range = Math.max(1e-12, hi - lo), eta = Math.sqrt(8 * Math.log(Math.max(2, m)) / T);
    let logw = new Array(m).fill(0);
    const xbar = new Array(m).fill(0), ybar = new Array(n).fill(0), bounds = [];
    let nextRecord = 1;                       // record the bounds at geometrically spaced rounds, for plotting
    for (let t = 0; t < T; t++) {
        const top = Math.max(...logw), w = logw.map(l => Math.exp(l - top)), S = w.reduce((a, b) => a + b, 0), x = w.map(v => v / S);
        let jBest = 0, vBest = Infinity;
        for (let j = 0; j < n; j++) { let v = 0; for (let i = 0; i < m; i++) v += x[i] * A[i][j]; if (v < vBest) { vBest = v; jBest = j; } }
        x.forEach((p, i) => { xbar[i] += p / T; });
        ybar[jBest] += 1 / T;
        logw = logw.map((l, i) => l + eta * (A[i][jBest] - lo) / range);          // payoffs scaled to [0, 1]
        if (t + 1 >= nextRecord || t === T - 1) { bounds.push(boundsOf(A, xbar.map(v => v * T / (t + 1)), ybar.map(v => v * T / (t + 1)), t + 1)); nextRecord = Math.ceil((t + 1) * 1.1); }
    }
    const b = boundsOf(A, xbar, ybar, T);
    return { x: xbar, y: ybar, lower: b.lower, upper: b.upper, bounds };
}
function boundsOf(A, x, y, t) {               // the guaranteed value of x, and the most the row player gets against y
    const m = A.length, n = A[0].length;
    let lower = Infinity, upper = -Infinity;
    for (let j = 0; j < n; j++) { let v = 0; for (let i = 0; i < m; i++) v += x[i] * A[i][j]; lower = Math.min(lower, v); }
    for (let i = 0; i < m; i++) { let v = 0; for (let j = 0; j < n; j++) v += A[i][j] * y[j]; upper = Math.max(upper, v); }
    return { t, lower, upper };
}
// END core
