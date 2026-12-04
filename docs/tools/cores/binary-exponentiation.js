// BEGIN core
// Binary exponentiation: x^n with O(log n) multiplications instead of n - 1, for any
// associative multiplication (numbers mod m, matrices, polynomials, permutations).
// Read n's bits from the lowest: square the base at every bit, and multiply it into
// the result where the bit is 1.
function power(x, n, mul, one, onStep = null) {   // n a non-negative integer or BigInt
    let result = one, base = x, k = BigInt(n), muls = 0, started = false;
    while (k > 0n) {
        const bit = k & 1n;
        if (bit) { if (started) { result = mul(result, base); muls++; } else { result = base; started = true; } }   // 1 * base needs no work
        if (onStep) onStep({ bit: Number(bit), base, result });
        k >>= 1n;
        if (k > 0n) { base = mul(base, base); muls++; }
    }
    return { value: result, muls };
}

function powMod(a, n, m) {                        // a^n mod m, BigInt
    a = BigInt(a); m = BigInt(m);
    return power(((a % m) + m) % m, n, (x, y) => x * y % m, 1n % m).value;
}

function matMul(A, B, m) {                        // square BigInt matrices, entries mod m (m = 0n: no modulus)
    const n = A.length, C = Array.from({ length: n }, () => new Array(n).fill(0n));
    for (let i = 0; i < n; i++) for (let k = 0; k < n; k++) if (A[i][k]) for (let j = 0; j < n; j++) C[i][j] += A[i][k] * B[k][j];
    if (m) for (const row of C) for (let j = 0; j < n; j++) row[j] %= m;
    return C;
}
function matPow(A, n, m = 0n) {
    const I = A.map((row, i) => row.map((_, j) => BigInt(i === j)));
    return power(A, n, (X, Y) => matMul(X, Y, m), I).value;
}

// [[1, 1], [1, 0]]^n = [[F(n+1), F(n)], [F(n), F(n-1)]]
function fibonacci(n, m = 0n) { return matPow([[1n, 1n], [1n, 0n]], n, BigInt(m))[0][1]; }

// walks of exactly n steps from u to v: the DP walks[t + 1][v] = sum over edges (w, v) of walks[t][w]
// is multiplication by the adjacency matrix, so n steps are its n-th power
function countWalks(adj, u, v, n, m = 0n) { return matPow(adj.map(r => r.map(BigInt)), n, BigInt(m))[u][v]; }
// END core
