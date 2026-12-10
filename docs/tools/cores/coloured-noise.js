// BEGIN core
// Coloured noise. White noise is independent samples, with the same power at every frequency. Its running sum is
// brown noise, a random walk, whose power falls like 1/f^2. Pink noise, 1/f, sits between: equal power in every
// octave. Each colour is a slope beta of the power spectrum, P(f) ~ 1/f^beta: white 0, pink 1, brown 2, and the
// opposite colours blue -1 and violet -2. The FFT functions below are copied from the FFT post.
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
function gaussian(rnd) { let u = 0; while (u === 0) u = rnd(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rnd()); }
function whiteNoise(n, rnd = Math.random) { return Array.from({ length: n }, () => gaussian(rnd)); }
// brown: integrate white. A plain sum drifts without bound, so audio uses a leaky integrator, y = a y + w, which
// is 1/f^2 above the corner frequency (1 - a) / (2 pi) and flat below it
function brownNoise(n, rnd = Math.random, leak = 1) { let y = 0; return Array.from({ length: n }, () => (y = leak * y + gaussian(rnd))); }
// violet: differentiate white, 1/f^-2 = f^2
function violetNoise(n, rnd = Math.random) { const w = whiteNoise(n + 1, rnd); return Array.from({ length: n }, (_, i) => w[i + 1] - w[i]); }
// pink by Voss-McCartney: rows of random values, row k redrawn every 2^k samples (picked by the trailing zeros of
// the sample index, so exactly one row changes per sample), summed. Each row is white below its own rate and
// silent above it; stacked at halving rates they add up to roughly equal power per octave.
function pinkVoss(n, rows = 16, rnd = Math.random) {
    const r = Array.from({ length: rows }, () => gaussian(rnd)), w = rnd; let sum = r.reduce((a, b) => a + b, 0);
    return Array.from({ length: n }, (_, i) => {
        const k = i === 0 ? 0 : Math.min(rows - 1, 31 - Math.clz32(i & -i));    // trailing zeros of i
        sum -= r[k]; r[k] = gaussian(w); sum += r[k];
        return sum + gaussian(w);               // plus a white term for the highest octave
    });
}
// any slope by spectral synthesis: give every frequency bin a random phase and amplitude 1/f^(beta/2), so the
// power falls like 1/f^beta, and transform back. Exact for any beta, periodic, needs the whole block at once.
function spectralNoise(n, beta, rnd = Math.random) {
    const re = new Float64Array(n), im = new Float64Array(n);
    for (let f = 1; f <= n >> 1; f++) {
        const amp = Math.pow(f, -beta / 2) * gaussian(rnd), ph = 2 * Math.PI * rnd();
        re[f] = amp * Math.cos(ph); im[f] = amp * Math.sin(ph);
        if (f < n - f) { re[n - f] = re[f]; im[n - f] = -im[f]; }           // conjugate symmetry: a real signal
        else im[f] = 0;
    }
    const [x] = dftAny(re, im, true);
    return normalise(Array.from(x));
}
function normalise(x) {                          // zero mean, unit standard deviation
    const m = x.reduce((a, b) => a + b, 0) / x.length, sd = Math.sqrt(x.reduce((a, b) => a + (b - m) ** 2, 0) / x.length) || 1;
    return x.map(v => (v - m) / sd);
}
// the measured slope: average the power spectrum over segments (Welch-style, Hann window), then fit log P against
// log f by least squares over a frequency range; returns beta, so white comes out near 0 and brown near 2
function spectrumSlope(x, seg = 1024, fLo = 4, fHi = 256) {
    const P = new Float64Array(seg / 2 + 1); let count = 0;
    for (let s = 0; s + seg <= x.length; s += seg / 2, count++) {
        const w = x.slice(s, s + seg).map((v, t) => v * Math.sin(Math.PI * t / seg) ** 2);
        powerSpectrum(w).forEach((p, f) => { P[f] += p; });
    }
    let sx = 0, sy = 0, sxx = 0, sxy = 0, k = 0;
    for (let f = fLo; f <= fHi; f++) { const lx = Math.log(f), ly = Math.log(P[f] / count); sx += lx; sy += ly; sxx += lx * lx; sxy += lx * ly; k++; }
    return -(k * sxy - sx * sy) / (k * sxx - sx * sx);
}
// band powers per octave, to show that pink is flat per octave and white rises 3 dB per octave
function octavePowers(x, seg = 1024) {
    const P = new Float64Array(seg / 2 + 1); let count = 0;
    for (let s = 0; s + seg <= x.length; s += seg / 2, count++) powerSpectrum(x.slice(s, s + seg).map((v, t) => v * Math.sin(Math.PI * t / seg) ** 2)).forEach((p, f) => { P[f] += p; });
    const out = []; for (let lo = 1; lo * 2 <= seg / 2; lo *= 2) { let s = 0; for (let f = lo; f < 2 * lo; f++) s += P[f]; out.push(s / count); }
    return out;
}
// the brown walk's spread grows like sqrt(n): standard deviation of the position after n steps over many walks
function walkSpread(n, walks, rnd = Math.random) { let s2 = 0; for (let w = 0; w < walks; w++) { let y = 0; for (let i = 0; i < n; i++) y += gaussian(rnd); s2 += y * y; } return Math.sqrt(s2 / walks); }
// END core
