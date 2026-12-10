// BEGIN core
// The fast Fourier transform (Cooley-Tukey, iterative, radix 2) and polynomial
// multiplication: evaluate both polynomials at the n-th roots of unity, multiply
// pointwise, interpolate back. O(n log n) instead of O(n^2).
function fft(re, im, invert = false) {             // in place; length a power of two
    const n = re.length;
    for (let i = 1, j = 0; i < n; i++) {             // bit-reversal permutation
        let bit = n >> 1;
        for (; j & bit; bit >>= 1) j ^= bit;
        j ^= bit;
        if (i < j) { [re[i], re[j]] = [re[j], re[i]]; [im[i], im[j]] = [im[j], im[i]]; }
    }
    for (let len = 2; len <= n; len <<= 1) {         // butterflies: combine halves of size len / 2
        const ang = 2 * Math.PI / len * (invert ? -1 : 1), wr = Math.cos(ang), wi = Math.sin(ang);
        for (let i = 0; i < n; i += len) {
            let cr = 1, ci = 0;
            for (let k = 0; k < len / 2; k++) {
                const ar = re[i + k], ai = im[i + k], j = i + k + len / 2;
                const br = re[j] * cr - im[j] * ci, bi = re[j] * ci + im[j] * cr;
                re[i + k] = ar + br; im[i + k] = ai + bi; re[j] = ar - br; im[j] = ai - bi;
                [cr, ci] = [cr * wr - ci * wi, cr * wi + ci * wr];
            }
        }
    }
    if (invert) for (let i = 0; i < n; i++) { re[i] /= n; im[i] /= n; }
}

function multiplyPoly(a, b) {                      // integer coefficients, exact while values stay below ~1e15
    if (!a.length || !b.length) return [];
    let n = 1; while (n < a.length + b.length - 1) n <<= 1;
    const ar = new Float64Array(n), ai = new Float64Array(n), br = new Float64Array(n), bi = new Float64Array(n);
    a.forEach((x, i) => ar[i] = x); b.forEach((x, i) => br[i] = x);
    fft(ar, ai); fft(br, bi);
    for (let i = 0; i < n; i++) { const r = ar[i] * br[i] - ai[i] * bi[i]; ai[i] = ar[i] * bi[i] + ai[i] * br[i]; ar[i] = r; }
    fft(ar, ai, true);
    return Array.from(ar.subarray(0, a.length + b.length - 1), Math.round);
}

// big integers as digit polynomials: multiply, then carry
function multiplyDecimal(x, y) {
    const a = [...x].reverse().map(Number), b = [...y].reverse().map(Number), c = multiplyPoly(a, b);
    let carry = 0;
    for (let i = 0; i < c.length; i++) { const s = c[i] + carry; c[i] = s % 10; carry = Math.floor(s / 10); }
    while (carry) { c.push(carry % 10); carry = Math.floor(carry / 10); }
    while (c.length > 1 && c[c.length - 1] === 0) c.pop();
    return c.reverse().join('');
}
// ---- the DFT of a signal: X[f] = sum_t x[t] e^(-2 pi i f t / n). The fft above uses e^(+2 pi i k / n), the
// convention of evaluating polynomials at roots of unity; for signals the minus sign is standard, so the forward
// transform here conjugates around it. Bin f is the frequency f / n cycles per sample, f / n * rate in hertz.
function dftDirect(re, im) {                       // the O(n^2) definition, for checking
    const n = re.length, R = new Float64Array(n), I = new Float64Array(n);
    for (let f = 0; f < n; f++) for (let t = 0; t < n; t++) {
        const a = -2 * Math.PI * ((f * t) % n) / n, c = Math.cos(a), s = Math.sin(a);
        R[f] += re[t] * c - im[t] * s; I[f] += re[t] * s + im[t] * c;
    }
    return [R, I];
}
function fftPow2(re, im, inverse = false) {        // signal convention: forward e^(-i), inverse e^(+i) and / n
    if (!inverse) { for (let i = 0; i < im.length; i++) im[i] = -im[i]; fft(re, im); for (let i = 0; i < im.length; i++) im[i] = -im[i]; }
    else { fft(re, im); for (let i = 0; i < re.length; i++) { re[i] /= re.length; im[i] /= re.length; } }
}
// any length n in O(n log n): Bluestein's chirp-z trick, f t = (f^2 + t^2 - (f - t)^2) / 2, turns the DFT into a
// convolution with the chirp e^(-i pi k^2 / n), done with power-of-two FFTs of length m >= 2n - 1
function dftAny(reIn, imIn, inverse = false) {
    const n = reIn.length;
    if (n === 0) return [new Float64Array(0), new Float64Array(0)];
    if ((n & (n - 1)) === 0) { const r = Float64Array.from(reIn), i = Float64Array.from(imIn); fftPow2(r, i, inverse); return [r, i]; }
    const sgn = inverse ? 1 : -1, cr = new Float64Array(n), ci = new Float64Array(n);
    for (let k = 0; k < n; k++) { const a = sgn * Math.PI * ((k * k) % (2 * n)) / n; cr[k] = Math.cos(a); ci[k] = Math.sin(a); }
    let m = 1; while (m < 2 * n - 1) m <<= 1;
    const ar = new Float64Array(m), ai = new Float64Array(m), br = new Float64Array(m), bi = new Float64Array(m);
    for (let k = 0; k < n; k++) { ar[k] = reIn[k] * cr[k] - imIn[k] * ci[k]; ai[k] = reIn[k] * ci[k] + imIn[k] * cr[k]; }
    br[0] = cr[0]; bi[0] = -ci[0];
    for (let k = 1; k < n; k++) { br[k] = br[m - k] = cr[k]; bi[k] = bi[m - k] = -ci[k]; }     // conjugate chirp, both sides
    fftPow2(ar, ai); fftPow2(br, bi);
    for (let k = 0; k < m; k++) { const r = ar[k] * br[k] - ai[k] * bi[k]; ai[k] = ar[k] * bi[k] + ai[k] * br[k]; ar[k] = r; }
    fftPow2(ar, ai, true);
    const R = new Float64Array(n), I = new Float64Array(n), scale = inverse ? 1 / n : 1;
    for (let k = 0; k < n; k++) { R[k] = (ar[k] * cr[k] - ai[k] * ci[k]) * scale; I[k] = (ar[k] * ci[k] + ai[k] * cr[k]) * scale; }
    return [R, I];
}
// a real signal of even length n in one complex FFT of length n / 2: pack x[2t] + i x[2t+1], transform, then
// separate the even and odd halves with the symmetry Z[n/2 - f]* and recombine with one twiddle per bin.
// Returns bins 0 .. n/2 (the rest are the complex conjugates, X[n - f] = X[f]*).
function rfft(x) {
    const n = x.length, h = n >> 1;
    if (n % 2 || n < 2) { const [R, I] = dftAny(x, new Float64Array(n)); return [R.slice(0, (n >> 1) + 1), I.slice(0, (n >> 1) + 1)]; }
    const zr = new Float64Array(h), zi = new Float64Array(h);
    for (let t = 0; t < h; t++) { zr[t] = x[2 * t]; zi[t] = x[2 * t + 1]; }
    const [Zr, Zi] = dftAny(zr, zi), R = new Float64Array(h + 1), I = new Float64Array(h + 1);
    for (let f = 0; f <= h; f++) {
        const a = Zr[f % h], b = Zi[f % h], c = Zr[(h - f) % h], d = -Zi[(h - f) % h];     // Z[f] and conj(Z[h - f])
        const er = (a + c) / 2, ei = (b + d) / 2, or_ = (b - d) / 2, oi = -(a - c) / 2;     // E[f] = (Z + Z*)/2, O[f] = (Z - Z*)/(2i)
        const ang = -2 * Math.PI * f / n, wr = Math.cos(ang), wi = Math.sin(ang);
        R[f] = er + or_ * wr - oi * wi; I[f] = ei + or_ * wi + oi * wr;
    }
    return [R, I];
}
// the power spectrum of a real signal: |X[f]|^2, with Parseval's theorem sum |x|^2 = (1/n) sum |X|^2
function powerSpectrum(x) { const [R, I] = rfft(x); return Array.from(R, (r, f) => r * r + I[f] * I[f]); }
// a test signal: a sum of sines (amplitude, cycles per n samples, phase) plus optional noise
function sines(n, parts, noise = 0, rnd = Math.random) {
    return Array.from({ length: n }, (_, t) => parts.reduce((s, [a, f, ph]) => s + a * Math.cos(2 * Math.PI * f * t / n + (ph || 0)), 0) + noise * (rnd() * 2 - 1));
}
// END core
