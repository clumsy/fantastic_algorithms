'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // relative error about 1.04 / sqrt(m) over a range of cardinalities, and merging equals the union
    for (const p of [10, 12]) {
        const m = 1 << p, se = 1.04 / Math.sqrt(m);
        for (const n of [100, 5000, 200000]) {
            const h = new C.HyperLogLog(p), tag = R(1e9);
            for (let i = 0; i < n; i++) h.add(tag + ':' + i);
            for (let i = 0; i < n; i += 3) h.add(tag + ':' + i);                 // repeats change nothing
            const e = h.estimate();
            ok(Math.abs(e - n) / n < 5 * se, 'p=' + p + ' n=' + n + ' estimate ' + e.toFixed(0));
        }
    }
    const a = new C.HyperLogLog(12), b = new C.HyperLogLog(12), u = new C.HyperLogLog(12);
    for (let i = 0; i < 30000; i++) { a.add('x' + i); u.add('x' + i); }
    for (let i = 20000; i < 60000; i++) { b.add('x' + i); u.add('x' + i); }
    a.merge(b);
    ok(a.M.every((v, j) => v === u.M[j]), 'merge equals the sketch of the union');
    let worst = 0;
    for (let t = 0; t < 20; t++) { const h = new C.HyperLogLog(12); for (let i = 0; i < 100000; i++) h.add(t + '/' + i); worst = Math.max(worst, Math.abs(h.estimate() - 1e5) / 1e5); }
    return '4,096 registers, 20 runs of 100,000 items: worst error ' + (100 * worst).toFixed(1) + '% (standard error 1.6%)';
};
