'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const items = Array.from({ length: 60 }, (_, i) => ({ key: i, w: i % 10 === 0 ? 500 : 1 + R(30) }));
    const pred = key => key % 3 === 0, truth = items.filter(it => pred(it.key)).reduce((s, it) => s + it.w, 0);
    let sum = 0, sumStream = 0; const runs = 20000;
    for (let t = 0; t < runs; t++) {
        const r = C.prioritySample(items, 8);
        ok(r.sample.length === 8, 'size');
        sum += C.subsetEstimate(r, pred);
        sumStream += C.subsetEstimate(C.prioritySampleStream(items, 8), pred);
    }
    ok(Math.abs(sum / runs / truth - 1) < 0.015, 'unbiased ' + sum / runs / truth);
    ok(Math.abs(sumStream / runs / truth - 1) < 0.015, 'stream unbiased ' + sumStream / runs / truth);
    // heavy items (w >= tau) are always kept and estimated exactly
    const r = C.prioritySample(items, 15);
    for (const it of r.sample) ok(it.est >= it.w && (it.w < r.tau || it.est === it.w), 'estimate');
    const all = C.prioritySampleStream(items.slice(0, 5), 8);
    ok(all.sample.length === 5 && all.sample.every(it => it.est === it.w), 'fewer items than k');
    {
    // the post's six invoices with the numbers it draws, and one over 5 euros with the bar at 20
    const amount = [90, 40, 10, 8, 6, 6], drawn = [0.6, 0.5, 0.8, 0.2, 0.3, 0.9], real = Math.random; let turn = 0;
    Math.random = () => 1 - drawn[turn++ % 6]; let six; try { six = C.prioritySample(amount.map((w, key) => ({ key, w })), 3); } finally { Math.random = real; }
    ok(Math.abs(six.tau - 20) < 1e-9 && Math.abs(C.subsetEstimate(six, () => true) - 150) < 1e-9, 'six invoices: ' + six.tau + ' ' + C.subsetEstimate(six, () => true));
    }
    return 'mean estimate / truth over ' + runs + ' runs: ' + (sum / runs / truth).toFixed(4);
};
