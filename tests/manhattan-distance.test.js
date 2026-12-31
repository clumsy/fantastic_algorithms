'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const pts = (n, s) => Array.from({ length: n }, () => [R(2 * s + 1) - s, R(2 * s + 1) - s]);
    // the rotation turns Manhattan into Chebyshev distance
    for (let t = 0; t < 20000; t++) { const [p, q] = pts(2, 1000); ok(C.manhattan(p, q) === C.chebyshev(C.rotate45(p), C.rotate45(q)), 'rotation'); }
    // the farthest pair against all pairs
    for (let t = 0; t < 2000; t++) {
        const P = pts(1 + R(40), 1 + R(50)); let m = 0;
        for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) m = Math.max(m, C.manhattan(P[i], P[j]));
        const f = C.farthestPair(P);
        ok(f.d === m && C.manhattan(P[f.i], P[f.j]) === m, 'farthest pair ' + [f.d, m]);
    }
    // the MST from at most 4n candidates against Prim on all n(n - 1)/2 edges, with many ties and repeated points
    let maxRatio = 0, trials = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 1 + R(t < 1000 ? 30 : 200), P = pts(n, t % 3 === 0 ? 3 : 1 + R(1000));
        const m = C.manhattanMST(P), w = C.manhattanMSTPrim(P);
        ok(m.weight === w && m.tree.length === n - 1, 'MST weight ' + JSON.stringify([m.weight, w, n]));
        ok(m.candidates <= 4 * n, 'at most 4n candidates');
        maxRatio = Math.max(maxRatio, m.candidates / n); trials++;
    }
    // a larger case: 20,000 points
    const big = pts(20000, 1e6), t0 = Date.now(), M = C.manhattanMST(big), ms = Date.now() - t0;
    ok(M.tree.length === 19999 && M.candidates <= 80000, 'big');
    {
    // the post's four corners: C and D are the farthest apart
    const four = [[1, 1], [4, 5], [2, 6], [6, 2]], far4 = C.farthestPair(four); ok(four.map(p => C.rotate45(p).join('/')).join() === '2/0,9/-1,8/-4,8/4' && far4.d === 8 && [far4.i, far4.j].sort().join() === '2,3' && C.manhattan(four[0], four[1]) === 7, 'four corners');
    }
    return 'the 45° rotation matched Chebyshev distance on 20,000 pairs; the O(n) farthest pair matched all pairs on 2,000 sets; the sweep MST matched Prim on ' + trials + ' sets with ties and repeats, using at most ' + maxRatio.toFixed(2) + 'n candidate edges; 20,000 points took ' + ms + ' ms with ' + M.candidates + ' candidates';
};
