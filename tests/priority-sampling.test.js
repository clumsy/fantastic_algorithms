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
    return 'mean estimate / truth over ' + runs + ' runs: ' + (sum / runs / truth).toFixed(4);
};
