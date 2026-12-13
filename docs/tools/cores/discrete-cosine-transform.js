// BEGIN core
// The discrete cosine transform (DCT-II, Ahmed, Natarajan and Rao, 1974): X_k = sum x_j cos(pi k (2j + 1) / 2N), the
// coefficients of a signal in a basis of cosines that are symmetric at both ends. Where the Fourier transform treats
// the signal as periodic and sees a jump at the edges, the DCT sees its mirror image, which is smooth, so the energy of
// smooth signals collects in a few low coefficients: JPEG, MP3 and video codecs quantise exactly those.
// Orthonormal scaling: the transform is a rotation, and DCT-III with the same scaling is its inverse.
function dctNaive(x) {
    const N = x.length;
    return Array.from({ length: N }, (_, k) => { let s = 0; for (let j = 0; j < N; j++) s += x[j] * Math.cos(Math.PI * k * (2 * j + 1) / (2 * N)); return s * Math.sqrt((k ? 2 : 1) / N); });
}
function idctNaive(X) {
    const N = X.length;
    return Array.from({ length: N }, (_, j) => { let s = 0; for (let k = 0; k < N; k++) s += X[k] * Math.sqrt((k ? 2 : 1) / N) * Math.cos(Math.PI * k * (2 * j + 1) / (2 * N)); return s; });
}
// a radix-2 complex FFT, in place on arrays of real and imaginary parts
function fft(re, im, invert = false) {
    const n = re.length;
    for (let i = 1, j = 0; i < n; i++) { let bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit; if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; } }
    for (let len = 2; len <= n; len <<= 1) {
        const a = 2 * Math.PI / len * (invert ? 1 : -1), wr = Math.cos(a), wi = Math.sin(a);
        for (let i = 0; i < n; i += len) {
            let cr = 1, ci = 0;
            for (let k = 0; k < len / 2; k++) {
                const ur = re[i + k], ui = im[i + k], vr = re[i + k + len / 2] * cr - im[i + k + len / 2] * ci, vi = re[i + k + len / 2] * ci + im[i + k + len / 2] * cr;
                re[i + k] = ur + vr; im[i + k] = ui + vi; re[i + k + len / 2] = ur - vr; im[i + k + len / 2] = ui - vi;
                const t = cr * wr - ci * wi; ci = cr * wi + ci * wr; cr = t;
            }
        }
    }
    if (invert) for (let i = 0; i < n; i++) { re[i] /= n; im[i] /= n; }
}
// the DCT in O(N log N) with one complex FFT of the same length (Makhoul, 1980): reorder x as its even-indexed entries
// followed by its odd ones reversed, transform, and rotate each output by e^(-i pi k / 2N)
function dct(x) {
    const N = x.length, re = new Array(N), im = new Array(N).fill(0);
    for (let j = 0; j < N / 2; j++) { re[j] = x[2 * j]; re[N - 1 - j] = x[2 * j + 1]; }
    fft(re, im);
    return re.map((r, k) => { const a = -Math.PI * k / (2 * N); return (r * Math.cos(a) - im[k] * Math.sin(a)) * Math.sqrt((k ? 2 : 1) / N); });
}
function idct(X) {
    const N = X.length, re = new Array(N), im = new Array(N);
    for (let k = 0; k < N; k++) { const s = X[k] / Math.sqrt((k ? 2 : 1) / N), a = Math.PI * k / (2 * N); re[k] = s * Math.cos(a); im[k] = s * Math.sin(a); }
    re[0] /= 2; im[0] /= 2;                                // the k = 0 term is counted once
    fft(re, im, true);                                     // the reordered signal, scaled by 1/2
    const y = new Array(N);
    for (let j = 0; j < N / 2; j++) { y[2 * j] = re[j] * 2; y[2 * j + 1] = re[N - 1 - j] * 2; }
    return y;
}
// two dimensions, on an 8 x 8 block: rows, then columns
function dct2(B, f = dctNaive) { const r = B.map(row => f(row)), n = B.length; const out = B.map(() => new Array(n)); for (let c = 0; c < n; c++) { const col = f(r.map(row => row[c])); for (let i = 0; i < n; i++) out[i][c] = col[i]; } return out; }
function idct2(B) { return dct2(B, idctNaive); }
// JPEG's luminance quantisation table (ITU-T T.81, Annex K), scaled by a quality factor as in the IJG library
const JPEG_Q = [16, 11, 10, 16, 24, 40, 51, 61, 12, 12, 14, 19, 26, 58, 60, 55, 14, 13, 16, 24, 40, 57, 69, 56, 14, 17, 22, 29, 51, 87, 80, 62, 18, 22, 37, 56, 68, 109, 103, 77, 24, 35, 55, 64, 81, 104, 113, 92, 49, 64, 78, 87, 103, 121, 120, 101, 72, 92, 95, 98, 112, 100, 103, 99];
function quantTable(quality) { const s = quality < 50 ? 5000 / quality : 200 - 2 * quality; return JPEG_Q.map(q => Math.max(1, Math.min(255, Math.floor((q * s + 50) / 100)))); }
// compress an image (rows of 0..255 values, sides a multiple of 8) block by block; returns the decoded image and the
// number of coefficients that survived quantisation
function jpegLike(img, quality) {
    const Q = quantTable(quality), H = img.length, W = img[0].length, out = img.map(r => r.slice());
    let kept = 0;
    for (let by = 0; by < H; by += 8) for (let bx = 0; bx < W; bx += 8) {
        const B = Array.from({ length: 8 }, (_, i) => Array.from({ length: 8 }, (_, j) => img[by + i][bx + j] - 128));
        const D = dct2(B).map((row, i) => row.map((v, j) => { const q = Math.round(v / Q[8 * i + j]); if (q) kept++; return q * Q[8 * i + j]; }));
        idct2(D).forEach((row, i) => row.forEach((v, j) => { out[by + i][bx + j] = Math.max(0, Math.min(255, Math.round(v + 128))); }));
    }
    return { img: out, kept, total: H * W };
}
// the share of energy (sum of squares) in the k largest-magnitude coefficients
function energyInTop(coeffs, k) { const sq = coeffs.map(c => c * c).sort((a, b) => b - a), tot = sq.reduce((a, b) => a + b, 0); return sq.slice(0, k).reduce((a, b) => a + b, 0) / tot; }
// END core
