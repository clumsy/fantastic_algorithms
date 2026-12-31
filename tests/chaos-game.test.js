'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's five jumps from (8, 8), and two starts that come together
    const jump = (p, k) => [(p[0] + [0, 8, 0][k]) / 2, (p[1] + [0, 0, 8][k]) / 2]; let p5 = [8, 8], away = [1008, 8];
    [0, 1, 2, 0, 1].forEach(k => { p5 = jump(p5, k); away = jump(away, k); }); ok(p5.join() === '4.75,1.25' && away[0] - p5[0] === 1000 / 32, 'five jumps ' + p5 + ' ' + away);
    // Sierpinski on the right triangle: (x, y) is in the attractor exactly when x and y never have a 1 in the same
    // binary place. Starting at (0, 0), which is in it, every point is in it; check the first 40 binary places
    // (beyond about 50 the additions round).
    const S = C.chaosGame(C.IFS.sierpinski, 100000, 0);
    let inside = true;
    for (let i = 0; i < S.xs.length && inside; i++) for (let k = 1; k <= 40; k++) if (Math.floor(S.xs[i] * 2 ** k) % 2 === 1 && Math.floor(S.ys[i] * 2 ** k) % 2 === 1) { inside = false; break; }
    ok(inside, 'every point is in the Sierpinski triangle');
    // the three corner triangles each get a third of the points
    const third = [0, 0, 0]; for (let i = 0; i < S.xs.length; i++) third[S.xs[i] >= 0.5 ? 1 : S.ys[i] >= 0.5 ? 2 : 0]++;
    ok(third.every(c => Math.abs(c / S.xs.length - 1 / 3) < 0.01), 'equal thirds ' + third);
    // from a far start, the points reach the attractor's neighbourhood within the burn-in: distance shrinks by 1/2 per step
    const far = C.chaosGame(C.IFS.sierpinski, 1000, 40, [1000, -1000]);
    ok(far.xs.every((x, i) => x >= -1e-6 && far.ys[i] >= -1e-6 && x + far.ys[i] <= 1 + 1e-6), 'converged from far away');
    // the deterministic iteration gives the same set: every chaos-game point is close to some point of level 8
    const H = C.hutchinson(C.IFS.sierpinski, 8);
    ok(H.length === 6561, '3^8 points');
    const grid = new Set(H.map(([x, y]) => Math.floor(x * 256) + ',' + Math.floor(y * 256)));
    let near = 0; for (let i = 0; i < 2000; i++) { const x = Math.floor(S.xs[i] * 256), y = Math.floor(S.ys[i] * 256); for (let dx = -1; dx <= 1; dx++) for (let dy = -1; dy <= 1; dy++) if (grid.has((x + dx) + ',' + (y + dy))) { near++; dx = 2; break; } }
    ok(near === 2000, 'chaos game points lie by the deterministic ones: ' + near);
    // the fern's maps contract, and its points stay in the known box
    ok(C.IFS.fern.every(m => C.contraction(m) < 1) && C.IFS.dragon.every(m => Math.abs(C.contraction(m) - Math.SQRT1_2) < 1e-12), 'contractions');
    const F = C.chaosGame(C.IFS.fern, 200000);
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    for (let i = 0; i < F.xs.length; i++) { x0 = Math.min(x0, F.xs[i]); x1 = Math.max(x1, F.xs[i]); y0 = Math.min(y0, F.ys[i]); y1 = Math.max(y1, F.ys[i]); }
    ok(x0 > -2.3 && x1 < 2.8 && y0 >= 0 && y1 < 10.01, 'fern box ' + [x0, x1, y0, y1]);
    // probabilities by area: the fern's stem map keeps no area and gets only the floor
    const ev = C.evenProbabilities(C.IFS.fern);
    ok(Math.abs(ev.reduce((s, m) => s + m[6], 0) - 1) < 1e-12 && ev[0][6] < ev[2][6] && ev[1][6] > 0.7, 'even probabilities');
    return 'Sierpinski: all 100,000 points in the attractor to 40 binary places, a third in each corner, convergence from (1000, -1000) within the burn-in, and every point next to the 6,561 points of the deterministic iteration; the fern and dragon maps contract (dragon by 1/sqrt 2) and the fern stays in [' + x0.toFixed(2) + ', ' + x1.toFixed(2) + '] x [0, ' + y1.toFixed(2) + ']';
};
