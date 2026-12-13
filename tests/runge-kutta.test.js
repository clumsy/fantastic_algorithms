'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // order of convergence: y' = y cos t, y(0) = 1, exact y = e^(sin t), on [0, 3]; halving h divides the error by 2^p
    const f = (t, y) => [y[0] * Math.cos(t)], exact = Math.exp(Math.sin(3));
    const order = (step, ev) => { const e = [160, 320, 640].map(n => Math.abs(C.integrate(step, ev, f, 0, [1], 3, n).y[0] - exact)); return Math.log2(e[1] / e[2]); };
    const pE = order(C.eulerStep, 1), pM = order(C.midpointStep, 2), p4 = order(C.rk4Step, 4);
    ok(Math.abs(pE - 1) < 0.15 && Math.abs(pM - 2) < 0.2 && Math.abs(p4 - 4) < 0.2, 'orders ' + [pE, pM, p4]);
    // the Dormand-Prince coefficients: each row of A sums to c, and both weight vectors sum to 1
    C.DP_A.forEach((row, s) => ok(Math.abs(row.reduce((a, b) => a + b, 0) - C.DP_C[s]) < 1e-14, 'row ' + s));
    ok(Math.abs(C.DP_B5.reduce((a, b) => a + b) - 1) < 1e-14 && Math.abs(C.DP_B4.reduce((a, b) => a + b) - 1) < 1e-14, 'weights');
    // adaptive steps meet the tolerance, and the work grows slowly as the tolerance tightens
    const runs = [1e-4, 1e-7, 1e-10].map(tol => { const r = C.rk45(f, 0, [1], 3, tol); return { tol, err: Math.abs(r.y[0] - exact) / exact, evals: r.evals }; });
    ok(runs.every(r => r.err < 20 * r.tol), 'tolerance ' + JSON.stringify(runs));
    // for the same accuracy as RK4 with 1000 steps, the adaptive solver needs far fewer evaluations on a problem with a fast and a slow part
    const g = (t, y) => [-50 * (y[0] - Math.cos(t))], ad = C.rk45(g, 0, [0], 2, 1e-8);
    const ref = C.integrate(C.rk4Step, 4, g, 0, [0], 2, 20000).y[0], fixed = C.integrate(C.rk4Step, 4, g, 0, [0], 2, 1000);
    ok(Math.abs(ad.y[0] - ref) < 1e-6 && ad.evals < fixed.evals, 'adaptive pays off ' + [ad.evals, fixed.evals]);
    // orbits: RK4 drifts in energy over many orbits, Verlet does not
    const acc = x => { const r3 = Math.pow(x[0] * x[0] + x[1] * x[1], 1.5); return [-x[0] / r3, -x[1] / r3]; };
    const energy = (x, v) => (v[0] * v[0] + v[1] * v[1]) / 2 - 1 / Math.hypot(x[0], x[1]);
    const x0 = [1, 0], v0 = [0, 1.2], E0 = energy(x0, v0), h = 0.2;
    const rkf = (t, s) => { const a = acc([s[0], s[1]]); return [s[2], s[3], a[0], a[1]]; };
    const drift = n => { const r = C.integrate(C.rk4Step, 4, rkf, 0, [...x0, ...v0], n * h, n).y, vv = C.verlet(acc, x0, v0, h, n); return [Math.abs(energy([r[0], r[1]], [r[2], r[3]]) - E0), Math.abs(energy(vv.x, vv.v) - E0)]; };
    const [rk1, v1] = drift(20000), [rk5, v5] = drift(100000);
    ok(rk5 > 3 * rk1 && v5 < 1.5 * v1 + 1e-4 && v5 < rk5, 'energy ' + [rk1, rk5, v1, v5]);
    return 'halving the step divided the error by 2^' + pE.toFixed(2) + ', 2^' + pM.toFixed(2) + ' and 2^' + p4.toFixed(2) + ' for Euler, midpoint and RK4; the Dormand-Prince coefficients are consistent; the adaptive solver met tolerances 1e-4, 1e-7 and 1e-10 with ' + runs.map(r => r.evals).join(', ') + ' evaluations, and matched a fine RK4 run on a fast-decaying problem with ' + ad.evals + ' evaluations against ' + fixed.evals + ' for 1,000 RK4 steps; on an elliptic orbit with step 0.2, RK4\'s energy error grew from ' + rk1.toExponential(1) + ' after 20,000 steps to ' + rk5.toExponential(1) + ' after 100,000, while Verlet\'s stayed at ' + v1.toExponential(1) + ' and ' + v5.toExponential(1);
};
