// BEGIN core
// Prefix sums: P[i] = a[0] + ... + a[i-1], so the sum of a[l..r) is P[r] - P[l] in O(1) after O(n) work. The
// reverse, a difference array, turns "add v to a[l..r)" into two point updates, applied by one prefix-sum pass.
// Both extend to two dimensions by inclusion-exclusion over the four corners.
function prefixSums(a) { const P = new Array(a.length + 1); P[0] = 0; for (let i = 0; i < a.length; i++) P[i + 1] = P[i] + a[i]; return P; }
const rangeSum = (P, l, r) => P[r] - P[l];                      // sum of a[l..r)
function applyRangeAdds(n, updates) {                           // updates: [l, r, v] adds v to a[l..r); returns a
    const D = new Array(n + 1).fill(0);
    for (const [l, r, v] of updates) { D[l] += v; D[r] -= v; }
    const a = new Array(n); let s = 0;
    for (let i = 0; i < n; i++) { s += D[i]; a[i] = s; }
    return a;
}
function prefixSums2D(g) {                                      // S[i][j] = sum of g[0..i)[0..j)
    const h = g.length, w = h ? g[0].length : 0, S = Array.from({ length: h + 1 }, () => new Array(w + 1).fill(0));
    for (let i = 0; i < h; i++) for (let j = 0; j < w; j++) S[i + 1][j + 1] = g[i][j] + S[i][j + 1] + S[i + 1][j] - S[i][j];
    return S;
}
const rectSum = (S, r0, c0, r1, c1) => S[r1][c1] - S[r0][c1] - S[r1][c0] + S[r0][c0];   // rows r0..r1, cols c0..c1, half-open
// how many subarrays sum to exactly k: a[l..r) sums to k when P[r] - P[l] = k, so count earlier prefix sums equal
// to P[r] - k in a hash map as r moves right. O(n), and it works with negative numbers, unlike a sliding window.
function countSubarraysWithSum(a, k) {
    const seen = new Map([[0, 1]]); let p = 0, count = 0;
    for (const x of a) { p += x; count += seen.get(p - k) || 0; seen.set(p, (seen.get(p) || 0) + 1); }
    return count;
}
// sampling by weight: a uniform u in [0, total) falls in item i's interval [P[i], P[i+1]); binary search finds it
function sampleIndex(P, u) {
    let lo = 0, hi = P.length - 1;                              // find the last i with P[i] <= u
    while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (P[mid] <= u) lo = mid; else hi = mid; }
    return lo;
}
// END core
