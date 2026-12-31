'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const count = (s, ch) => s.split(ch).length - 1;
    const close = (a, b) => Math.abs(a - b) < 1e-6;
    // Koch snowflake: 3 * 4^n segments, a closed curve; the rewriting multiplies F by 4 each generation
    for (let n = 0; n <= 5; n++) {
        const s = C.rewrite('F--F--F', { F: 'F+F--F+F' }, n), t = C.turtle(s, 60);
        ok(count(s, 'F') === 3 * 4 ** n && close(t.end[0], 0) && close(t.end[1], 0), 'Koch ' + n);
    }
    // the L-system Hilbert curve visits each point of a 2^n x 2^n lattice once, one unit step at a time
    for (let n = 1; n <= 6; n++) {
        const t = C.turtle(C.rewrite('A', { A: '+BF-AFA-FB+', B: '-AF+BFB+FA-' }, n), 90, 1, 0), seen = new Set(['0,0']);
        for (const [, , x, y] of t.segs) { const k = Math.round(x) + ',' + Math.round(y); ok(!seen.has(k), 'Hilbert revisits'); seen.add(k); }
        const xs = t.segs.map(s => Math.round(s[2])), ys = t.segs.map(s => Math.round(s[3]));
        ok(seen.size === 4 ** n && Math.max(...xs, 0) - Math.min(...xs, 0) === 2 ** n - 1 && Math.max(...ys, 0) - Math.min(...ys, 0) === 2 ** n - 1, 'Hilbert covers the grid ' + n);
    }
    // the dragon curve never draws the same unit edge twice, and its endpoint is at distance 2^(n/2) from the start
    for (let n = 1; n <= 12; n++) {
        const t = C.turtle(C.rewrite('FX', { X: 'X+YF+', Y: '-FX-Y' }, n), 90, 1, 0), edges = new Set();
        for (const [x1, y1, x2, y2] of t.segs) { const k = [Math.round(x1), Math.round(y1), Math.round(x2), Math.round(y2)], key = k[0] + k[1] < k[2] + k[3] || (k[0] + k[1] === k[2] + k[3] && k[0] < k[2]) ? k.join() : [k[2], k[3], k[0], k[1]].join(); ok(!edges.has(key), 'dragon repeats an edge'); edges.add(key); }
        ok(t.segs.length === 2 ** n && close(Math.hypot(...t.end), 2 ** (n / 2)), 'dragon ' + n);
    }
    // branches: brackets restore the turtle exactly, so a tree with balanced brackets ends where its trunk ends
    const plant = C.rewrite('X', { X: 'F+[[X]-X]-F[-FX]+X', F: 'FF' }, 5);
    ok(count(plant, '[') === count(plant, ']'), 'balanced');
    const t2 = C.turtle('F[+F][-F]F', 30);
    ok(close(t2.end[0], 0) && close(t2.end[1], 2), 'branches return');
    // stochastic rules: with a fixed random source the result is reproducible, and all three variants appear
    let s = 1; const rnd = () => (s = (s * 16807) % 2147483647) / 2147483647;
    const a = C.rewrite('F', C.LSYSTEMS.bush.rules, 3, rnd); s = 1; const b = C.rewrite('F', C.LSYSTEMS.bush.rules, 3, rnd);
    ok(a === b, 'reproducible');
    const seen = new Map(); for (let t = 0; t < 3000; t++) { const v = C.rewrite('F', C.LSYSTEMS.bush.rules, 1, rnd); seen.set(v, (seen.get(v) || 0) + 1); }
    ok(seen.size === 3 && [...seen.values()].every(c => Math.abs(c / 3000 - 1 / 3) < 0.04), 'three equally likely variants ' + [...seen.values()]);
    {
    // the post's algae, its twig with 3, 9 and 27 sticks, and the fern with 3, 18, 84 and 360
    const alg = [0, 1, 2, 3, 4].map(n => C.rewrite('A', { A: 'AB', B: 'A' }, n)); ok(alg.join() === 'A,AB,ABA,ABAAB,ABAABABA', 'algae ' + alg);
    ok([1, 2, 3].map(n => C.turtle(C.rewrite('F', { F: 'F[+F]F' }, n), 25).segs.length).join() === '3,9,27', 'twig');
    ok([1, 2, 3, 4].map(n => count(C.rewrite('X', { X: 'F+[[X]-X]-F[-FX]+X', F: 'FF' }, n), 'F')).join() === '3,18,84,360', 'fern');
    }
    return 'Koch snowflake: 3 x 4^n segments and a closed curve for n = 0..5; Hilbert: every point of the 2^n grid visited once for n = 1..6; dragon: no edge drawn twice and the end at distance 2^(n/2) for n = 1..12; brackets balanced and restoring the turtle; stochastic rules reproducible from a seed, with their three variants equally likely';
};
