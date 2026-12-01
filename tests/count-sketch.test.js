'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // Zipf-like stream: item i appears about 20000 / i times
    const counts = new Map(); let F2 = 0, N = 0;
    for (let i = 1; i <= 5000; i++) { const c = Math.max(1, Math.floor(20000 / i)); counts.set('k' + i, c); F2 += c * c; N += c; }
    const cs = new C.CountSketch(5, 512, 7);
    for (const [k, c] of counts) cs.add(k, c);
    const bound = 3 * Math.sqrt(F2 / 512);
    let worst = 0, bias = 0;
    for (const [k, c] of counts) { const e = cs.estimate(k) - c; worst = Math.max(worst, Math.abs(e)); bias += e; }
    ok(worst < bound, 'point error ' + worst + ' bound ' + bound);
    ok(Math.abs(bias / counts.size) < 5, 'mean error ' + bias / counts.size);
    const f2 = cs.secondMoment();
    ok(Math.abs(f2 / F2 - 1) < 0.15, 'F2 ' + f2 / F2);
    // signs cancel: adding and removing leaves zeros
    const z = new C.CountSketch(3, 16, 2); z.add('a', 5); z.add('b', 2); z.add('a', -5); z.add('b', -2);
    ok(z.rows.every(r => r.every(v => v === 0)), 'deletions');
    // unbiased per row: over many seeds, a single row's estimate averages to the true count
    const runs = 2000, light = [...counts].filter(([k]) => +k.slice(1) >= 20 && +k.slice(1) <= 400), target = 'k50';
    let sum = 0, sq = 0;
    for (let s = 1; s <= runs; s++) { const one = new C.CountSketch(1, 64, s); for (const [k, c] of light) one.add(k, c); const e = one.estimate(target); sum += e; sq += e * e; }
    const mean = sum / runs, sd = Math.sqrt(sq / runs - mean * mean);
    ok(Math.abs(mean - counts.get(target)) < 4 * sd / Math.sqrt(runs), 'single-row unbiased ' + mean + ' sd ' + sd);
    return 'worst point error ' + worst.toFixed(0) + ' (3√(F2/w) = ' + bound.toFixed(0) + '), F2 estimate off by ' + (100 * (f2 / F2 - 1)).toFixed(1) + '%';
};
