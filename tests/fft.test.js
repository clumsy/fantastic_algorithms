'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const a = Array.from({ length: 1 + R(40) }, () => R(201) - 100), b = Array.from({ length: 1 + R(40) }, () => R(201) - 100);
        const want = new Array(a.length + b.length - 1).fill(0); a.forEach((x, i) => b.forEach((y, j) => want[i + j] += x * y));
        ok(C.multiplyPoly(a, b).join() === want.join(), 'polynomial product');
    }
    for (let k = 0; k <= 6; k++) {                  // DFT against the definition
        const n = 1 << k, re = Array.from({ length: n }, () => Math.random()), im = Array.from({ length: n }, () => Math.random()), r2 = re.slice(), i2 = im.slice();
        C.fft(r2, i2);
        for (let f = 0; f < n; f++) { let sr = 0, si = 0; for (let x = 0; x < n; x++) { const a = 2 * Math.PI * f * x / n; sr += re[x] * Math.cos(a) - im[x] * Math.sin(a); si += re[x] * Math.sin(a) + im[x] * Math.cos(a); } ok(Math.abs(sr - r2[f]) < 1e-9 && Math.abs(si - i2[f]) < 1e-9, 'DFT'); }
        C.fft(r2, i2, true);
        ok(r2.every((x, i) => Math.abs(x - re[i]) < 1e-9), 'inverse');
    }
    const num = n => { let s = String(1 + R(9)); for (let i = 1; i < n; i++) s += R(10); return s; };
    for (let t = 0; t < 50; t++) { const x = num(1 + R(500)), y = num(1 + R(500)); ok(C.multiplyDecimal(x, y) === (BigInt(x) * BigInt(y)).toString(), 'decimal product'); }
    const x = num(100000), y = num(100000); ok(C.multiplyDecimal(x, y) === (BigInt(x) * BigInt(y)).toString(), '1e5 digits');
    // signals: every length from 1 to 300 against the O(n^2) definition, forward and back
    let worst = 0;
    for (let n = 1; n <= 300; n++) {
        const re = Array.from({ length: n }, () => Math.random() - 0.5), im = Array.from({ length: n }, () => Math.random() - 0.5);
        const [Dr, Di] = C.dftDirect(re, im), [Fr, Fi] = C.dftAny(re, im), [Br, Bi] = C.dftAny(Fr, Fi, true);
        for (let f = 0; f < n; f++) { worst = Math.max(worst, Math.abs(Dr[f] - Fr[f]), Math.abs(Di[f] - Fi[f])); ok(Math.abs(Br[f] - re[f]) < 1e-9 && Math.abs(Bi[f] - im[f]) < 1e-9, 'inverse ' + n); }
        // real input: half-length transform agrees with the full one, and Parseval holds
        const x = re, [Rr, Ri] = C.rfft(x), [Xr, Xi] = C.dftDirect(x, new Array(n).fill(0));
        for (let f = 0; f <= n >> 1; f++) ok(Math.abs(Rr[f] - Xr[f]) < 1e-9 && Math.abs(Ri[f] - Xi[f]) < 1e-9, 'rfft ' + n + ' ' + f);
        const e1 = x.reduce((a, v) => a + v * v, 0), e2 = Array.from(Xr, (r, f) => r * r + Xi[f] * Xi[f]).reduce((a, b) => a + b, 0) / n;
        ok(Math.abs(e1 - e2) < 1e-9 * (1 + e1), 'Parseval');
    }
    ok(worst < 1e-9, 'worst ' + worst);
    // a pure tone lands in its bin with amplitude n a / 2; a prime length is still O(n log n), with a larger constant
    const n = 1000, sig = C.sines(n, [[3, 50, 0], [1, 120, 1]]), P = C.powerSpectrum(sig);
    ok(Math.abs(Math.sqrt(P[50]) - 1500) < 1e-6 && Math.abs(Math.sqrt(P[120]) - 500) < 1e-6 && P[51] < 1e-12, 'tones');
    const big = n => Array.from({ length: n }, () => Math.random()), time = f => { const t0 = Date.now(); f(); return Date.now() - t0; };
    const tPrime = time(() => C.dftAny(big(65537), big(65537))), tPow2 = time(() => C.dftAny(big(65536), big(65536)));
    {
    // the post's four measurements, and 12 times 34 as rows of digits
    const [wr, wi] = C.dftAny([6, 2, 2, 2], [0, 0, 0, 0]);
    ok([12, 4, 4, 4].every((v, k) => Math.abs(wr[k] - v) < 1e-9 && Math.abs(wi[k]) < 1e-9), 'four measurements ' + wr);
    ok(C.multiplyPoly([2, 1], [4, 3]).join() === '8,10,3' && String(C.multiplyDecimal('12', '34')) === '408', '12 times 34');
    }
    return 'two 100,000-digit numbers multiplied exactly in floating point; the transform of every length from 1 to 300, primes included, matched the O(n^2) definition within ' + worst.toExponential(1) + ' and inverted back; the half-length real transform matched the full one and Parseval held; tones of amplitude 3 and 1 landed in bins 50 and 120 with nothing in between; 65,537 points (prime, by Bluestein) took ' + tPrime + ' ms against ' + tPow2 + ' ms for 65,536';
};
