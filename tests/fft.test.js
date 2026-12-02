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
    return 'two 100,000-digit numbers multiplied exactly in floating point';
};
