'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: every vertex is where n of the m + n constraints (Ax <= b, x >= 0) are tight
    function solve(M, v) {                            // Gaussian elimination; null if singular
        const n = v.length, a = M.map((r, i) => [...r, v[i]]);
        for (let k = 0; k < n; k++) {
            let p = k; for (let i = k + 1; i < n; i++) if (Math.abs(a[i][k]) > Math.abs(a[p][k])) p = i;
            if (Math.abs(a[p][k]) < 1e-9) return null;
            [a[k], a[p]] = [a[p], a[k]];
            for (let i = 0; i < n; i++) if (i !== k) { const f = a[i][k] / a[k][k]; for (let j = k; j <= n; j++) a[i][j] -= f * a[k][j]; }
        }
        return a.map((r, i) => r[n] / r[i]);
    }
    function brute(A, b, c) {
        const n = c.length, rows = [...A.map((r, i) => [r, b[i]]), ...c.map((_, j) => [c.map((_, k) => k === j ? -1 : 0), 0])];
        let best = -Infinity;
        const pick = (start, chosen) => {
            if (chosen.length === n) {
                const x = solve(chosen.map(i => rows[i][0]), chosen.map(i => rows[i][1]));
                if (x && rows.every(([r, bb]) => r.reduce((s, v, j) => s + v * x[j], 0) <= bb + 1e-7)) best = Math.max(best, c.reduce((s, v, j) => s + v * x[j], 0));
                return;
            }
            for (let i = start; i < rows.length; i++) pick(i + 1, [...chosen, i]);
        };
        pick(0, []);
        return best;                                  // -Infinity when infeasible
    }
    const BOX = 1000;
    const counts = { optimal: 0, unbounded: 0, infeasible: 0 };
    for (let t = 0; t < 1500; t++) {
        const n = 1 + R(3), m = 1 + R(4);
        const A = Array.from({ length: m }, () => Array.from({ length: n }, () => R(9) - 3));
        const b = Array.from({ length: m }, () => R(13) - 3), c = Array.from({ length: n }, () => R(9) - 4);
        const got = C.simplex(A, b, c), want = brute(A, b, c);
        counts[got.status]++;
        if (got.status === 'infeasible') { ok(want === -Infinity, 'infeasible but brute force found ' + want + ' ' + JSON.stringify([A, b, c])); continue; }
        ok(want > -Infinity, 'feasible per simplex, not per brute force ' + JSON.stringify([A, b, c]));
        // with a box x <= BOX the optimum is finite; unbounded means the box is what stops it
        const Ab = [...A, ...c.map((_, j) => c.map((_, k) => k === j ? 1 : 0))];
        const boxed = brute(Ab, [...b, ...c.map(() => BOX)], c), boxed2 = brute(Ab, [...b, ...c.map(() => 2 * BOX)], c);
        if (got.status === 'unbounded') { ok(boxed2 > boxed + 1e-6, 'unbounded but a bigger box does not help ' + JSON.stringify([A, b, c])); continue; }
        ok(Math.abs(boxed2 - boxed) < 1e-6, 'bounded per brute force');
        ok(got.status === 'optimal' && Math.abs(got.value - want) < 1e-6 && Math.abs(boxed - want) < 1e-6, 'value ' + got.value + ' vs ' + want + ' ' + JSON.stringify([A, b, c]));
        ok(got.x.every(v => v >= -1e-9) && A.every((r, i) => r.reduce((s, v, j) => s + v * got.x[j], 0) <= b[i] + 1e-7), 'x feasible');
        ok(Math.abs(c.reduce((s, v, j) => s + v * got.x[j], 0) - got.value) < 1e-7, 'x attains the value');
        // the largest coefficient rule agrees whenever it terminates
        const L = C.simplex(A, b, c, { rule: 'largest' });
        ok(L.status === 'cycled' || Math.abs(L.value - want) < 1e-6, 'largest rule');
    }
    ok(counts.optimal > 300 && counts.unbounded > 50 && counts.infeasible > 50, 'a mix of outcomes ' + JSON.stringify(counts));
    // Beale's example: the largest coefficient rule cycles, Bland's rule doesn't
    const A = [[0.25, -8, -1, 9], [0.5, -12, -0.5, 3], [0, 0, 1, 0]], b = [0, 0, 1], c = [0.75, -20, 0.5, -6];
    const bl = C.simplex(A, b, c), lg = C.simplex(A, b, c, { rule: 'largest' });
    ok(bl.status === 'optimal' && Math.abs(bl.value - 1.25) < 1e-12, "Bland's rule on Beale's example");
    ok(lg.status === 'cycled', 'the largest coefficient rule cycles on Beale\'s example: ' + lg.status);
    // a textbook example: max 3x + 5y, x <= 4, 2y <= 12, 3x + 2y <= 18 -> 36 at (2, 6)
    const tb = C.simplex([[1, 0], [0, 2], [3, 2]], [4, 12, 18], [3, 5]);
    const path = rule => { const P = [[0, 0]]; C.simplex([[1, 0], [0, 2], [3, 2]], [4, 12, 18], [3, 5], { rule, onStep: st => P.push(st.x.map(v => +v.toFixed(9))) }); return JSON.stringify(P); };
    ok(path('bland') === '[[0,0],[4,0],[4,3],[2,6]]' && path('largest') === '[[0,0],[0,6],[2,6]]', 'the paths in the figure ' + path('bland') + ' ' + path('largest'));
    ok(Math.abs(tb.value - 36) < 1e-12 && Math.abs(tb.x[0] - 2) < 1e-12 && Math.abs(tb.x[1] - 6) < 1e-12, 'textbook example');
    // the Klee-Minty cube: the largest coefficient rule visits all 2^d vertices
    const km = d => ({ A: Array.from({ length: d }, (_, i) => Array.from({ length: d }, (_, j) => j < i ? 2 ** (i - j + 1) : j === i ? 1 : 0)), b: Array.from({ length: d }, (_, i) => 5 ** (i + 1)), c: Array.from({ length: d }, (_, j) => 2 ** (d - 1 - j)) });
    const kmSteps = [];
    for (let d = 1; d <= 10; d++) {
        const { A, b, c } = km(d), L = C.simplex(A, b, c, { rule: 'largest' }), B = C.simplex(A, b, c);
        ok(L.status === 'optimal' && L.steps === 2 ** d - 1 && Math.abs(L.value - 5 ** d) < 1e-6 && Math.abs(B.value - 5 ** d) < 1e-6, 'Klee-Minty d = ' + d + ': ' + L.steps);
        kmSteps.push(B.steps);
    }
    {
    // the carpenter: 2 doors and 6 windows bring 36, and one more hour brings 1, one more pane 1.5, one more frame nothing
    const shop = b => C.simplex([[1, 0], [0, 2], [3, 2]], b, [3, 5]).value, near = (x, y) => Math.abs(x - y) < 1e-9;
    ok(near(shop([4, 12, 18]), 36) && near(shop([4, 12, 19]), 37) && near(shop([4, 13, 18]), 37.5) && near(shop([5, 12, 18]), 36), 'doors and windows');
    }
    return 'Klee-Minty: the largest coefficient rule takes 2^d - 1 pivots (Bland: ' + kmSteps.join(', ') + '); ' + counts.optimal + ' optimal, ' + counts.unbounded + ' unbounded, ' + counts.infeasible + " infeasible random LPs match brute force over vertices; Beale's example cycles under the largest coefficient rule after " + lg.steps + ' pivots, Bland\'s rule solves it in ' + bl.steps;
};
