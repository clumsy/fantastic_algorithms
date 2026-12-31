'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // systematic resampling copies each particle floor(N w) or ceil(N w) times
    for (let t = 0; t < 300; t++) {
        const m = 1 + Math.floor(Math.random() * 30), N = 1 + Math.floor(Math.random() * 200);
        let w = Array.from({ length: m }, () => Math.random() ** 3); const S = w.reduce((a, b) => a + b, 0); w = w.map(x => x / S);
        const idx = C.systematicResample(w, N), cnt = new Array(m).fill(0); idx.forEach(i => cnt[i]++);
        ok(idx.length === N && cnt.every((c, i) => c >= Math.floor(N * w[i] - 1e-9) && c <= Math.ceil(N * w[i] + 1e-9)), 'systematic counts');
    }
    // on the linear-Gaussian random walk the filter's mean tracks the exact Kalman mean
    const q = 1, r = 4, T = 60;
    let x = 0; const ys = [];
    for (let t = 0; t < T; t++) { x += Math.sqrt(q) * C.gauss(); ys.push(x + Math.sqrt(r) * C.gauss()); }
    const kf = C.kalman1d(ys, q, r, 0, 1);
    const model = { init: () => C.gauss(), move: v => v + Math.sqrt(q) * C.gauss(), logLik: (y, v) => -0.5 * (y - v) ** 2 / r };
    const pf = C.particleFilter(model, ys, 20000);
    let worst = 0;
    pf.forEach((s, t) => { worst = Math.max(worst, Math.abs(s.mean - kf[t].mean) / Math.sqrt(kf[t].variance)); });
    ok(worst < 0.1, 'within 0.1 standard deviations of the Kalman mean: ' + worst);
    // on the growth model the filter is far better than the same particles moved without looking at the data
    let ePF = 0, ePrior = 0, runs = 20;
    const blind = { ...C.growthModel, logLik: () => 0 };
    for (let k = 0; k < runs; k++) {
        const { xs, ys: obs } = C.simulateGrowth(50);
        const a = C.particleFilter(C.growthModel, obs, 1000), b = C.particleFilter(blind, obs, 1000);
        xs.forEach((v, t) => { ePF += (a[t].mean - v) ** 2; ePrior += (b[t].mean - v) ** 2; });
    }
    const n = runs * 50;
    ok(ePF < 0.5 * ePrior, 'the data help: ' + ePF / n + ' vs ' + ePrior / n);
    {
    // the post's four toy ships: how well they fit, and two copies each of the middle ones
    const fits = (xs, y) => { const l = xs.map(x => Math.exp(-(((x - y) / 2) ** 2) / 2)), s = l.reduce((a, b) => a + b, 0); return l.map(v => v / s); }, pc = f => f.map(v => Math.round(100 * v)).join();
    ok(pc(fits([2, 5, 8, 12], 7)) === '3,38,56,3' && pc(fits([7, 9, 11, 12], 10)) === '12,33,33,22', 'fits ' + pc(fits([2, 5, 8, 12], 7)));
    let even = 0; for (let t = 0; t < 400; t++) { const c = C.systematicResample(fits([2, 5, 8, 12], 7), 4), n = k => c.filter(i => i === k).length; ok(n(2) === 2 || n(2) === 3, 'copies'); if (c.join() === '1,1,2,2') even++; } ok(even > 100, 'two and two: ' + even);
    }
    return 'systematic resampling copies each particle floor or ceil of N w times; with 20,000 particles the mean stays within ' + worst.toFixed(3) + ' standard deviations of the exact Kalman filter on a random walk; on the growth model of Gordon et al. the mean squared error is ' + (ePF / n).toFixed(1) + ' with 1,000 particles, against ' + (ePrior / n).toFixed(1) + ' without the observations';
};
