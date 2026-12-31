'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const p = C.makePerm(42), q = C.makePerm(42), r = C.makePerm(7);
    ok(p.every((v, i) => v === q[i]) && !p.every((v, i) => v === r[i]), 'seeded');
    ok([...p.slice(0, 256)].sort((a, b) => a - b).every((v, i) => v === i), 'a permutation');
    // zero on the lattice, bounded, periodic with period 256, continuous with a continuous gradient
    let maxAbs = 0, maxJump = 0, maxSlopeJump = 0;
    for (let t = 0; t < 20000; t++) {
        const x = Math.random() * 600 - 300, y = Math.random() * 600 - 300, v = C.perlin2(p, x, y);
        maxAbs = Math.max(maxAbs, Math.abs(v));
        ok(Math.abs(v - C.perlin2(p, x + 256, y - 512)) < 1e-9, 'periodic');
        const h = 1e-6; maxJump = Math.max(maxJump, Math.abs(C.perlin2(p, x + h, y) - v) / h);
    }
    for (let t = 0; t < 1000; t++) { const i = R(500) - 250, j = R(500) - 250; ok(Math.abs(C.perlin2(p, i, j)) < 1e-12, 'zero at lattice points'); }
    // across a cell boundary the slope is the same from both sides (C1): compare one-sided derivatives at x = integer
    for (let t = 0; t < 1000; t++) {
        const i = R(100), y = Math.random() * 100, h = 1e-5;
        const left = (C.perlin2(p, i, y) - C.perlin2(p, i - h, y)) / h, right = (C.perlin2(p, i + h, y) - C.perlin2(p, i, y)) / h;
        maxSlopeJump = Math.max(maxSlopeJump, Math.abs(left - right));
    }
    ok(maxAbs <= 1 && maxJump < 4 && maxSlopeJump < 1e-3, 'bounded ' + maxAbs + ', slope ' + maxJump + ', slope jump ' + maxSlopeJump);
    // fBm: differences over a distance h grow with h, at most in proportion (ratio 2 per doubling) and faster for
    // a smoother (smaller) gain
    const incr = h => { let s = 0; for (let t = 0; t < 4000; t++) { const x = Math.random() * 200, y = Math.random() * 200; s += Math.abs(C.fbm2(p, x + h, y, 8) - C.fbm2(p, x, y, 8)); } return s / 4000; };
    const a = incr(0.1), b = incr(0.2), c = incr(0.4);
    ok(b / a > 1.3 && b / a < 2.05 && c / b > 1.3 && c / b < 2.05, 'scaling ' + a + ' ' + b + ' ' + c);
    // with gain 0.7 (rougher), halving h shrinks the increments less
    const incr7 = h => { let s = 0; for (let t = 0; t < 4000; t++) { const x = Math.random() * 200, y = Math.random() * 200; s += Math.abs(C.fbm2(p, x + h, y, 8, 2, 0.7) - C.fbm2(p, x, y, 8, 2, 0.7)); } return s / 4000; };
    const r7 = incr7(0.2) / incr7(0.1);
    ok(r7 < b / a, 'rougher with a larger gain: ' + r7 + ' vs ' + b / a);
    {
    // the post's road between two posts with the slopes 1 and -1
    const roadAt = t => t + C.fade(t) * (-(t - 1) - t); ok([0, 0.25, 0.5, 0.75, 1].map(t => roadAt(t).toFixed(2)).join() === '0.00,0.30,0.50,0.30,0.00' && Math.round(100 * C.fade(0.25)) === 10, 'two posts');
    }
    return 'seeded permutations; Perlin noise zero on the lattice, periodic with period 256, bounded by ' + maxAbs.toFixed(3) + ' on 20,000 points, with matching slopes across cell edges; fBm increments grow by ratios ' + (b / a).toFixed(2) + ' and ' + (c / b).toFixed(2) + ' as the distance doubles from 0.1, less with a larger gain (' + r7.toFixed(2) + ')';
};
