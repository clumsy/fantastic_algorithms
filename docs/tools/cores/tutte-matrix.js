// BEGIN core
// Tutte's theorem: a graph has a perfect matching exactly when its Tutte matrix, the skew-
// symmetric matrix with T[u][v] = x_uv and T[v][u] = -x_uv for each edge and 0 elsewhere, has a
// nonzero determinant as a polynomial. Lovasz (1979): substitute random numbers modulo a large
// prime p; a nonzero polynomial stays nonzero with probability at least 1 - n/p. The rank of
// the random matrix is twice the size of a maximum matching, again with high probability.
// Gaussian elimination: O(n^3) with no augmenting paths or blossoms at all.
const P = 2147483647n;                            // the prime 2^31 - 1
function modpow(a, e) { let r = 1n; a %= P; for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * a % P; a = a * a % P; } return r; }

function tutteMatrix(n, edges, rand = Math.random) {
    const T = Array.from({ length: n }, () => new Array(n).fill(0n));
    for (const [u, v] of edges) { if (u === v) continue; const x = BigInt(1 + Math.floor(rand() * 2147483646)); T[u][v] = x; T[v][u] = (P - x) % P; }
    return T;
}

function rankModP(M) {                            // Gaussian elimination over integers mod P
    const A = M.map(r => r.slice()), n = A.length, m = n ? A[0].length : 0;
    let rank = 0;
    for (let c = 0; c < m && rank < n; c++) {
        let piv = -1; for (let r = rank; r < n; r++) if (A[r][c] !== 0n) { piv = r; break; }
        if (piv < 0) continue;
        [A[rank], A[piv]] = [A[piv], A[rank]];
        const inv = modpow(A[rank][c], P - 2n);
        for (let r = 0; r < n; r++) if (r !== rank && A[r][c] !== 0n) { const f = A[r][c] * inv % P; for (let k = c; k < m; k++) A[r][k] = ((A[r][k] - f * A[rank][k]) % P + P) % P; }
        rank++;
    }
    return rank;
}

function maxMatchingSize(n, edges, rand = Math.random) { return rankModP(tutteMatrix(n, edges, rand)) / 2; }
function hasPerfectMatching(n, edges, rand = Math.random) { return n % 2 === 0 && rankModP(tutteMatrix(n, edges, rand)) === n; }

// a matching itself, by self-reduction: drop each edge whose removal keeps the matching size
function findMaxMatching(n, edges, rand = Math.random) {
    const k = maxMatchingSize(n, edges, rand), keep = edges.slice();
    for (let i = keep.length - 1; i >= 0; i--) {
        const without = keep.slice(0, i).concat(keep.slice(i + 1));
        if (maxMatchingSize(n, without, rand) === k) keep.splice(i, 1);
    }
    return keep;                                  // what is left is a maximum matching
}
// END core
