'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rnd = () => (R(1 << 30) + 0.5) / (1 << 30);
    const near = (a, b, e = 1e-9) => Math.abs(a - b) < e;
    ok(near(C.binomCdf(5, 20, 0.5), 0.020694732666015625, 1e-12), 'binomial cdf');
    // n = 20: the median lies between the 6th and 15th smallest with probability 1 - 2 P(X <= 5)
    const m20 = C.quantileInterval(20);
    ok(m20.lo === 6 && m20.hi === 15 && near(m20.cover, 1 - 2 * 0.020694732666015625, 1e-12), 'median interval ' + JSON.stringify(m20));
    // and that holds for any continuous distribution, checked by simulation
    const dists = [() => rnd(), () => -Math.log(rnd()), () => Math.tan(Math.PI * (rnd() - 0.5))], med = [0.5, Math.LN2, 0];
    const T = 20000; let hit = 0;
    for (let t = 0; t < T; t++) { const d = t % 3, a = Array.from({ length: 20 }, dists[d]).sort((x, y) => x - y); if (a[5] <= med[d] && med[d] <= a[14]) hit++; }
    ok(Math.abs(hit / T - m20.cover) < 4 * Math.sqrt(m20.cover * (1 - m20.cover) / T), 'simulated ' + hit / T);
    // Wilson against Wald: exact coverage at a small rate
    const cw = C.exactCoverage(C.wald, 50, 0.02), cs = C.exactCoverage(C.wilson, 50, 0.02), cc = C.exactCoverage(C.clopperPearson, 50, 0.02);
    ok(cw < 0.7 && cs > 0.9 && cc >= 0.95, 'coverage at p = 0.02, n = 50: ' + [cw, cs, cc]);
    const table = f => { const memo = {}; return (x, n) => (memo[n + ',' + x] = memo[n + ',' + x] || f(x, n)); };   // intervals depend on x and n only
    const CP = table(C.clopperPearson), W = table(C.wald), S = table(C.wilson);
    let worstCP = 1, avgW = 0, avgS = 0, k = 0;
    for (let p = 0.005; p < 1; p += 0.005, k++) { worstCP = Math.min(worstCP, C.exactCoverage(CP, 40, p)); avgW += C.exactCoverage(W, 40, p); avgS += C.exactCoverage(S, 40, p); }
    ok(worstCP >= 0.95 - 1e-9, 'Clopper-Pearson never below 95%: ' + worstCP);
    // zero events: the exact upper bound and the rule of three
    ok(near(C.zeroEventUpper(100), 1 - Math.pow(0.05, 0.01)) && Math.abs(C.zeroEventUpper(100) - 0.03) < 0.001, 'rule of three');
    ok(near(C.clopperPearson(0, 20)[1], 1 - Math.pow(0.025, 1 / 20), 1e-9), 'two-sided zero case');
    const w0 = C.wald(0, 20), s0 = C.wilson(0, 20);
    ok(w0[0] === 0 && w0[1] === 0 && near(s0[1], 3.8416 / 23.8416, 1e-9), 'zero of 20');
    const f = x => (100 * x).toFixed(1) + '%';
    {
        // the post's tables: 5, 10, 20 and 100 people, nothing in n tries, and the two shops
        ok(near(1 - 2 * C.binomCdf(0, 5, 0.5), 15 / 16) && [10, 20, 100].map(n => { const q = C.quantileInterval(n); return q.lo + '-' + q.hi + ' ' + Math.round(100 * q.cover); }).join() === '2-9 98,6-15 96,40-61 96', 'sleepers');
        ok([20, 100, 600, 3000].map(n => (100 * C.zeroEventUpper(n)).toPrecision(3)).join() === '13.9,2.95,0.498,0.0998', 'never happened');
        const pct = I => I.map(v => Math.round(100 * Math.max(0, v))).join('-'); ok([[5, 5], [93, 100], [0, 20]].map(([x, n]) => pct(C.wilson(x, n))).join() === '57-100,86-97,0-16' && pct(C.wald(93, 100)) === '88-98', 'two shops');
    }
    return 'median of 20: ranks 6 to 15, coverage ' + f(m20.cover) + ' exactly, simulated ' + f(hit / T) + ' over uniform, exponential and Cauchy data; at p = 0.02 and n = 50 the 95% intervals cover: Wald ' + f(cw) +
        ', Wilson ' + f(cs) + ', Clopper-Pearson ' + f(cc) + '; for n = 40 averaged over p: Wald ' + f(avgW / k) + ', Wilson ' + f(avgS / k) + ', Clopper-Pearson never below ' + f(worstCP) +
        '; zero events in 100 trials: 95% upper bound ' + C.zeroEventUpper(100).toFixed(4);
};
