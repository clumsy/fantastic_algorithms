// BEGIN core
// Durand-Kerner (Weierstrass) iteration: all n roots of a polynomial at once. Keep n guesses z_1..z_n for a monic
// p(z) = prod (z - r_j); since p(z_i) = prod_j (z_i - r_j), dividing by prod_{j != i} (z_i - z_j) approximates
// z_i - r_i once the other guesses are near their roots:  z_i <- z_i - p(z_i) / prod_{j != i} (z_i - z_j).
// Complex numbers are [re, im].
const cadd = (a, b) => [a[0] + b[0], a[1] + b[1]];
const csub = (a, b) => [a[0] - b[0], a[1] - b[1]];
const cmul = (a, b) => [a[0] * b[0] - a[1] * b[1], a[0] * b[1] + a[1] * b[0]];
const cdiv = (a, b) => { const d = b[0] * b[0] + b[1] * b[1]; return [(a[0] * b[0] + a[1] * b[1]) / d, (a[1] * b[0] - a[0] * b[1]) / d]; };
const cabs = a => Math.hypot(a[0], a[1]);
// coefficients highest degree first, complex; Horner's rule
function horner(c, z) { let v = [0, 0]; for (const a of c) v = cadd(cmul(v, z), a); return v; }
function monic(c) { return c.map(a => cdiv(a, c[0])); }
function fromRoots(roots) {                   // the monic polynomial with these roots, highest degree first
    let c = [[1, 0]];
    for (const r of roots) { const nc = c.map(a => a.slice()).concat([[0, 0]]); for (let i = 1; i < nc.length; i++) nc[i] = csub(nc[i], cmul(r, c[i - 1])); c = nc; }
    return c;
}
// Fujiwara's bound: every root has |z| <= 2 max |a_i / a_0|^(1/i). Starting points go on a circle of that radius,
// at angles that avoid symmetry with the real axis (a common pitfall: real starts stay real for real polynomials).
function startPoints(c) {
    const n = c.length - 1, m = monic(c), rad = Math.max(1e-3, 2 * Math.max(0, ...m.slice(1).map((a, i) => cabs(a) ** (1 / (i + 1)))));
    return Array.from({ length: n }, (_, k) => { const t = 2 * Math.PI * k / n + 0.4; return [rad * Math.cos(t), rad * Math.sin(t)]; });
}
// a guess is done when |p(z)| is within rounding error of evaluating p at z: below about 4 n eps times the sum of
// |a_k| |z|^(n-k), the backward-error test. A guess takes one more step after passing it, then stops moving.
function roundingLevel(c, z) { const r = cabs(z); let s = 0; for (const a of c) s = s * r + cabs(a); return 4 * c.length * Number.EPSILON * s; }
function durandKerner(coeffs, { maxIter = 500, start = null, trace = false } = {}) {
    const c = monic(coeffs), n = c.length - 1;
    let z = (start || startPoints(c)).map(a => a.slice()), iters = 0;
    const done = new Uint8Array(n), history = trace ? [z.map(a => a.slice())] : null;
    for (; iters < maxIter && done.some(d => d < 2); iters++) {
        z = z.map((zi, i) => {                    // Jacobi style: all guesses move together
            if (done[i] > 1) return zi;
            const pz = horner(c, zi);
            if (cabs(pz) <= roundingLevel(c, zi) && ++done[i] > 1) return zi;   // one more step after reaching it
            let den = [1, 0]; for (let j = 0; j < n; j++) if (j !== i) den = cmul(den, csub(zi, z[j]));
            return csub(zi, cdiv(pz, den));
        });
        if (trace) history.push(z.map(a => a.slice()));
    }
    return { roots: z, iters, converged: done.every(d => d > 1), history };
}
// Aberth-Ehrlich: Newton's step corrected for the repulsion of the other guesses; cubic instead of quadratic
// convergence near simple roots. w = p/p'; z_i <- z_i - w / (1 - w sum_{j != i} 1/(z_i - z_j)).
function aberth(coeffs, { maxIter = 500, start = null } = {}) {
    const c = monic(coeffs), n = c.length - 1, d = c.slice(0, n).map((a, k) => [a[0] * (n - k), a[1] * (n - k)]);
    let z = (start || startPoints(c)).map(a => a.slice()), iters = 0;
    const done = new Uint8Array(n);
    for (; iters < maxIter && done.some(x => x < 2); iters++) {
        for (let i = 0; i < n; i++) {             // Gauss-Seidel style: use the newest guesses
            if (done[i] > 1) continue;
            const pz = horner(c, z[i]);
            if (cabs(pz) <= roundingLevel(c, z[i]) && ++done[i] > 1) continue;
            const w = cdiv(pz, horner(d, z[i]));
            let s = [0, 0]; for (let j = 0; j < n; j++) if (j !== i) s = cadd(s, cdiv([1, 0], csub(z[i], z[j])));
            const step = cdiv(w, csub([1, 0], cmul(w, s)));
            if (isFinite(step[0]) && isFinite(step[1])) z[i] = csub(z[i], step);
        }
    }
    return { roots: z, iters, converged: done.every(x => x > 1) };
}
// match found roots to true ones (greedy nearest), for tests and the demo: the largest error
function rootError(found, truth) {
    const left = truth.map(a => a.slice()); let worst = 0;
    for (const f of found) { let bi = 0; for (let i = 1; i < left.length; i++) if (cabs(csub(f, left[i])) < cabs(csub(f, left[bi]))) bi = i; worst = Math.max(worst, cabs(csub(f, left[bi]))); left.splice(bi, 1); }
    return worst;
}
// END core
