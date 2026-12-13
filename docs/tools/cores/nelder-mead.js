// BEGIN core
// The Nelder-Mead method (1965): minimise a function of n variables without derivatives, by moving a simplex of n + 1
// points. Each step replaces the worst point by its reflection through the centre of the others, stretched further if
// that went well (expansion) or pulled back if not (contraction); if nothing helps, the whole simplex shrinks towards
// the best point. Standard coefficients: reflection 1, expansion 2, contraction 1/2, shrink 1/2.
function nelderMead(f, x0, { step = 1, tol = 1e-10, maxIter = 10000, trace = null, simplex = null } = {}) {
    const n = x0.length;
    // the starting simplex: x0 and x0 plus step along each axis, unless one is given
    let S = (simplex || [x0.slice(), ...x0.map((_, i) => x0.map((v, j) => i === j ? v + step : v))]).map(x => ({ x: x.slice(), f: f(x) }));
    let evals = n + 1, it = 0;
    const lerp = (a, b, t) => a.map((v, i) => v + t * (b[i] - v));        // a + t (b - a)
    for (; it < maxIter; it++) {
        S.sort((a, b) => a.f - b.f);
        if (trace) trace.push(S.map(p => p.x.slice()));
        // stop when the values and the points of the simplex have all come together
        if (S[n].f - S[0].f <= tol * (1 + Math.abs(S[0].f)) && S.every(p => p.x.every((v, i) => Math.abs(v - S[0].x[i]) <= Math.sqrt(tol) * (1 + Math.abs(v))))) break;
        const c = S[0].x.map((_, i) => S.slice(0, n).reduce((s, p) => s + p.x[i], 0) / n), worst = S[n];
        const xr = lerp(c, worst.x, -1), fr = f(xr); evals++;
        if (fr < S[0].f) {                                                    // better than the best: try going further
            const xe = lerp(c, worst.x, -2), fe = f(xe); evals++;
            S[n] = fe < fr ? { x: xe, f: fe, op: 'expand' } : { x: xr, f: fr, op: 'reflect' };
        } else if (fr < S[n - 1].f) S[n] = { x: xr, f: fr, op: 'reflect' };
        else {
            const outside = fr < worst.f, xc = outside ? lerp(c, xr, 0.5) : lerp(c, worst.x, 0.5), fc = f(xc); evals++;
            if (fc < (outside ? fr : worst.f)) S[n] = { x: xc, f: fc, op: 'contract' };
            else { for (let i = 1; i <= n; i++) { const x = lerp(S[0].x, S[i].x, 0.5); S[i] = { x, f: f(x), op: 'shrink' }; } evals += n; }
        }
    }
    S.sort((a, b) => a.f - b.f);
    return { x: S[0].x, f: S[0].f, evals, iterations: it };
}
const rosenbrock = x => { let s = 0; for (let i = 0; i + 1 < x.length; i++) s += 100 * (x[i + 1] - x[i] * x[i]) ** 2 + (1 - x[i]) ** 2; return s; };
// McKinnon's function (1998): with his starting simplex, Nelder-Mead contracts inside again and again and converges to
// (0, 0), which is not a minimum (the gradient there is not zero), while the minimum is at (0, -0.5)
function mckinnon(x, tau = 2, theta = 6, phi = 60) { return (x[0] <= 0 ? theta * phi * Math.abs(x[0]) ** tau : theta * x[0] ** tau) + x[1] + x[1] * x[1]; }
// END core
