'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let n = 1; n <= 40; n++) {
        const { x, w } = C.gaussNodes(n);
        ok(Math.abs(w.reduce((a, b) => a + b, 0) - 2) < 1e-12, 'weights sum to 2 for n = ' + n);
        ok(x.every((z, i) => !i || z > x[i - 1]) && x.every(z => Math.abs(C.legendre(n, z)[0]) < 1e-11), 'roots of P_' + n);
        // exact for every monomial of degree <= 2n - 1, and not for degree 2n
        for (let d = 0; d <= Math.min(2 * n - 1, 40); d++) {
            const exact = d % 2 ? 0 : 2 / (d + 1), got = C.gaussLegendre(t => t ** d, -1, 1, n);
            ok(Math.abs(got - exact) < 1e-11, 'degree ' + d + ' with n = ' + n);
        }
        if (n <= 10) ok(Math.abs(C.gaussLegendre(t => t ** (2 * n), -1, 1, n) - 2 / (2 * n + 1)) > 1e-6, 'degree 2n is not exact');
    }
    ok(Math.abs(C.gaussLegendre(Math.sin, 0, Math.PI, 10) - 2) < 1e-13, 'sin');
    ok(Math.abs(C.simpson(t => t ** 3, 0, 1, 2) - 0.25) < 1e-15 && Math.abs(C.trapezoid(t => t, 0, 1, 1) - 0.5) < 1e-15, 'Newton-Cotes rules');
    const f = t => Math.exp(t), want = Math.E - 1;
    {
    // the post's field: two measurements against the ends, and five for e^x
    const two = f => C.gaussLegendre(f, -1, 1, 2), near = (a, b) => Math.abs(a - b) < 1e-12;
    ok(near(two(x => 1), 2) && near(two(x => 1 + x), 2) && near(two(x => 1 + x * x), 8 / 3) && near(two(x => 1 + x ** 3), 2) && near(C.gaussNodes(2).x[1], 1 / Math.sqrt(3)), 'the field');
    const ex = Math.E - 1, off = v => Math.abs(v - ex); ok(off(C.gaussLegendre(Math.exp, 0, 1, 5)) < 7e-13 && off(C.simpson(Math.exp, 0, 1, 4)).toFixed(5) === '0.00004' && off(C.trapezoid(Math.exp, 0, 1, 4)).toFixed(3) === '0.009', 'five measurements');
    }
    return 'e^x on [0, 1]: Gauss with 5 points errs ' + Math.abs(C.gaussLegendre(f, 0, 1, 5) - want).toExponential(1) + ', Simpson with 5 points ' + Math.abs(C.simpson(f, 0, 1, 4) - want).toExponential(1) + ', trapezoid with 5 ' + Math.abs(C.trapezoid(f, 0, 1, 4) - want).toExponential(1);
};
