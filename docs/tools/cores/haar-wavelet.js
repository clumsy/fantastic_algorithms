// BEGIN core
// The Haar wavelet transform (Haar, 1910): replace each pair of samples by its scaled sum and difference, then repeat on
// the sums. After log2 N rounds the signal is one overall average plus differences at every scale and position. A
// difference is nonzero only where the signal changes, so a piecewise-constant signal with a few jumps needs only a few
// coefficients per jump; and the whole transform takes N additions in all, less than an FFT.
// Orthonormal: sums and differences are divided by sqrt(2), so the transform is a rotation.
const S2 = Math.SQRT1_2;
// in place on a copy; levels rounds (all of them by default). Layout: [average, coarsest difference, ..., finest differences]
function haar(x, levels = Math.log2(x.length)) {
    const a = x.slice(), tmp = new Array(x.length);
    for (let n = x.length, l = 0; n > 1 && l < levels; n >>= 1, l++) {
        for (let i = 0; i < n / 2; i++) { tmp[i] = (a[2 * i] + a[2 * i + 1]) * S2; tmp[n / 2 + i] = (a[2 * i] - a[2 * i + 1]) * S2; }
        for (let i = 0; i < n; i++) a[i] = tmp[i];
    }
    return a;
}
function ihaar(c, levels = Math.log2(c.length)) {
    const a = c.slice(), tmp = new Array(c.length);
    let n = c.length >> (levels - 1);
    for (; n <= c.length; n <<= 1) {
        for (let i = 0; i < n / 2; i++) { tmp[2 * i] = (a[i] + a[n / 2 + i]) * S2; tmp[2 * i + 1] = (a[i] - a[n / 2 + i]) * S2; }
        for (let i = 0; i < n; i++) a[i] = tmp[i];
    }
    return a;
}
// the k-term approximation: keep the k coefficients of largest magnitude, zero the rest, transform back
function keepLargest(c, k) { const idx = c.map((v, i) => i).sort((i, j) => Math.abs(c[j]) - Math.abs(c[i])), out = new Array(c.length).fill(0); idx.slice(0, k).forEach(i => out[i] = c[i]); return out; }
// denoising (Donoho and Johnstone, 1994): zero every detail coefficient below t = sigma sqrt(2 ln N), the largest a
// pure-noise coefficient is likely to reach; coefficients of real jumps are much larger and survive. This is the "hard"
// threshold; the "soft" one also shrinks the survivors by t, which is smoother but biased
function denoise(x, sigma, soft = false) {
    const c = haar(x), t = sigma * Math.sqrt(2 * Math.log(x.length));
    for (let i = 1; i < c.length; i++) c[i] = Math.abs(c[i]) < t ? 0 : soft ? c[i] - Math.sign(c[i]) * t : c[i];
    return ihaar(c);
}
// two dimensions, the standard decomposition: one level of rows and columns, then recurse on the top-left quarter
function haar2(img) {
    const n = img.length, a = img.map(r => r.slice());
    for (let m = n; m > 1; m >>= 1) {
        for (let i = 0; i < m; i++) { const r = haar(a[i].slice(0, m), 1); for (let j = 0; j < m; j++) a[i][j] = r[j]; }
        for (let j = 0; j < m; j++) { const col = haar(a.slice(0, m).map(r => r[j]), 1); for (let i = 0; i < m; i++) a[i][j] = col[i]; }
    }
    return a;
}
function ihaar2(c) {
    const n = c.length, a = c.map(r => r.slice());
    for (let m = 2; m <= n; m <<= 1) {
        for (let j = 0; j < m; j++) { const col = ihaar(a.slice(0, m).map(r => r[j]), 1); for (let i = 0; i < m; i++) a[i][j] = col[i]; }
        for (let i = 0; i < m; i++) { const r = ihaar(a[i].slice(0, m), 1); for (let j = 0; j < m; j++) a[i][j] = r[j]; }
    }
    return a;
}
// END core
