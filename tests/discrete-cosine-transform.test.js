'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's four pixels, there and back
    const four = C.dctNaive([10, 20, 30, 40]), two = four.map(v => Math.round(v / 10) * 10 + 0); ok(four.map(v => v.toFixed(1).replace('-0.0', '0.0')).join() === '50.0,-22.3,0.0,-1.6' && C.idctNaive(two).map(v => Math.round(v)).join() === '12,20,30,38', 'four pixels ' + four);
    ok((10 * 0.92388 + 20 * 0.38268 - 30 * 0.38268 - 40 * 0.92388).toFixed(1) === '-31.5' && (-31.5 * Math.sqrt(2 / 4)).toFixed(1) === '-22.3', 'one of them by hand');
    const close = (a, b, e = 1e-9) => a.every((v, i) => Math.abs(v - b[i]) < e * (1 + Math.abs(b[i])));
    for (const N of [2, 4, 8, 16, 64, 256]) for (let t = 0; t < 10; t++) {
        const x = Array.from({ length: N }, () => Math.random() * 200 - 100), X = C.dct(x);
        ok(close(X, C.dctNaive(x)), 'fast DCT ' + N);
        ok(close(C.idct(X), x, 1e-8) && close(C.idctNaive(X), x, 1e-8), 'inverse ' + N);
        const e1 = x.reduce((a, v) => a + v * v, 0), e2 = X.reduce((a, v) => a + v * v, 0);
        ok(Math.abs(e1 - e2) < 1e-8 * e1, 'orthonormal (Parseval)');
    }
    // energy compaction: on a smooth ramp, 4 of 64 DCT coefficients hold more energy than 4 DFT coefficients
    const N = 64, ramp = Array.from({ length: N }, (_, j) => j + 0.3 * Math.sin(j / 5)), X = C.dct(ramp);
    const re = ramp.slice(), im = new Array(N).fill(0); C.fft(re, im); const F = re.map((r, k) => Math.hypot(r, im[k]) / Math.sqrt(N));
    const dctE = C.energyInTop(X.slice(1), 3), dftE = C.energyInTop(F.slice(1), 3);           // leaving out the mean
    ok(dctE > 0.99 && dftE < 0.95, 'compaction ' + [dctE, dftE]);
    // JPEG-like compression of a smooth synthetic image: quality 50 keeps a small share of the coefficients
    const img = Array.from({ length: 64 }, (_, i) => Array.from({ length: 64 }, (_, j) => Math.round(128 + 80 * Math.sin(i / 9) * Math.cos(j / 13) + (Math.hypot(i - 32, j - 32) < 14 ? 40 : 0))));
    const res = [10, 50, 90].map(q => { const r = C.jpegLike(img, q); let se = 0; r.img.forEach((row, i) => row.forEach((v, j) => se += (v - img[i][j]) ** 2)); return { q, kept: r.kept, psnr: 10 * Math.log10(255 * 255 / (se / 4096)) }; });
    ok(res[0].kept < res[1].kept && res[1].kept < res[2].kept && res[0].psnr < res[2].psnr && res[1].psnr > 30, 'quality ' + JSON.stringify(res));
    ok(C.quantTable(50).join() === C.JPEG_Q.join(), 'quality 50 is the table itself');
    return 'the O(N log N) DCT matched the definition for N = 2 to 256, inverted exactly and kept every sum of squares; on a 64-sample ramp, 3 coefficients besides the mean held ' + (100 * dctE).toFixed(2) + '% of the energy with the DCT against ' + (100 * dftE).toFixed(1) + '% with the DFT; JPEG-style compression of a 64 x 64 image kept ' + res.map(r => r.kept + ' coefficients (quality ' + r.q + ', ' + r.psnr.toFixed(1) + ' dB)').join(', ') + ' of 4,096';
};
