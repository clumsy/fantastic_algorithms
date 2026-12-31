'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rnd = () => Math.random() * 2 - 1;
    // random polynomials with known simple roots: both methods recover them
    let dkIt = 0, abIt = 0, polys = 0, worst = 0;
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(20), roots = Array.from({ length: n }, () => [rnd() * 3, rnd() * 3]), c = C.fromRoots(roots);
        const a = C.durandKerner(c), b = C.aberth(c);
        const ea = C.rootError(a.roots, roots), eb = C.rootError(b.roots, roots);
        ok(ea < 1e-6 && eb < 1e-6, 'roots ' + n + ' ' + ea + ' ' + eb);
        worst = Math.max(worst, ea, eb); dkIt += a.iters; abIt += b.iters; polys++;
    }
    // z^n = 1: the roots of unity
    for (const n of [2, 3, 8, 17, 64]) { const c = [[1, 0], ...Array(n - 1).fill([0, 0]), [-1, 0]], r = C.durandKerner(c); ok(C.rootError(r.roots, Array.from({ length: n }, (_, k) => [Math.cos(2 * Math.PI * k / n), Math.sin(2 * Math.PI * k / n)])) < 1e-9, 'unity ' + n); }
    // real polynomial with complex roots: x^2 + 1 from real starting points stays real, from the circle it works
    const stuck = C.durandKerner([[1, 0], [0, 0], [1, 0]], { start: [[1, 0], [-3, 0]], maxIter: 200 });
    ok(stuck.roots.every(z => isFinite(z[0]) && z[1] === 0), 'real starts stay on the real line ' + JSON.stringify(stuck.roots));
    ok(C.rootError(C.durandKerner([[1, 0], [0, 0], [1, 0]]).roots, [[0, 1], [0, -1]]) < 1e-12, '+-i from the circle');
    // a double root: convergence slows to linear and only about half the digits are right
    const dbl = C.durandKerner(C.fromRoots([[1, 0], [1, 0], [-2, 0], [0, 3]])), dblErr = C.rootError(dbl.roots, [[1, 0], [1, 0], [-2, 0], [0, 3]]);
    ok(dblErr < 1e-5 && dblErr > 1e-12, 'double root accuracy ' + dblErr);
    const simple = C.durandKerner(C.fromRoots([[1, 0], [1.5, 0], [-2, 0], [0, 3]]));
    ok(dbl.iters > simple.iters, 'double root is slower ' + dbl.iters + ' ' + simple.iters);
    // Wilkinson's polynomial (x - 1)(x - 2)...(x - 20): its coefficients reach 1.4e19, beyond the 2^53 that doubles
    // hold exactly, so the stored polynomial is already slightly wrong, and that moves the middle roots a lot
    const W = Array.from({ length: 20 }, (_, k) => [k + 1, 0]), cw = C.fromRoots(W), w = C.aberth(cw, { maxIter: 2000 });
    const ws = w.roots.slice().sort((p, q) => p[0] - q[0]), small = Math.max(...ws.slice(0, 6).map((z, k) => C.cabs(C.csub(z, [k + 1, 0])))), wErr = C.rootError(w.roots, W);
    ok(w.converged && small < 1e-4 && wErr > 0.01 && wErr < 2, 'Wilkinson ' + small + ' ' + wErr);
    const pert = cw.map(p => p.slice()); pert[1][0] -= 2 ** -23;
    const wp = C.aberth(pert, { maxIter: 2000 }), maxIm = Math.max(...wp.roots.map(z => Math.abs(z[1])));
    ok(maxIm > 1, 'perturbed Wilkinson has complex roots ' + maxIm);
    // the trace starts on the Fujiwara circle and ends at the roots
    const tr = C.durandKerner(C.fromRoots([[1, 1], [-1, 0.5], [0.2, -1.3]]), { trace: true });
    ok(tr.history.length === tr.iters + 1, 'history');
    {
    // the post's two guests: x^2 - 3x + 2 from 0 and 4
    let g = [0, 4]; const p2 = x => x * x - 3 * x + 2, way = []; for (let k = 0; k < 4; k++) { g = g.map((x, i) => x - p2(x) / (x - g[1 - i])); way.push(g.map(x => +x.toFixed(5)).join(' ')); }
    ok(way.join() === '0.5 2.5,0.875 2.125,0.9875 2.0125,0.99985 2.00015' && 0 - p2(0) / (0 - 2) === 1, 'two guests ' + way);
    }
    return 'Durand-Kerner and Aberth found the roots of ' + polys + ' random polynomials of degree 1 to 20 (worst error ' + worst.toExponential(1) + ') in ' + (dkIt / polys).toFixed(1) + ' and ' + (abIt / polys).toFixed(1) + ' iterations on average; z^n = 1 up to n = 64; real starting points stayed real on x^2 + 1; a double root came out with error ' + dblErr.toExponential(1) + ' after ' + dbl.iters + ' iterations, against ' + simple.iters + ' for simple roots; Wilkinson\'s roots 1 to 6 came out within ' + small.toExponential(0) + ' but the middle ones were off by up to ' + wErr.toFixed(2) + ' because its coefficients do not fit in doubles, and a 2^-23 change in one coefficient gave imaginary parts up to ' + maxIm.toFixed(2);
};
