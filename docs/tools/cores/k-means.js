// BEGIN core
// k-means clustering: choose k centres to minimise the sum of squared distances from every point to its nearest
// centre. Lloyd's algorithm (1957, published 1982) alternates two steps that each lower that cost, assigning points to
// their nearest centre and moving each centre to the mean of its points, and stops at a local minimum. Where it ends
// depends on where it starts: k-means++ (Arthur and Vassilvitskii, 2007) picks each new starting centre with
// probability proportional to its squared distance from the centres already chosen, which is O(log k)-competitive with
// the optimum in expectation before Lloyd's algorithm even runs. Points are arrays of numbers.
const d2 = (a, b) => { let s = 0; for (let i = 0; i < a.length; i++) { const d = a[i] - b[i]; s += d * d; } return s; };
function nearest(p, C) { let best = 0, bd = Infinity; C.forEach((c, j) => { const d = d2(p, c); if (d < bd) { bd = d; best = j; } }); return [best, bd]; }
function cost(P, C) { return P.reduce((s, p) => s + nearest(p, C)[1], 0); }
function seedRandom(P, k, rnd = Math.random) { const idx = new Set(); while (idx.size < Math.min(k, P.length)) idx.add(Math.floor(rnd() * P.length)); return [...idx].map(i => P[i].slice()); }
function seedPlusPlus(P, k, rnd = Math.random) {
    const C = [P[Math.floor(rnd() * P.length)].slice()], D = P.map(p => d2(p, C[0]));
    while (C.length < k) {
        const total = D.reduce((a, b) => a + b, 0);
        if (total === 0) break;                        // fewer distinct points than k
        let u = rnd() * total, i = 0;
        while (i < P.length - 1 && u >= D[i]) { u -= D[i]; i++; }
        C.push(P[i].slice());
        P.forEach((p, j) => { D[j] = Math.min(D[j], d2(p, P[i])); });
    }
    return C;
}
// one Lloyd iteration: assign, then move every centre to its cluster's mean (an empty cluster keeps its centre)
function lloydStep(P, C) {
    const dim = P[0].length, sum = C.map(() => new Array(dim).fill(0)), cnt = C.map(() => 0), assign = P.map(p => nearest(p, C)[0]);
    P.forEach((p, i) => { const j = assign[i]; cnt[j]++; for (let t = 0; t < dim; t++) sum[j][t] += p[t]; });
    return { centres: C.map((c, j) => cnt[j] ? sum[j].map(v => v / cnt[j]) : c.slice()), assign };
}
function kmeans(P, k, seed = 'plusplus', rnd = Math.random, maxIter = 100) {
    let C = seed === 'plusplus' ? seedPlusPlus(P, k, rnd) : seedRandom(P, k, rnd);
    const history = [cost(P, C)];
    let assign = null;
    for (let it = 0; it < maxIter; it++) {
        const s = lloydStep(P, C), same = assign && s.assign.every((a, i) => a === assign[i]);
        C = s.centres; assign = s.assign; history.push(cost(P, C));
        if (same) break;
    }
    return { centres: C, assign, cost: history[history.length - 1], history };
}
// the exact optimum for points on a line: clusters are runs of the sorted points, so dynamic programming over the
// sorted order finds it in O(k n^2); the check for Lloyd's local minima
function kmeans1DOptimal(xs, k) {
    const a = xs.slice().sort((p, q) => p - q), n = a.length, S = [0], Q = [0];
    a.forEach(x => { S.push(S[S.length - 1] + x); Q.push(Q[Q.length - 1] + x * x); });
    const w = (i, j) => { const m = j - i, s = S[j] - S[i]; return Q[j] - Q[i] - s * s / m; };      // cost of a[i..j)
    let dp = Array.from({ length: n + 1 }, (_, j) => j ? w(0, j) : 0);
    for (let g = 2; g <= k; g++) { const nd = new Array(n + 1).fill(Infinity); nd[0] = 0; for (let j = 1; j <= n; j++) for (let i = g - 1; i < j; i++) nd[j] = Math.min(nd[j], dp[i] + w(i, j)); dp = nd; }
    return dp[n];
}
// END core
