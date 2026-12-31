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
    {
    // the post's twelve guests on a note with four lines, and the two doors
    const names = 'Ann Bob Cleo Dan Eve Finn Gina Hugo Ida Jack Kim Leo'.split(' '), note = l => { const h = new C.HyperLogLog(2); l.forEach(n => h.add(n)); return h; };
    const all = note(names), d1 = note(names.slice(0, 6)), d2 = note(names.slice(6));
    ok([...all.M].join('') === '4222' && [...d1.M].join('') === '1212' && [...d2.M].join('') === '4122' && all.estimate().toFixed(1) === '11.2', 'twelve guests');
    ok(names.map(n => Math.clz32(C.hash32(n)) + 1).join('') === '111231141126', 'first 1 of each guest');
    }
    return '4,096 registers, 20 runs of 100,000 items: worst error ' + (100 * worst).toFixed(1) + '% (standard error 1.6%)';
};
