// BEGIN core
// Gauss-Jordan elimination with partial pivoting: reduce [A | b] to reduced row
// echelon form, then read off a solution, or detect that there is none or
// infinitely many. O(n^3). Also gives the rank, and the inverse of [A | I].
function gaussJordan(A, b, eps = 1e-9) {          // A: m x n array of rows, b: m values
    const m = A.length, n = A[0].length, M = A.map((row, i) => row.concat([b[i]]));
    const where = new Array(n).fill(-1);          // pivot row of each column
    let row = 0;
    for (let col = 0; col < n && row < m; col++) {
        let best = row;                            // partial pivoting: the largest entry in this column
        for (let i = row + 1; i < m; i++) if (Math.abs(M[i][col]) > Math.abs(M[best][col])) best = i;
        if (Math.abs(M[best][col]) < eps) continue;     // no pivot: a free variable
        [M[row], M[best]] = [M[best], M[row]];
        const p = M[row][col];
        for (let j = col; j <= n; j++) M[row][j] /= p;
        for (let i = 0; i < m; i++) if (i !== row && Math.abs(M[i][col]) > 0) {
            const f = M[i][col];
            for (let j = col; j <= n; j++) M[i][j] -= f * M[row][j];
        }
        where[col] = row++;
    }
    for (let i = row; i < m; i++) if (Math.abs(M[i][n]) > eps) return { status: 'none', rank: row };   // 0 = nonzero
    const x = where.map(r => r < 0 ? 0 : M[r][n]);  // free variables set to 0
    return { status: where.includes(-1) ? 'infinite' : 'unique', x, rank: row };
}

function inverse(A) {
    const n = A.length, cols = [];
    for (let k = 0; k < n; k++) {                  // one column of the inverse per right-hand side
        const e = new Array(n).fill(0); e[k] = 1;
        const r = gaussJordan(A, e);
        if (r.status !== 'unique') return null;
        cols.push(r.x);
    }
    return A.map((_, i) => cols.map(c => c[i]));
}
// END core
