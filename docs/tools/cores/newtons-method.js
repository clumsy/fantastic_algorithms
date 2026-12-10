// BEGIN core
// Newton's method: to solve f(x) = 0, replace f by its tangent line at the current guess and jump to where the
// tangent crosses zero, x <- x - f(x) / f'(x). Near a simple root the error is roughly squared each step, so the
// number of correct digits doubles; far from a root it can overshoot, cycle or diverge.
function newton(f, df, x0, maxIter = 50, tol = 1e-15) {
    const xs = [x0]; let x = x0;
    for (let k = 0; k < maxIter; k++) {
        const d = df(x); if (d === 0 || !isFinite(d)) return { x, xs, ok: false };
        const nx = x - f(x) / d; xs.push(nx);
        if (!isFinite(nx)) return { x: nx, xs, ok: false };
        if (Math.abs(nx - x) <= tol * Math.max(1, Math.abs(nx))) return { x: nx, xs, ok: true };
        x = nx;
    }
    return { x, xs, ok: false };
}
// Newton kept inside a bracket [a, b] where f changes sign: take the Newton step when it lands inside the bracket
// and shrinks it fast enough, otherwise bisect. Always converges, and as fast as Newton once close.
function safeNewton(f, df, a, b, maxIter = 200) {
    let fa = f(a), fb = f(b), steps = 0, bisections = 0;
    if (fa === 0) return { x: a, steps, bisections };
    if (fb === 0) return { x: b, steps, bisections };
    if ((fa < 0) === (fb < 0)) throw new Error('no sign change');
    if (fa > 0) { [a, b] = [b, a]; }               // now f(a) < 0 < f(b); a may be the larger end
    let x = (a + b) / 2, dxOld = Math.abs(b - a), dx = dxOld, fx = f(x), d = df(x);
    for (; steps < maxIter; steps++) {
        // bisect when the Newton step would leave the bracket, or is not shrinking at least half as fast as before
        if (((x - b) * d - fx) * ((x - a) * d - fx) > 0 || Math.abs(2 * fx) > Math.abs(dxOld * d)) {
            dxOld = dx; dx = (b - a) / 2; x = a + dx; bisections++;
        } else { dxOld = dx; dx = fx / d; x -= dx; }
        if (Math.abs(dx) <= 2 * Number.EPSILON * Math.max(1, Math.abs(x))) { steps++; break; }
        fx = f(x); d = df(x);
        if (fx === 0) { steps++; break; }
        if (fx < 0) a = x; else b = x;
    }
    return { x, steps, bisections };
}
function bisect(f, a, b) {                        // for comparison: one bit per step
    let fa = f(a), steps = 0;
    for (;;) { const m = a + (b - a) / 2; if (m === a || m === b) return { x: m, steps }; const fm = f(m); steps++; if (fm === 0) return { x: m, steps }; if ((fm < 0) === (fa < 0)) { a = m; fa = fm; } else b = m; }
}
// integer square root by Newton on BigInts: floor(sqrt(n)). Starting above the root the iterates fall
// monotonically, and the first one that stops falling is the answer.
function isqrt(n) {
    if (n < 0n) throw new Error('negative');
    if (n < 2n) return n;
    let x = 1n << (BigInt(n.toString(2).length + 1) >> 1n);      // 2^ceil(bits / 2) >= sqrt(n)
    for (;;) { const y = (x + n / x) >> 1n; if (y >= x) return x; x = y; }
}
// division without dividing: 1/d is the root of 1/x - d, and Newton's step x <- x (2 - d x) uses only
// multiplications. Scale d into [0.5, 1) first so the linear first guess 48/17 - 32/17 d has error <= 1/17.
function reciprocal(d) {
    if (d === 0 || !isFinite(d)) throw new Error('bad divisor');
    const s = Math.sign(d); d = Math.abs(d);
    let e = 0; while (d >= 1) { d /= 2; e++; } while (d < 0.5) { d *= 2; e--; }
    let x = 48 / 17 - 32 / 17 * d, steps = 0;
    for (; steps < 4; steps++) x = x * (2 - d * x);               // error 1/17, then about 2^-8, 2^-16, 2^-32, 2^-64
    return { value: s * x * Math.pow(2, -e), steps };
}
// Newton for a system F(x) = 0 in n unknowns: solve J(x) dx = -F(x) by Gaussian elimination and step.
function newtonSystem(F, J, x0, maxIter = 50, tol = 1e-13) {
    let x = x0.slice();
    for (let k = 1; k <= maxIter; k++) {
        const fx = F(x), A = J(x).map((r, i) => [...r, -fx[i]]), n = x.length;
        for (let c = 0; c < n; c++) {
            let p = c; for (let r = c + 1; r < n; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
            if (A[p][c] === 0) return { x, iters: k, ok: false };
            [A[c], A[p]] = [A[p], A[c]];
            for (let r = 0; r < n; r++) if (r !== c) { const m = A[r][c] / A[c][c]; for (let j = c; j <= n; j++) A[r][j] -= m * A[c][j]; }
        }
        const dx = A.map((r, i) => r[n] / r[i]); x = x.map((v, i) => v + dx[i]);
        if (Math.hypot(...dx) <= tol * Math.max(1, Math.hypot(...x))) return { x, iters: k, ok: true };
    }
    return { x, iters: maxIter, ok: false };
}
// the basins of z^3 = 1 in the complex plane: which cube root of unity Newton reaches from z, and how fast
const CUBE_ROOTS = [[1, 0], [-0.5, Math.sqrt(3) / 2], [-0.5, -Math.sqrt(3) / 2]];
function cubeBasin(re, im, maxIter = 60) {
    for (let k = 0; k < maxIter; k++) {
        for (let r = 0; r < 3; r++) if (Math.hypot(re - CUBE_ROOTS[r][0], im - CUBE_ROOTS[r][1]) < 1e-6) return { root: r, iters: k };
        const a2 = re * re - im * im, b2 = 2 * re * im, m = a2 * a2 + b2 * b2;              // z^2 and |z^2|^2
        if (m === 0) return { root: -1, iters: k };
        // z <- z - (z^3 - 1) / (3 z^2) = (2 z + 1 / z^2) / 3
        re = (2 * re + a2 / m) / 3; im = (2 * im - b2 / m) / 3;
    }
    return { root: -1, iters: maxIter };
}
// END core
