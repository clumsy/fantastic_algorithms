// BEGIN core
// Freivalds' check: is A * B = C? Compare A(Bx) with Cx for random 0/1 vectors x.
// Each round costs three matrix-vector products, O(n^2), and a wrong C
// survives a round with probability at most 1/2.
function matVec(M, x) {
    const out = new Array(M.length);
    for (let i = 0; i < M.length; i++) { const row = M[i]; let s = 0; for (let j = 0; j < x.length; j++) s += row[j] * x[j]; out[i] = s; }
    return out;
}

function matMul(A, B) {                        // the O(n^3) product, for comparison
    const n = A.length, m = B[0].length, p = B.length;
    return A.map(row => { const out = new Array(m).fill(0); for (let k = 0; k < p; k++) if (row[k]) for (let j = 0; j < m; j++) out[j] += row[k] * B[k][j]; return out; });
}

function freivalds(A, B, C, rounds = 20, stats = null) {
    const n = B[0].length;
    for (let r = 0; r < rounds; r++) {
        const x = Array.from({ length: n }, () => Math.random() < 0.5 ? 1 : 0);
        const left = matVec(A, matVec(B, x)), right = matVec(C, x);
        if (stats) stats.rounds++;
        for (let i = 0; i < left.length; i++) if (left[i] !== right[i]) return { equal: false, witness: x, row: i };
    }
    return { equal: true };                     // wrong with probability at most 2^-rounds
}
// END core
