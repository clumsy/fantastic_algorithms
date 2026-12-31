'use strict';
module.exports = (C, { R, rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the three dice and the coin of the post
    const dice = [[3, 5, 2, 6, 1, 4, 4, 2], [4, 4, 1, 1, 5, 5, 3, 3], [2, 2, 2, 2, 6, 6, 6, 6]]; ok(dice[0].map((_, i) => dice[0][i] + dice[1][i] + dice[2][i]).join() === '9,11,5,9,12,15,13,11', 'three dice');
    let at = 0; ok([1, -1, 1, 1, -1, 1, 1, -1].map(s => (at += s)).join() === '1,0,1,2,1,2,3,2', 'the coin');
    const rnd = rng(42), N = 1 << 17, near = (a, b, e) => Math.abs(a - b) <= e;
    const slopes = {
        white: C.spectrumSlope(C.whiteNoise(N, rnd)),
        pink: C.spectrumSlope(C.pinkVoss(N, 16, rnd)),
        brown: C.spectrumSlope(C.brownNoise(N, rnd)),
        violet: C.spectrumSlope(C.violetNoise(N, rnd), 1024, 4, 100),
    };
    ok(near(slopes.white, 0, 0.1) && near(slopes.pink, 1, 0.2) && near(slopes.brown, 2, 0.15) && near(slopes.violet, -2, 0.2), 'slopes ' + JSON.stringify(slopes));
    // spectral synthesis hits any beta, including blue and fractional ones
    const synth = [-1, 0, 0.5, 1, 1.5, 2, 3].map(b => [b, C.spectrumSlope(C.spectralNoise(N, b, rnd))]);
    for (const [b, m] of synth) ok(near(m, b, 0.15), 'synthesis ' + b + ' ' + m);
    // pink has roughly equal power per octave; white doubles per octave (3 dB)
    const op = C.octavePowers(C.pinkVoss(N, 16, rnd)).slice(2, 8), ow = C.octavePowers(C.whiteNoise(N, rnd)).slice(2, 8);
    const ratio = a => a.slice(1).map((v, i) => v / a[i]);
    ok(ratio(op).every(r => r > 0.7 && r < 1.4) && ratio(ow).every(r => r > 1.8 && r < 2.2), 'octaves ' + ratio(op).map(r => r.toFixed(2)) + ' / ' + ratio(ow).map(r => r.toFixed(2)));
    // a random walk spreads like sqrt(n)
    const s100 = C.walkSpread(100, 4000, rnd), s400 = C.walkSpread(400, 4000, rnd);
    ok(near(s100, 10, 0.4) && near(s400 / s100, 2, 0.1), 'spread ' + s100 + ' ' + s400);
    // the synthesised signal is real, zero mean, unit variance
    const x = C.spectralNoise(4096, 1, rnd), m = x.reduce((a, b) => a + b, 0) / x.length, v = x.reduce((a, b) => a + b * b, 0) / x.length;
    ok(near(m, 0, 1e-9) && near(v, 1, 1e-9) && x.every(Number.isFinite), 'normalised');
    // a leaky integrator is brown above its corner and flat below
    const leaky = C.brownNoise(N, rnd, 0.99), hiSlope = C.spectrumSlope(leaky, 1024, 8, 64);
    ok(near(hiSlope, 2, 0.3), 'leaky high ' + hiSlope);
    return 'measured spectral slopes over 131,072 samples: white ' + slopes.white.toFixed(2) + ', Voss-McCartney pink ' + slopes.pink.toFixed(2) + ', brown ' + slopes.brown.toFixed(2) + ', violet ' + slopes.violet.toFixed(2) + '; spectral synthesis gave ' + synth.map(([b, m]) => m.toFixed(2)).join(', ') + ' for beta ' + synth.map(([b]) => b).join(', ') + '; pink octaves changed by factors ' + ratio(op).map(r => r.toFixed(2)).join(', ') + ' and white ones by ' + ratio(ow).map(r => r.toFixed(2)).join(', ') + '; a walk spread ' + s100.toFixed(2) + ' after 100 steps and ' + (s400 / s100).toFixed(2) + ' times that after 400; a leaky integrator with a = 0.99 had slope ' + hiSlope.toFixed(2) + ' above its corner';
};
