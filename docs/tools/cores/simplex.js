// BEGIN core
// The simplex method: maximise c.x subject to Ax <= b and x >= 0, walking from vertex to
// vertex of the feasible polytope along edges that improve the objective. A dense tableau
// with one slack per row; when some b is negative, phase 1 first finds a feasible vertex
// with an artificial variable x0. Bland's rule (the lowest-numbered improving column, ties
// in the ratio test to the lowest-numbered basic variable) cannot cycle; the largest
// coefficient rule is there to show that it can.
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
// END core
