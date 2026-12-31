'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const close = (a, b, e = 1e-9) => a.every((v, i) => Math.abs(v - b[i]) < e * (1 + Math.abs(b[i])));
    const sq = a => a.reduce((s, v) => s + v * v, 0), err = (a, b) => Math.sqrt(sq(a.map((v, i) => v - b[i])) / a.length);
    for (const N of [2, 8, 64, 1024]) for (let t = 0; t < 10; t++) {
        const x = Array.from({ length: N }, () => Math.random() * 100), c = C.haar(x);
        ok(close(C.ihaar(c), x), 'inverse ' + N);
        ok(Math.abs(sq(c) - sq(x)) < 1e-9 * sq(x), 'orthonormal');
        ok(Math.abs(c[0] - x.reduce((a, b) => a + b, 0) / Math.sqrt(N)) < 1e-9 * N, 'first coefficient is the scaled sum');
        const L = 1 + R(Math.log2(N)); ok(close(C.ihaar(C.haar(x, L), L), x), 'partial levels');
    }
    // the basis against its definition, N = 8: column k of the inverse is a Haar function
    const basis = Array.from({ length: 8 }, (_, k) => C.ihaar(Array.from({ length: 8 }, (_, i) => i === k ? 1 : 0)));
    for (let a = 0; a < 8; a++) for (let b = 0; b < 8; b++) { const d = basis[a].reduce((s, v, i) => s + v * basis[b][i], 0); ok(Math.abs(d - (a === b ? 1 : 0)) < 1e-12, 'orthonormal basis'); }
    // a step signal with 4 jumps: exact with few Haar coefficients, while the DCT spreads it out
    const N = 256, steps = Array.from({ length: N }, (_, i) => i < 37 ? 10 : i < 100 ? -5 : i < 181 ? 20 : i < 200 ? 0 : 7);
    const nonzero = C.haar(steps).filter(v => Math.abs(v) > 1e-9).length;
    const dct = x => x.map((_, k) => x.reduce((s, v, j) => s + v * Math.cos(Math.PI * k * (2 * j + 1) / (2 * N)), 0) * Math.sqrt((k ? 2 : 1) / N));
    const idct = X => X.map((_, j) => X.reduce((s, v, k) => s + v * Math.sqrt((k ? 2 : 1) / N) * Math.cos(Math.PI * k * (2 * j + 1) / (2 * N)), 0));
    const K = nonzero, eH = err(C.ihaar(C.keepLargest(C.haar(steps), K)), steps), eD = err(idct(C.keepLargest(dct(steps), K)), steps);
    ok(nonzero <= 4 * 8 + 1 && eH < 1e-9 && eD > 0.5, 'steps ' + [nonzero, eH, eD]);
    // denoising a noisy step signal brings it closer to the clean one
    let g = 0; const gauss = () => { let u = 0; while (u === 0) u = Math.random(); return Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * Math.random()); };
    const noisy = steps.map(v => v + 2 * gauss()), den = C.denoise(noisy, 2), before = err(noisy, steps), after = err(den, steps);
    ok(after < 0.6 * before, 'denoise ' + [before, after]);
    // 2D: inverse, and energy kept
    const img = Array.from({ length: 32 }, (_, i) => Array.from({ length: 32 }, (_, j) => (i > 10 && j > 8 && i < 25 ? 200 : 40) + i));
    const c2 = C.haar2(img), back = C.ihaar2(c2);
    ok(back.every((r, i) => close(r, img[i])) && Math.abs(sq(c2.flat()) - sq(img.flat())) < 1e-6 * sq(img.flat()), '2D');
    {
    // the post's eight numbers, with plain halves instead of the square roots
    let a8 = [6, 6, 6, 6, 1, 1, 10, 4], d8 = []; while (a8.length > 1) { const h = a8.length / 2, at = i => [a8[2 * i], a8[2 * i + 1]]; d8 = [...Array(h)].map((_, i) => (at(i)[0] - at(i)[1]) / 2).concat(d8); a8 = [...Array(h)].map((_, i) => (at(i)[0] + at(i)[1]) / 2); }
    ok(a8.concat(d8).join() === '5,1,0,-3,0,0,0,3' && C.haar([6, 6, 6, 6, 1, 1, 10, 4]).filter(v => Math.abs(v) > 1e-9).length === 4 && Math.sqrt(2 * Math.log(256)).toFixed(1) === '3.3', 'eight numbers ' + a8.concat(d8));
    }
    return 'the transform inverts exactly and keeps sums of squares for N up to 1,024, and its basis is orthonormal; a 256-sample signal with 4 jumps had ' + nonzero + ' nonzero coefficients, so those rebuilt it exactly, against an error of ' + eD.toFixed(2) + ' for the same number of DCT coefficients; thresholding cut the error of a noisy copy from ' + before.toFixed(2) + ' to ' + after.toFixed(2) + '; the 2D transform inverted exactly';
};
