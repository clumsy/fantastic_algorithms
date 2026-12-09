// BEGIN core
// Linear programming duality. Every linear program
//     maximise c.x  subject to  A x <= b, x >= 0                  (the primal)
// has a twin
//     minimise b.y  subject to  A^T y >= c, y >= 0                (the dual)
// with one dual variable per primal constraint. Weak duality: c.x <= y.A.x <= b.y for any feasible pair, so a
// feasible y is an upper bound on every feasible x. Strong duality: at the optimum the two values are equal, so a
// pair (x, y) with c.x = b.y is a certificate that both are optimal. The simplex method below is the one from the
// simplex post.
function simplex(A, b, c, { rule = 'bland', onStep = null, maxSteps = 10000 } = {}) {
    const m = A.length, n = c.length, X0 = n + m, N = n + m + 1, EPS = 1e-9;
    const T = A.map((row, i) => { const t = new Array(N + 1).fill(0); row.forEach((v, j) => t[j] = v); t[n + i] = 1; t[X0] = -1; t[N] = b[i]; return t; });
    const basis = A.map((_, i) => n + i);
    const point = () => { const x = new Array(n).fill(0); basis.forEach((v, i) => { if (v < n) x[v] = T[i][N]; }); return x; };
    const pivot = (Z, r, e) => {
        const p = T[r][e];
        for (let j = 0; j <= N; j++) T[r][j] /= p;
        for (const row of [...T, Z]) if (row !== T[r] && row[e] !== 0) { const f = row[e]; for (let j = 0; j <= N; j++) row[j] -= f * T[r][j]; }
        basis[r] = e;
    };
    let steps = 0;
    const run = (Z, cols, phase) => {                 // returns 'optimal', 'unbounded' or 'cycled'
        const seen = new Set([basis.join()]);
        for (;;) {
            let e = -1;
            for (let j = 0; j < cols; j++) if (Z[j] > EPS && (e < 0 || (rule === 'largest' && Z[j] > Z[e] + EPS))) { e = j; if (rule === 'bland') break; }
            if (e < 0) return 'optimal';
            let r = -1;
            for (let i = 0; i < m; i++) if (T[i][e] > EPS) {
                if (r < 0) { r = i; continue; }
                const d = T[i][N] / T[i][e] - T[r][N] / T[r][e];
                if (d < -EPS || (d <= EPS && basis[i] < basis[r])) r = i;
            }
            if (r < 0) return 'unbounded';
            const leave = basis[r];
            pivot(Z, r, e);
            if (onStep) onStep({ phase, enter: e, leave, x: point(), value: -Z[N], basis: basis.slice(), T: T.map(t => t.slice()), Z: Z.slice() });
            if (++steps > maxSteps) return 'cycled';
            const key = basis.join();
            if (seen.has(key)) return 'cycled';
            seen.add(key);
        }
    };
    let r0 = 0;
    for (let i = 1; i < m; i++) if (b[i] < b[r0]) r0 = i;
    if (m && b[r0] < -EPS) {                          // phase 1: maximise -x0
        const Z1 = new Array(N + 1).fill(0); Z1[X0] = -1;
        const leave = basis[r0];
        pivot(Z1, r0, X0);
        if (onStep) onStep({ phase: 1, enter: X0, leave, x: point(), value: -Z1[N], basis: basis.slice(), T: T.map(t => t.slice()), Z: Z1.slice() });
        const s = run(Z1, N, 1);
        if (s !== 'optimal') return { status: s, x: point(), value: NaN, steps };
        if (-Z1[N] < -EPS) return { status: 'infeasible', x: null, value: NaN, steps };
        const r = basis.indexOf(X0);                  // x0 = 0 but still basic: swap it out
        if (r >= 0) for (let j = 0; j < X0; j++) if (Math.abs(T[r][j]) > EPS) { pivot(Z1, r, j); break; }
    }
    const Z = new Array(N + 1).fill(0);               // phase 2: the real objective in the current basis
    c.forEach((v, j) => Z[j] = v);
    basis.forEach((v, i) => { const f = Z[v]; if (f) for (let j = 0; j <= N; j++) Z[j] -= f * T[i][j]; });
    const status = run(Z, X0, 2);
    return { status, x: point(), value: status === 'optimal' ? -Z[N] : status === 'unbounded' ? Infinity : NaN, steps };
}
function transpose(A) { return A.length ? A[0].map((_, j) => A.map(r => r[j])) : []; }
const dot = (u, v) => u.reduce((s, x, i) => s + x * v[i], 0);
// the dual as a maximisation the simplex code accepts: max -b.y s.t. -A^T y <= -c, y >= 0
function solveDual(A, b, c) {
    const r = simplex(transpose(A).map(row => row.map(v => -v)), c.map(v => -v), b.map(v => -v));
    return { status: r.status === 'optimal' ? 'optimal' : r.status === 'unbounded' ? 'unbounded' : r.status, y: r.x, value: -r.value };
}
function isPrimalFeasible(A, b, x, eps = 1e-7) { return x.every(v => v >= -eps) && A.every((row, i) => dot(row, x) <= b[i] + eps); }
function isDualFeasible(A, c, y, eps = 1e-7) { const At = transpose(A); return y.every(v => v >= -eps) && At.every((col, j) => dot(col, y) >= c[j] - eps); }
// complementary slackness: a primal constraint with slack has a zero price, and a primal variable that is
// positive has its dual constraint tight. Together with feasibility it is equivalent to optimality.
function complementarySlackness(A, b, c, x, y, eps = 1e-6) {
    const At = transpose(A);
    const rows = A.every((row, i) => Math.abs(y[i] * (b[i] - dot(row, x))) < eps);
    const cols = At.every((col, j) => Math.abs(x[j] * (dot(col, y) - c[j])) < eps);
    return rows && cols;
}
// a certificate check that needs no solver: feasible x and y with equal values prove both optimal
function certifies(A, b, c, x, y, eps = 1e-6) {
    return isPrimalFeasible(A, b, x) && isDualFeasible(A, c, y) && Math.abs(dot(c, x) - dot(b, y)) < eps * (1 + Math.abs(dot(c, x)));
}
// zero-sum games: the row player picks a mixed strategy p to maximise the worst-case payoff min_j (p.M)_j.
// Shift M to be positive, then max sum u s.t. M^T u <= 1 gives the value 1 / sum u and p = u / sum u; the
// column player's problem is exactly its dual, so both get the same value (von Neumann's minimax theorem).
function solveGame(M) {
    const shift = 1 - Math.min(...M.flat()), P = M.map(r => r.map(v => v + shift)), m = P.length, n = P[0].length;
    // column player: max sum v s.t. P v <= 1 (rows), so value = 1 / sum v; the row player's u is the dual
    const col = simplex(P, new Array(m).fill(1), new Array(n).fill(1));
    const row = solveDual(P, new Array(m).fill(1), new Array(n).fill(1));
    const sv = col.x.reduce((a, b) => a + b, 0), su = row.y.reduce((a, b) => a + b, 0);
    return { value: 1 / sv - shift, valueFromRow: 1 / su - shift, q: col.x.map(v => v / sv), p: row.y.map(v => v / su) };
}
// the assignment problem as a linear program: x[i][j] >= 0, every row and column sums to at most 1, maximise
// the total weight. Its optimum is always a permutation, and its dual prices u_i + v_j >= w_ij are the
// potentials of the Hungarian algorithm.
function assignmentLP(W) {
    const n = W.length, A = [], b = [];
    for (let i = 0; i < n; i++) { const r = new Array(n * n).fill(0); for (let j = 0; j < n; j++) r[i * n + j] = 1; A.push(r); b.push(1); }
    for (let j = 0; j < n; j++) { const r = new Array(n * n).fill(0); for (let i = 0; i < n; i++) r[i * n + j] = 1; A.push(r); b.push(1); }
    const c = W.flat(), p = simplex(A, b, c), d = solveDual(A, b, c);
    return { value: p.value, x: p.x, u: d.y.slice(0, n), v: d.y.slice(n), dualValue: d.value };
}
// END core
