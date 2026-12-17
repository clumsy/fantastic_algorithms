// BEGIN core
// Split conformal prediction: fit any model on one part of the data, score how wrong it is on a calibration part,
// and widen every prediction by the k-th smallest score, k = ceil((n + 1)(1 - alpha)). If the new point and the
// n calibration points are exchangeable, its score is equally likely to rank anywhere among the n + 1, so the
// interval covers it with probability at least 1 - alpha, whatever the model and the distribution.
function solve(A, b) {                             // Gaussian elimination with partial pivoting
    const n = b.length, M = A.map((r, i) => [...r, b[i]]);
    for (let c = 0; c < n; c++) {
        let p = c; for (let r = c + 1; r < n; r++) if (Math.abs(M[r][c]) > Math.abs(M[p][c])) p = r;
        [M[c], M[p]] = [M[p], M[c]];
        for (let r = 0; r < n; r++) if (r !== c && M[c][c] !== 0) { const f = M[r][c] / M[c][c]; for (let k = c; k <= n; k++) M[r][k] -= f * M[c][k]; }
    }
    return M.map((r, i) => r[n] / (r[i] || 1));
}
function fitPoly(xs, ys, deg) {                    // least squares, x in [0, 1]; a tiny ridge keeps it solvable
    const m = deg + 1, A = Array.from({ length: m }, () => new Array(m).fill(0)), b = new Array(m).fill(0);
    xs.forEach((x, i) => { const p = []; for (let j = 0; j < m; j++) p.push(x ** j); for (let r = 0; r < m; r++) { b[r] += p[r] * ys[i]; for (let c = 0; c < m; c++) A[r][c] += p[r] * p[c]; } });
    for (let r = 0; r < m; r++) A[r][r] += 1e-9;
    return solve(A, b);
}
function evalPoly(c, x) { let y = 0; for (let j = c.length - 1; j >= 0; j--) y = y * x + c[j]; return y; }
function conformalQuantile(scores, alpha) {        // the k-th smallest score, or Infinity when k > n
    const n = scores.length, k = Math.ceil((n + 1) * (1 - alpha));
    return k > n ? Infinity : scores.slice().sort((a, b) => a - b)[k - 1];
}
function splitConformal(train, calib, alpha, deg) { // train, calib: [[x, y]]; returns the model and the half-width
    const coef = fitPoly(train.map(p => p[0]), train.map(p => p[1]), deg);
    const scores = calib.map(([x, y]) => Math.abs(y - evalPoly(coef, x)));
    return { coef, scores, q: conformalQuantile(scores, alpha) };
}
function makeData(n, kind, random = Math.random) { // x in [0, 1]; noise that grows with x, or heavy-tailed
    const gauss = () => Math.sqrt(-2 * Math.log(1 - random())) * Math.cos(2 * Math.PI * random());
    return Array.from({ length: n }, () => {
        const x = random();
        const f = kind === 'line' ? 1 + 2 * x : Math.sin(2 * Math.PI * x) + 0.5 * x;
        const e = kind === 'heavy' ? 0.15 * Math.tan(Math.PI * (random() - 0.5)) : (0.1 + 0.4 * x) * gauss();
        return [x, f + e];
    });
}
// END core
