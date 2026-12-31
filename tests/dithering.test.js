'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the Bayer matrix holds every threshold once, and its 2 x 2 blocks cycle through the levels evenly
    for (const n of [2, 4, 8, 16]) { const B = C.bayer(n), flat = B.flat().sort((a, b) => a - b); ok(flat.every((v, i) => v === i), 'bayer permutation ' + n); }
    ok(JSON.stringify(C.bayer(2)) === '[[0,2],[3,1]]', 'bayer 2');
    // a flat grey of level k/64 becomes exactly k white pixels in every 8 x 8 tile under ordered dithering
    for (let k = 0; k <= 64; k++) { const img = Array.from({ length: 8 }, () => new Array(8).fill(k / 64)), o = C.ordered(img); ok(o.flat().reduce((a, b) => a + b, 0) === k, 'ordered level ' + k); }
    // error diffusion keeps the total brightness: the white pixels add up to the sum of the image within one row's error
    const W = 128, H = 96, grad = Array.from({ length: H }, (_, i) => Array.from({ length: W }, (_, j) => j / (W - 1)));
    const photo = Array.from({ length: H }, (_, i) => Array.from({ length: W }, (_, j) => 0.5 + 0.35 * Math.sin(i / 9) * Math.cos(j / 13) + (Math.hypot(i - 48, j - 64) < 20 ? 0.12 : 0)));
    for (const img of [grad, photo]) {
        const fs = C.diffuse(img), total = img.flat().reduce((a, b) => a + b, 0), white = fs.flat().reduce((a, b) => a + b, 0);
        ok(Math.abs(white - total) < W, 'brightness kept ' + [white, total]);
        ok(fs.flat().every(v => v === 0 || v === 1), 'binary');
    }
    // perceived error, after blurring like the eye: threshold is worst; error diffusion is best
    const errs = { threshold: C.perceivedError(photo, C.threshold(photo)), ordered: C.perceivedError(photo, C.ordered(photo)), floyd: C.perceivedError(photo, C.diffuse(photo)), serpentine: C.perceivedError(photo, C.diffuse(photo, C.FLOYD_STEINBERG, true)), atkinson: C.perceivedError(photo, C.diffuse(photo, C.ATKINSON)) };
    ok(errs.floyd < errs.ordered && errs.ordered < errs.threshold / 2 && errs.atkinson > errs.floyd, 'errors ' + JSON.stringify(errs));
    ok(Math.abs(C.FLOYD_STEINBERG.reduce((s, k) => s + k[2], 0) - 1) < 1e-15 && Math.abs(C.ATKINSON.reduce((s, k) => s + k[2], 0) - 0.75) < 1e-15, 'kernel weights');
    {
    // the post's row of 40%: black, white, black, white, black, all debt in the row paid by the next pixel; and the pattern of four limits
    let debt = 0; const seen = [], printed = [0, 0, 0, 0, 0].map(() => { const v = 40 + debt, p = v >= 50 ? 100 : 0; debt = v - p; seen.push(debt); return p / 100; });
    ok(printed.join('') === '01010' && seen.join() === '40,-20,20,-40,0', 'one row ' + printed + ' ' + seen);
    ok([0.4, 0.7].map(g => C.ordered([[g, g], [g, g]], 2).flat().reduce((a, b) => a + b)).join() === '2,3' && C.bayer(2).flat().map(v => (v + 0.5) / 4).join() === '0.125,0.625,0.875,0.375', 'fixed pattern');
    }
    return 'Bayer matrices of sizes 2 to 16 hold every threshold once, and ordered dithering turned each of the 65 grey levels of an 8 x 8 tile into exactly that many white pixels; Floyd-Steinberg kept the total brightness of a gradient and a photo-like image within one row; after a Gaussian blur like the eye\'s, the error was ' + Object.entries(errs).map(([k, v]) => v.toFixed(3) + ' (' + k + ')').join(', ');
};
