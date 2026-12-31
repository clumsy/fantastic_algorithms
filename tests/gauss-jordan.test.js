'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) {
        const m = 1 + R(5), n = 1 + R(5), A = Array.from({ length: m }, () => Array.from({ length: n }, () => R(7) - 3));
        if (t % 3 === 0 && m > 1) A[m - 1] = A[0].map((v, j) => v + A[1 % m][j]);        // dependent rows
        const x0 = Array.from({ length: n }, () => R(7) - 3), b = A.map(row => row.reduce((s, v, j) => s + v * x0[j], 0));
        if (t % 5 === 0) b[R(m)] += 1;                // maybe inconsistent
        const r = C.gaussJordan(A, b);
        // rank by exact fraction-free elimination on integers
        const M = A.map(row => row.map(BigInt)); let rank = 0;
        for (let c = 0; c < n && rank < m; c++) { const p = M.findIndex((row, i) => i >= rank && row[c] !== 0n); if (p < 0) continue; [M[rank], M[p]] = [M[p], M[rank]]; for (let i = 0; i < m; i++) if (i !== rank && M[i][c] !== 0n) { const f = M[i][c], g = M[rank][c]; M[i] = M[i].map((v, j) => v * g - f * M[rank][j]); } rank++; }
        ok(r.rank === rank, 'rank ' + r.rank + ' vs ' + rank);
        if (r.status === 'none') {
            // inconsistent: b is not in the column space; check with the augmented rank
            const N = A.map((row, i) => row.concat([b[i]]).map(BigInt)); let rk = 0;
            for (let c = 0; c <= n && rk < m; c++) { const p = N.findIndex((row, i) => i >= rk && row[c] !== 0n); if (p < 0) continue; [N[rk], N[p]] = [N[p], N[rk]]; for (let i = 0; i < m; i++) if (i !== rk && N[i][c] !== 0n) { const f = N[i][c], g = N[rk][c]; N[i] = N[i].map((v, j) => v * g - f * N[rk][j]); } rk++; }
            ok(rk > rank, 'really inconsistent');
        } else {
            ok(A.every((row, i) => Math.abs(row.reduce((s, v, j) => s + v * r.x[j], 0) - b[i]) < 1e-7), 'solves the system');
            ok((r.status === 'unique') === (rank === n), 'unique iff full column rank');
        }
    }
    const A = [[2, 1, 1], [1, 3, 2], [1, 0, 0]], I = C.inverse(A);
    for (let i = 0; i < 3; i++) for (let j = 0; j < 3; j++) ok(Math.abs(A[i].reduce((s, v, k) => s + v * I[k][j], 0) - (i === j ? 1 : 0)) < 1e-9, 'inverse');
    ok(C.inverse([[1, 2], [2, 4]]) === null, 'singular');
    {
    // the post's receipts, and Dan's two
    const near = (x, y) => x.every((v, i) => Math.abs(v - y[i]) < 1e-9), cafe = C.gaussJordan([[1, 1, 1], [2, 1, 0], [1, 3, 2]], [9, 10, 19]);
    ok(cafe.status === 'unique' && near(cafe.x, [3, 4, 2]), 'three receipts');
    ok(C.gaussJordan([[1, 1], [2, 2]], [7, 15]).status === 'none' && !['none', 'unique'].includes(C.gaussJordan([[1, 1], [2, 2]], [7, 14]).status), 'too little and too much');
    }
};
