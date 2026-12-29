'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let worst = 0;
    for (let t = 0; t < 3000; t++) {
        const n = R(60), a = Array.from({ length: n }, () => R(20)).sort((x, y) => x - y), x = R(24) - 2;
        const steps = [], lb = C.lowerBound(a, x, steps), ub = C.upperBound(a, x);
        ok(lb === (a.some(v => v >= x) ? a.findIndex(v => v >= x) : n) && ub === (a.some(v => v > x) ? a.findIndex(v => v > x) : n), 'bounds');
        ok(C.countEqual(a, x) === a.filter(v => v === x).length, 'count');
        ok(steps.length <= Math.ceil(Math.log2(n + 1)), 'at most ceil(log2(n + 1)) probes: ' + steps.length + ' for ' + n);
        worst = Math.max(worst, steps.length);
    }
    // every boundary position of a predicate over [0, n) is found
    for (let n = 0; n <= 70; n++) for (let k = 0; k <= n; k++) ok(C.partitionPoint(0, n, i => i >= k) === k, 'boundary ' + k + ' of ' + n);
    // the broken loop of the demo: right, or stuck on a last place that is false, which happens for every boundary but 0
    for (let n = 0; n <= 70; n++) for (let k = 0; k <= n; k++) {
        const st = [], r = C.partitionPointBroken(0, n, i => i >= k, st), z = st[st.length - 1];
        ok(k === 0 ? r === 0 : r === null && z.lo === k - 1 && z.hi === k && !z.p && st.filter(q => q.lo === z.lo && q.hi === z.hi).length === 3, 'without + 1: ' + k + ' of ' + n);
    }
    // search on the answer against trying every capacity
    for (let t = 0; t < 300; t++) {
        const w = Array.from({ length: 1 + R(15) }, () => 1 + R(10)), d = 1 + R(w.length);
        let c = Math.max(...w); while (C.daysNeeded(w, c) > d) c++;
        ok(C.minCapacity(w, d) === c, 'capacity');
    }
    // bisection: sqrt 2 to 1e-12 in about 41 halvings of [1, 2]
    const r = C.bisect(x => x * x - 2, 1, 2);
    ok(Math.abs(r.x - Math.SQRT2) < 1e-11 && r.n <= 41, 'sqrt 2 ' + r.x + ' ' + r.n);
    const c3 = C.bisect(x => x * x * x - x - 2, 1, 2);
    ok(Math.abs(c3.x ** 3 - c3.x - 2) < 1e-10, 'cubic');
    return 'lower and upper bounds equal a linear scan on 3,000 random sorted arrays with duplicates, never more than ceil(log2(n + 1)) probes (at most ' + worst + '); every boundary of a predicate on [0, n) for n up to 70, and without the + 1 the loop hangs for every boundary but 0; search on the answer equal to trying every capacity on 300 cases; bisection finds sqrt 2 to 1e-12 in ' + r.n + ' halvings';
};
