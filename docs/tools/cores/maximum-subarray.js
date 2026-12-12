// BEGIN core
// Maximum subarray sum. Kadane's scan keeps the best sum of a subarray ending at the current position: either
// the current element alone or the current element added to the best run ending just before. One pass, O(n).
// Grenander's 2D problem, the best sum of a rectangle in a matrix, reduces to n(n + 1)/2 one-dimensional scans.
// Kadane's scan, returning the best sum and its range [lo, hi); an empty subarray is not allowed
function maxSubarray(a) {
    let best = -Infinity, lo = 0, hi = 0, run = 0, start = 0;
    for (let i = 0; i < a.length; i++) {
        if (run <= 0) { run = a[i]; start = i; } else run += a[i];
        if (run > best) { best = run; lo = start; hi = i + 1; }
    }
    return { sum: best, lo, hi };
}
// the divide and conquer of Bentley's column (1984), O(n log n): the best subarray is in the left half, the
// right half, or crosses the middle, and the crossing one is the best suffix of the left plus the best prefix
// of the right
function maxSubarrayDC(a, lo = 0, hi = a.length) {
    if (hi - lo === 1) return a[lo];
    const mid = (lo + hi) >> 1;
    let s = 0, left = -Infinity, right = -Infinity;
    for (let i = mid - 1; i >= lo; i--) { s += a[i]; left = Math.max(left, s); }
    s = 0; for (let i = mid; i < hi; i++) { s += a[i]; right = Math.max(right, s); }
    return Math.max(maxSubarrayDC(a, lo, mid), maxSubarrayDC(a, mid, hi), left + right);
}
// on a circle the best run either does not wrap, or wraps, and then it is everything except the worst
// non-wrapping run (unless that run is the whole array, which would leave the run empty)
function maxCircular(a) {
    const best = maxSubarray(a).sum, worst = -maxSubarray(a.map(x => -x)).sum, total = a.reduce((s, x) => s + x, 0);
    return best < 0 ? best : Math.max(best, total - worst);
}
// the best run of length at least L: a prefix sum minus the smallest prefix sum at least L earlier
function maxSubarrayMinLength(a, L) {
    const P = [0]; for (const x of a) P.push(P[P.length - 1] + x);
    let best = -Infinity, low = Infinity;
    for (let r = L; r <= a.length; r++) { low = Math.min(low, P[r - L]); best = Math.max(best, P[r] - low); }
    return best;
}
// the best rectangle in an n x m matrix in O(n^2 m): fix the top and bottom rows, sum the columns between
// them, and run Kadane's scan on those column sums
function maxSubmatrix(M) {
    const n = M.length, m = M[0].length;
    let best = { sum: -Infinity };
    for (let top = 0; top < n; top++) {
        const col = new Array(m).fill(0);
        for (let bot = top; bot < n; bot++) {
            for (let j = 0; j < m; j++) col[j] += M[bot][j];
            const r = maxSubarray(col);
            if (r.sum > best.sum) best = { sum: r.sum, top, bottom: bot + 1, left: r.lo, right: r.hi };
        }
    }
    return best;
}
// END core
