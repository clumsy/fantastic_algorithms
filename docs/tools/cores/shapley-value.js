// BEGIN core
// The Shapley value (Shapley, 1953): a fair split of what a coalition of n players can achieve together. v(S)
// is the worth of coalition S (a bitmask); player i gets its marginal contribution v(S + i) - v(S) averaged over
// all n! orders in which the players could arrive, S being those before i. It is the only split that is
// efficient (shares add up to v(all)), symmetric, gives nothing to players who never add anything, and is additive.
function shapleyExact(n, v) {                 // over subsets: weight |S|! (n - |S| - 1)! / n!, O(n 2^n) evaluations
    const fact = [1]; for (let k = 1; k <= n; k++) fact.push(fact[k - 1] * k);
    const phi = new Array(n).fill(0), val = new Float64Array(1 << n);
    for (let S = 0; S < 1 << n; S++) val[S] = v(S);
    for (let S = 0; S < 1 << n; S++) {
        let k = 0; for (let x = S; x; x &= x - 1) k++;
        for (let i = 0; i < n; i++) if (!(S >> i & 1)) phi[i] += fact[k] * fact[n - k - 1] / fact[n] * (val[S | 1 << i] - val[S]);
    }
    return phi;
}
function shapleySample(n, v, orders) {        // Monte Carlo: average marginal contributions over random orders
    const phi = new Array(n).fill(0), p = [...Array(n).keys()];
    for (let t = 0; t < orders; t++) {
        for (let i = n - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [p[i], p[j]] = [p[j], p[i]]; }
        let S = 0, prev = v(0);
        for (const i of p) { S |= 1 << i; const cur = v(S); phi[i] += cur - prev; prev = cur; }
    }
    return phi.map(x => x / orders);
}
// weighted voting: a coalition wins when its total weight reaches the quota. The Shapley-Shubik power index of
// player i is the share of orders in which i is pivotal. Count, by dynamic programming over the other players,
// the coalitions of each size k and weight w, then add those with q - w_i <= w < q. O(n^2 W) per player for
// integer weights totalling W, so it works for n far beyond 2^n enumeration.
function shapleyShubik(weights, quota) {
    const n = weights.length, W = weights.reduce((a, b) => a + b, 0);
    const lf = [0]; for (let k = 1; k <= n; k++) lf.push(lf[k - 1] + Math.log(k));    // log factorials: exact enough, no overflow
    return weights.map((wi, i) => {
        // cnt[k][w]: coalitions of the others with k members and weight w (as doubles: counts can be large)
        let cnt = Array.from({ length: n }, () => new Float64Array(W + 1));
        cnt[0][0] = 1;
        let size = 0;
        weights.forEach((wj, j) => {
            if (j === i) return;
            size++;
            for (let k = size; k >= 1; k--) { const a = cnt[k], b = cnt[k - 1]; for (let w = W; w >= wj; w--) a[w] += b[w - wj]; }
        });
        let p = 0;
        for (let k = 0; k < n; k++) for (let w = Math.max(0, quota - wi); w < quota && w <= W; w++) if (cnt[k][w]) p += cnt[k][w] * Math.exp(lf[k] + lf[n - k - 1] - lf[n]);
        return p;
    });
}
// the airport game: runway costs c_1 <= ... <= c_n, a coalition pays for the longest runway any member needs.
// Its Shapley value has a closed form (Littlechild and Owen, 1973): split each segment equally among those who use it.
function airport(costs) {
    const order = costs.map((c, i) => [c, i]).sort((a, b) => a[0] - b[0]), phi = new Array(costs.length).fill(0);
    let acc = 0, prev = 0;
    order.forEach(([c, i], k) => { acc += (c - prev) / (costs.length - k); prev = c; phi[i] = acc; });
    return phi;
}
// END core
