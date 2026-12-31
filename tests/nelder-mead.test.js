'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // a convex quadratic in 2 to 8 dimensions: the minimum is found
    const runs = [];
    for (const n of [2, 4, 8]) {
        const A = Array.from({ length: n }, (_, i) => 1 + i), c = Array.from({ length: n }, (_, i) => i - 1), f = x => x.reduce((s, v, i) => s + A[i] * (v - c[i]) ** 2, 0);
        const r = C.nelderMead(f, new Array(n).fill(3), { tol: 1e-16 });
        ok(r.x.every((v, i) => Math.abs(v - c[i]) < 1e-4), 'quadratic ' + n + ' ' + r.x);
        runs.push([n, r.evals]);
    }
    // Rosenbrock's banana valley from the classic start (-1.2, 1)
    const R = C.nelderMead(C.rosenbrock, [-1.2, 1], { tol: 1e-16 });
    ok(Math.abs(R.x[0] - 1) < 1e-4 && Math.abs(R.x[1] - 1) < 1e-4, 'rosenbrock ' + R.x);
    // McKinnon's counterexample: start simplex (0, 0), (λ1, λ2), (1, 1) with λ = (1 ± √33)/8
    const l1 = (1 + Math.sqrt(33)) / 8, l2 = (1 - Math.sqrt(33)) / 8;
    const tr = [], M = C.nelderMead(C.mckinnon, [0, 0], { simplex: [[0, 0], [l1, l2], [1, 1]], maxIter: 200, trace: tr }), best = M.x, last = tr[tr.length - 1];
    const diam = Math.max(...last.flatMap(a => last.map(b => Math.hypot(a[0] - b[0], a[1] - b[1]))));
    ok(Math.hypot(best[0], best[1]) < 1e-3 && diam < 1e-4 && C.mckinnon([0, -0.5]) < C.mckinnon(best) - 0.2, 'McKinnon: stuck at the origin ' + best);
    {
    // the post's three friends: the first three steps for a round valley at (4, 2)
    const hill = p => (p[0] - 4) ** 2 + (p[1] - 2) ** 2, seen = []; C.nelderMead(hill, [0, 0], { trace: seen, simplex: [[0, 0], [1, 0], [0, 1]] });
    ok(seen.slice(1, 4).map(s => s[0].join('/') + ' ' + hill(s[0]).toFixed(1)).join() === '1.5/1.5 6.5,3.75/0.25 3.1,4.25/1.75 0.1', 'three friends ' + JSON.stringify(seen.slice(0, 4)));
    }
    return 'Nelder-Mead found the minimum of convex quadratics in ' + runs.map(([n, e]) => n + ' dimensions with ' + e + ' evaluations').join(', ') + '; Rosenbrock\'s valley from (-1.2, 1) took ' + R.evals + ' evaluations; from McKinnon\'s starting simplex its simplex shrank to width ' + diam.toExponential(0) + ' around the origin, which is not a minimum: f there is ' + C.mckinnon(best).toFixed(4) + ' against ' + C.mckinnon([0, -0.5]) + ' at (0, -0.5)';
};
