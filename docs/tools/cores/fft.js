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
// END core
