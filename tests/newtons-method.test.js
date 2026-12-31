'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // square roots: f(x) = x^2 - a from x0 = a + 1 agrees with Math.sqrt to an ulp or two
    let maxIt = 0;
    for (let t = 0; t < 3000; t++) {
        const a = Math.exp((Math.random() - 0.5) * 40), r = C.newton(x => x * x - a, x => 2 * x, Math.max(1, a));
        ok(r.ok && Math.abs(r.x - Math.sqrt(a)) <= 4 * Number.EPSILON * Math.sqrt(a), 'sqrt ' + a + ' ' + r.x);
        maxIt = Math.max(maxIt, r.xs.length - 1);
    }
    // quadratic convergence: digits double. sqrt(2) from 1: errors 4e-1, 9e-2, 2e-3, 2e-6, 2e-12
    const s2 = C.newton(x => x * x - 2, x => 2 * x, 1), errs = s2.xs.map(x => Math.abs(x - Math.SQRT2));
    for (let k = 2; k < 5; k++) ok(errs[k] < errs[k - 1] * errs[k - 1] && errs[k] > 0.1 * errs[k - 1] * errs[k - 1], 'quadratic ' + errs);
    // a double root converges only linearly: (x - 1)^2 halves the error each step
    const dbl = C.newton(x => (x - 1) * (x - 1), x => 2 * (x - 1), 2, 20);
    for (let k = 1; k < 10; k++) ok(Math.abs(Math.abs(dbl.xs[k] - 1) - 0.5 ** k) < 1e-12, 'linear at a double root');
    // failures: x^3 - 2x + 2 from 0 cycles 0, 1, 0, 1; atan from 1.5 runs away
    const cyc = C.newton(x => x ** 3 - 2 * x + 2, x => 3 * x * x - 2, 0, 8);
    ok(!cyc.ok && cyc.xs.join() === '0,1,0,1,0,1,0,1,0', 'two-cycle ' + cyc.xs);
    const at = C.newton(Math.atan, x => 1 / (1 + x * x), 1.5, 6);
    ok(Math.abs(at.xs[5]) > 1000, 'atan diverges ' + at.xs);
    // bracketed Newton: random polynomials with known roots; it always finds a root in the bracket
    let sn = 0, bs = 0, bis = 0, polys = 0;
    for (let t = 0; t < 2000; t++) {
        const roots = Array.from({ length: 1 + R(5) }, () => Math.random() * 20 - 10);
        const f = x => roots.reduce((p, r) => p * (x - r), 1);
        const df = x => roots.reduce((s, _, i) => s + roots.reduce((p, r, j) => (j === i ? p : p * (x - r)), 1), 0);
        let a = Math.random() * 30 - 15, b = a + Math.random() * 20;
        if ((f(a) < 0) === (f(b) < 0) || f(a) === 0 || f(b) === 0) continue;
        const r = C.safeNewton(f, df, a, b), q = C.bisect(f, a, b);
        ok(r.x >= a && r.x <= b, 'inside bracket');
        const near = Math.min(...roots.map(z => Math.abs(z - r.x)));
        ok(near < 1e-9 * Math.max(1, Math.abs(r.x)) || Math.abs(f(r.x)) < 1e-9, 'found a root ' + JSON.stringify([roots, a, b, r]));
        sn += r.steps; bs += q.steps; bis += r.bisections; polys++;
    }
    // integer square roots of big integers
    for (let t = 0; t < 2000; t++) {
        let n = 0n; const bits = 1 + R(2000); for (let i = 0; i < bits; i += 30) n = (n << 30n) | BigInt(R(1 << 30));
        if (t < 50) n = BigInt(t); if (t >= 50 && t < 100) n = (BigInt(t) ** 40n) ** 2n - BigInt(t % 2);
        const r = C.isqrt(n); ok(r * r <= n && (r + 1n) * (r + 1n) > n, 'isqrt ' + n);
    }
    // reciprocals with multiplications only
    let worst = 0;
    for (let t = 0; t < 20000; t++) {
        const d = (Math.random() < 0.5 ? -1 : 1) * Math.exp((Math.random() - 0.5) * 200), r = C.reciprocal(d);
        worst = Math.max(worst, Math.abs(r.value * d - 1));
    }
    ok(worst < 4 * Number.EPSILON, 'reciprocal ' + worst);
    // a system: the circle x^2 + y^2 = 4 and the curve y = e^x - 1 meet near (1.0, 1.7) and (-1.8, -0.8)
    const F = ([x, y]) => [x * x + y * y - 4, Math.exp(x) - 1 - y], J = ([x, y]) => [[2 * x, 2 * y], [Math.exp(x), -1]];
    const p = C.newtonSystem(F, J, [1, 1]), q = C.newtonSystem(F, J, [-2, -1]);
    ok(p.ok && q.ok && Math.hypot(...F(p.x)) < 1e-12 && Math.hypot(...F(q.x)) < 1e-12 && p.x[0] > 0 && q.x[0] < 0 && p.iters <= 8, 'system ' + JSON.stringify([p, q]));
    // basins of z^3 = 1: near each root Newton goes to that root; the picture has the threefold symmetry
    for (let t = 0; t < 3000; t++) {
        const k = R(3), [cr, ci] = C.CUBE_ROOTS[k], ang = Math.random() * 2 * Math.PI, rad = Math.random() * 0.4;
        ok(C.cubeBasin(cr + rad * Math.cos(ang), ci + rad * Math.sin(ang)).root === k, 'near root goes to root');
        const x = Math.random() * 4 - 2, y = Math.random() * 4 - 2, b0 = C.cubeBasin(x, y);
        const c = Math.cos(2 * Math.PI / 3), s = Math.sin(2 * Math.PI / 3), b1 = C.cubeBasin(c * x - s * y, s * x + c * y);
        if (b0.root >= 0 && b1.root >= 0 && b0.iters < 25) ok(b1.root === (b0.root + 1) % 3, 'rotating z rotates its basin');
    }
    {
    // the post's table, one seventh, and the slope at 3
    const side = C.newton(x => x * x - 2, x => 2 * x, 1).xs; ok(Math.abs(side[1] - 1.5) < 1e-12 && Math.abs(side[2] - 17 / 12) < 1e-12 && Math.abs(side[4] - Math.SQRT2) < 1e-11, 'table ' + side);
    let q = 0.1; const sev = [0, 0, 0, 0].map(() => q = q * (2 - 7 * q)); ok(sev[0].toFixed(2) === '0.13' && sev[1].toFixed(4) === '0.1417' && sev[2].toFixed(6) === '0.142848' && sev[3].toFixed(9) === '0.142857142', 'one seventh ' + sev);
    ok(Math.abs(C.newton(x => x * x - 2, x => 2 * x, 3).xs[1] - (3 - 7 / 6)) < 1e-12, 'from 3');
    }
    return 'Newton matched Math.sqrt on 3,000 numbers from e^-20 to e^20 in at most ' + maxIt + ' steps; for sqrt(2) the error went ' + errs.slice(0, 5).map(e => e.toExponential(0)).join(', ') + '; it halved each step at a double root, cycled on x^3 - 2x + 2 and diverged on atan; bracketed Newton found a root of ' + polys + ' random polynomials in ' + (sn / polys).toFixed(1) + ' steps on average (' + bis + ' of them bisections) against ' + (bs / polys).toFixed(1) + ' for bisection; isqrt was exact on 2,000 integers up to 2,000 bits; 1/d by multiplications only was within ' + (worst / Number.EPSILON).toFixed(1) + ' ulp; the system and the z^3 = 1 basins checked out';
};
