// BEGIN core
// Divide-and-conquer recurrences T(n) = a T(n / b) + f(n), with f(n) = n^d (log2 n)^k, and the master theorem.
// The recursion tree has level i with a^i subproblems of size n / b^i, costing a^i f(n / b^i) in all. Compare the
// leaves' total, n^(log_b a), with the root's f(n): whichever dominates sets the answer, and a tie adds a log.
function masterTheorem(a, b, d, k = 0) {
    const crit = Math.log(a) / Math.log(b), eps = 1e-9;
    const pw = (e, l, ll) => {                    // n^e log^l n (log log n if ll), as text
        const parts = [];
        if (Math.abs(e) >= eps) parts.push('n' + (Math.abs(e - 1) < eps ? '' : '^' + +e.toFixed(3)));
        if (l) parts.push('log' + (l === 1 ? '' : '^' + l) + ' n');
        if (ll) parts.push('log log n');
        return parts.length ? parts.join(' ') : '1';
    };
    if (d < crit - eps) return { kase: 1, crit, growth: [crit, 0], text: 'Θ(' + pw(crit, 0) + ')', why: 'the leaves dominate: the level costs grow geometrically towards the bottom' };
    if (Math.abs(d - crit) < eps) {
        if (k > -1) return { kase: 2, crit, growth: [crit, k + 1], text: 'Θ(' + pw(crit, k + 1) + ')', why: 'every level costs about the same, and there are log n levels' };
        if (k === -1) return { kase: 2, crit, growth: [crit, 0], loglog: true, text: 'Θ(' + pw(crit, 0, true) + ')', why: 'level costs shrink like 1/i, a harmonic series' };
        return { kase: 2, crit, growth: [crit, 0], text: 'Θ(' + pw(crit, 0) + ')', why: 'level costs shrink fast enough that the leaves dominate' };
    }
    return { kase: 3, crit, growth: [d, k], text: 'Θ(' + pw(d, k) + ')', why: 'the root dominates: the level costs shrink geometrically towards the bottom' };
}
// T exactly at n = b^m with T(1) = 1: returns the per-level costs of the recursion tree too
function evalRecurrence(a, b, d, k, m) {
    const f = n => Math.pow(n, d) * (n > 1 ? Math.pow(Math.log2(n), k) : (k > 0 ? 0 : 1));
    const levels = [], n = Math.pow(b, m);
    for (let i = 0; i < m; i++) levels.push(Math.pow(a, i) * f(n / Math.pow(b, i)));
    levels.push(Math.pow(a, m));                  // the leaves, T(1) = 1 each
    return { n, T: levels.reduce((x, y) => x + y, 0), levels };
}
function growthOf(g, n) { return Math.pow(n, g.growth[0]) * Math.pow(Math.log2(n), g.growth[1]) * (g.loglog ? Math.log2(Math.log2(n)) : 1); }
// a real divide and conquer, to count its work: merge sort's comparisons, and Karatsuba-style 3-way recursion
function mergeSortCount(a) {
    let c = 0;
    const sort = x => {
        if (x.length < 2) return x;
        const m = x.length >> 1, l = sort(x.slice(0, m)), r = sort(x.slice(m)), out = [];
        let i = 0, j = 0;
        while (i < l.length && j < r.length) { c++; out.push(l[i] <= r[j] ? l[i++] : r[j++]); }
        return out.concat(l.slice(i), r.slice(j));
    };
    const sorted = sort(a);
    return { sorted, comparisons: c };
}
function karatsubaCalls(n) { return n <= 1 ? 1 : 3 * karatsubaCalls(Math.ceil(n / 2)); }   // leaf multiplications
// substitution for T(n) = T(sqrt n) + 1 (van Emde Boas): with n = 2^(2^j) it is j + 1, which is log log n + 1
function sqrtRecurrence(n) { let t = 1; while (n > 2) { n = Math.sqrt(n); t++; } return t; }
// END core
