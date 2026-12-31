'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // van der Corput in base 2: 1/2, 1/4, 3/4, 1/8, 5/8, 3/8, 7/8
    ok(JSON.stringify([1, 2, 3, 4, 5, 6, 7].map(i => C.radicalInverse(i, 2))) === JSON.stringify([0.5, 0.25, 0.75, 0.125, 0.625, 0.375, 0.875]), 'base 2');
    ok(Math.abs(C.radicalInverse(5, 3) - (2 / 3 + 1 / 9)) < 1e-15, 'base 3: 5 = 12 in base 3 -> 0.21');
    // the first b^k points of the base-b sequence hit every interval [j / b^k, (j + 1) / b^k) once
    for (const b of [2, 3, 5]) for (let k = 1; k <= 4; k++) {
        const m = b ** k, seen = new Set();
        for (let i = 0; i < m; i++) seen.add(Math.floor(C.radicalInverse(i, b) * m + 1e-9));
        ok(seen.size === m, 'stratified ' + b + '^' + k);
    }
    ok(Array.from({ length: 2000 }, (_, i) => C.halton(i, 5)).every(p => p.every(v => v >= 0 && v < 1)), 'in the unit cube');
    // discrepancy: the sequences beat random points
    const n = 256, rnd = Array.from({ length: n }, () => [Math.random(), Math.random()]);
    const dH = C.starDiscrepancy(Array.from({ length: n }, (_, i) => C.halton(i + 1, 2))), dR = C.starDiscrepancy(Array.from({ length: n }, (_, i) => C.r2(i))), dU = C.starDiscrepancy(rnd);
    ok(dH < dU / 2 && dR < dU / 2, 'discrepancy ' + [dH, dR, dU]);
    // integration: f = e^(x + y) has integral (e - 1)^2; errors at n = 4096
    const f = (x, y) => Math.exp(x + y), I = (Math.E - 1) ** 2, N = 4096;
    let mc = 0; for (let t = 0; t < 30; t++) mc += (C.estimate(f, N, 'random') - I) ** 2; mc = Math.sqrt(mc / 30);
    const eh = Math.abs(C.estimate(f, N, 'halton') - I), er = Math.abs(C.estimate(f, N, 'r2') - I);
    ok(eh < mc / 5 && er < mc / 5, 'QMC errors ' + eh + ', ' + er + ' vs MC ' + mc);
    // rate: Halton error falls about like 1/n, random like 1/sqrt(n)
    const e1 = Math.abs(C.estimate(f, 1024, 'halton') - I), e2 = Math.abs(C.estimate(f, 16384, 'halton') - I);
    ok(e1 / e2 > 6, 'Halton rate ' + e1 / e2);
    {
    // the post's table for the lake of known depth
    const f = (x, y) => Math.exp(x + y), I = (Math.E - 1) ** 2, off = n => Math.abs(C.estimate(f, n, 'halton') - I), rnd = n => Math.sqrt(Array.from({ length: 200 }, () => (C.estimate(f, n, 'random') - I) ** 2).reduce((s, v) => s + v, 0) / 200);
    ok(off(100).toFixed(2) === '0.07' && off(1000).toFixed(3) === '0.009' && off(10000).toFixed(4) === '0.0013' && Math.abs(rnd(1000) - 0.035) < 0.009, 'how far off');
    }
    return 'star discrepancy of 256 points: Halton ' + dH.toFixed(4) + ', R2 ' + dR.toFixed(4) + ', random ' + dU.toFixed(4) + '; integral of e^(x+y) with 4096 points: random errs ' + mc.toExponential(1) + ' (rms of 30 runs), Halton ' + eh.toExponential(1) + ', R2 ' + er.toExponential(1) + '; Halton from 1024 to 16384 points: error / ' + (e1 / e2).toFixed(0);
};
