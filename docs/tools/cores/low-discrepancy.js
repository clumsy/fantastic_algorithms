// BEGIN core
// Low-discrepancy sequences: points in the unit square (or cube) that fill it more evenly
// than random ones, so averages over them converge faster - quasi-Monte Carlo.
// van der Corput: write i in base b and mirror its digits behind the point.
function radicalInverse(i, b) {
    let x = 0, f = 1 / b;
    while (i > 0) { x += (i % b) * f; i = Math.floor(i / b); f /= b; }
    return x;
}

const PRIMES = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29];
function halton(i, dims) {                        // the i-th point: one prime base per coordinate
    return Array.from({ length: dims }, (_, d) => radicalInverse(i, PRIMES[d]));
}

// Roberts' R2 sequence: additive steps by powers of the plastic number's inverse
const PLASTIC = 1.324717957244746;                // the real root of x^3 = x + 1
function r2(i) { return [(0.5 + i / PLASTIC) % 1, (0.5 + i / (PLASTIC * PLASTIC)) % 1]; }

// the average of f over n points, as an estimate of its integral over the unit square
function estimate(f, n, kind, rand = Math.random) {
    let s = 0;
    for (let i = 0; i < n; i++) {
        const p = kind === 'random' ? [rand(), rand()] : kind === 'r2' ? r2(i) : halton(i + 1, 2);
        s += f(p[0], p[1]);
    }
    return s / n;
}

// the star discrepancy, by brute force over boxes [0, x) x [0, y) with corners at point coordinates:
// the largest gap between a box's area and the share of points inside it
function starDiscrepancy(P) {
    const xs = [...new Set(P.map(p => p[0]).concat([1]))], ys = [...new Set(P.map(p => p[1]).concat([1]))], n = P.length;
    let d = 0;
    for (const x of xs) for (const y of ys) {
        let open = 0, closed = 0;
        for (const [a, b] of P) { if (a < x && b < y) open++; if (a <= x && b <= y) closed++; }
        d = Math.max(d, x * y - open / n, closed / n - x * y);
    }
    return d;
}
// END core
