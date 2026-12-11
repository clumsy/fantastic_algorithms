// BEGIN core
// Johnson-Lindenstrauss: n points in any number of dimensions can be mapped to k = O(log n / eps^2) dimensions so
// that every pairwise distance changes by a factor within [1 - eps, 1 + eps]. A random linear map does it: multiply
// by a k x d matrix of independent N(0, 1/k) entries (or random signs), and each squared length becomes an average
// of k independent squares, which concentrates around the original.
function seeded(seed) { let s = seed >>> 0; return () => { s = (s + 0x6D2B79F5) >>> 0; let t = s; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function gaussian(rnd) { let u = 0; while (u === 0) u = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rnd()); }
// the k given by Dasgupta and Gupta's proof: k >= 4 ln n / (eps^2 / 2 - eps^3 / 3)
function jlDimension(n, eps) { return Math.ceil(4 * Math.log(n) / (eps * eps / 2 - eps ** 3 / 3)); }
// projection matrices as arrays of rows (Float64Array), scaled so E |A x|^2 = |x|^2
function gaussianMatrix(k, d, seed) { const rnd = seeded(seed), s = 1 / Math.sqrt(k); return Array.from({ length: k }, () => Float64Array.from({ length: d }, () => gaussian(rnd) * s)); }
// Achlioptas: entries sqrt(3/k) * (+1 with prob 1/6, 0 with prob 2/3, -1 with prob 1/6); two thirds of the work is skipped
function sparseMatrix(k, d, seed) {
    const rnd = seeded(seed), s = Math.sqrt(3 / k);
    return Array.from({ length: k }, () => { const idx = [], val = []; for (let j = 0; j < d; j++) { const u = rnd(); if (u < 1 / 6) { idx.push(j); val.push(s); } else if (u < 1 / 3) { idx.push(j); val.push(-s); } } return { idx: Int32Array.from(idx), val: Float64Array.from(val) }; });
}
function project(A, x) {
    return Float64Array.from(A, row => {
        let s = 0;
        if (row.idx) { for (let t = 0; t < row.idx.length; t++) s += row.val[t] * x[row.idx[t]]; }
        else for (let j = 0; j < x.length; j++) s += row[j] * x[j];
        return s;
    });
}
function dist(a, b) { let s = 0; for (let i = 0; i < a.length; i++) { const d = a[i] - b[i]; s += d * d; } return Math.sqrt(s); }
// ratios projected / original distance over all pairs, and the worst one
function distortion(X, Y) {
    const ratios = []; let lo = Infinity, hi = 0;
    for (let i = 0; i < X.length; i++) for (let j = i + 1; j < X.length; j++) { const r = dist(Y[i], Y[j]) / dist(X[i], X[j]); ratios.push(r); lo = Math.min(lo, r); hi = Math.max(hi, r); }
    return { ratios, lo, hi, eps: Math.max(1 - lo, hi - 1) };
}
// the share of points whose nearest neighbour, among the projected points, carries the same label
function nearestSameLabel(Y, labels) {
    let good = 0;
    Y.forEach((p, i) => { let b = -1, bd = Infinity; Y.forEach((q, j) => { if (j !== i) { const d = dist(p, q); if (d < bd) { bd = d; b = j; } } }); if (labels[b] === labels[i]) good++; });
    return good / Y.length;
}
// END core
