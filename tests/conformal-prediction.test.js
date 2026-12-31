'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rnd = () => (R(1 << 30) + 0.5) / (1 << 30);
    ok(C.conformalQuantile([5, 1, 4, 2, 3], 0.2) === 5 && C.conformalQuantile([5, 1, 4, 2, 3], 0.4) === 4 && C.conformalQuantile([1, 2], 0.1) === Infinity, 'quantile');
    const c = C.fitPoly([0, 0.5, 1], [1, 2, 3], 1); ok(Math.abs(c[0] - 1) < 1e-6 && Math.abs(c[1] - 2) < 1e-6, 'line fit');
    // coverage: the share of new points inside the interval is exactly k / (n + 1), for any model and data
    const out = [];
    for (const [n, alpha] of [[19, 0.1], [9, 0.25], [49, 0.05]]) {
        const k = Math.ceil((n + 1) * (1 - alpha)), want = k / (n + 1), T = 6000; let hit = 0;
        for (let t = 0; t < T; t++) {
            const kind = ['sine', 'heavy', 'line'][t % 3], deg = [1, 3, 6][Math.floor(t / 3) % 3];
            const train = C.makeData(20, kind, rnd), calib = C.makeData(n, kind, rnd), [x, y] = C.makeData(1, kind, rnd)[0];
            const { coef, q } = C.splitConformal(train, calib, alpha, deg);
            if (Math.abs(y - C.evalPoly(coef, x)) <= q) hit++;
        }
        const sd = Math.sqrt(want * (1 - want) / T);
        ok(Math.abs(hit / T - want) < 4 * sd, 'coverage ' + hit / T + ' against ' + want + ' for n = ' + n);
        out.push('n = ' + n + ', alpha = ' + alpha + ': ' + (100 * hit / T).toFixed(1) + '% against ' + (100 * want).toFixed(1) + '%');
    }
    // the naive interval from the training residuals undercovers an overfitted model
    let naive = 0, conf = 0; const T2 = 3000;
    for (let t = 0; t < T2; t++) {
        const train = C.makeData(12, 'sine', rnd), calib = C.makeData(19, 'sine', rnd), [x, y] = C.makeData(1, 'sine', rnd)[0];
        const { coef, q } = C.splitConformal(train, calib, 0.1, 8);
        const qn = C.conformalQuantile(train.map(([a, b]) => Math.abs(b - C.evalPoly(coef, a))), 0.1), r = Math.abs(y - C.evalPoly(coef, x));
        if (r <= qn) naive++; if (r <= q) conf++;
    }
    ok(conf / T2 > 0.87 && naive / T2 < 0.8, 'naive ' + naive / T2 + ', conformal ' + conf / T2);
    {
        // the post's nine buses: the eighth error for 80%, the ninth for 90%, nothing for 95%
        const bus = [2, 0.5, 4, 1, 3, 1.5, 7, 2.5, 0]; ok([0.2, 0.1, 0.05].map(a => C.conformalQuantile(bus, a)).join() === '4,7,Infinity', 'nine buses');
    }
    return 'coverage over 6,000 random datasets each, three noise shapes and three model degrees: ' + out.join('; ') +
        '; a degree-8 fit on 12 points: training residuals cover ' + (100 * naive / T2).toFixed(1) + '%, conformal ' + (100 * conf / T2).toFixed(1) + '% (target 90%)';
};
