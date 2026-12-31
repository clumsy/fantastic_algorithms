'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute-force maximum matching by trying to match the first unmatched vertex or skip it
    const brute = (n, E) => { const adj = Array.from({ length: n }, () => []); E.forEach(([u, v]) => { if (u !== v) { adj[u].push(v); adj[v].push(u); } }); const used = new Array(n).fill(false); const go = i => { while (i < n && used[i]) i++; if (i >= n) return 0; used[i] = true; let best = go(i + 1); for (const w of adj[i]) if (!used[w]) { used[w] = true; best = Math.max(best, 1 + go(i + 1)); used[w] = false; } used[i] = false; return best; }; return go(0); };
    let wrong = 0, trials = 0;
    for (let t = 0; t < 800; t++) {
        const n = 1 + R(12), E = []; for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.3) E.push([u, v]);
        const want = brute(n, E), got = C.maxMatchingSize(n, E);
        trials++; if (got !== want) wrong++;
        ok(got <= want, 'the rank never overestimates');
        ok(C.hasPerfectMatching(n, E) === (2 * want === n), 'perfect matching');
        if (n <= 9) { const M = C.findMaxMatching(n, E), vs = M.flat(); ok(M.length === want && new Set(vs).size === vs.length, 'self-reduction gives a matching of maximum size'); }
    }
    ok(wrong === 0, 'random substitution failed ' + wrong + ' times');
    // the Petersen graph has a perfect matching; two triangles joined by nothing do not
    const pet = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 5], [1, 6], [2, 7], [3, 8], [4, 9], [5, 7], [7, 9], [9, 6], [6, 8], [8, 5]];
    ok(C.hasPerfectMatching(10, pet) && !C.hasPerfectMatching(6, [[0, 1], [1, 2], [2, 0], [3, 4], [4, 5], [5, 3]]), 'Petersen yes, two triangles no');
    {
    // the post's two tables with their own numbers: three who know only Ann, and the ring; and the unlucky ring
    const P = 2147483647n, table = (E) => { const M = Array.from({ length: 4 }, () => new Array(4).fill(0n)); for (const [u, v, x] of E) { M[u][v] = (BigInt(x) + P) % P; M[v][u] = (P - BigInt(x)) % P; } return M; };
    ok(C.rankModP(table([[0, 1, 2], [0, 2, 3], [0, 3, 5]])) === 2, 'star');
    ok(C.rankModP(table([[0, 1, 2], [1, 2, 3], [2, 3, 5], [0, 3, 7]])) === 4, 'ring');
    ok(C.rankModP(table([[0, 1, 2], [1, 2, 3], [2, 3, -6], [0, 3, 4]])) === 2, 'unlucky ring');
    }
    return 'random Tutte matrices mod 2^31 - 1 give the maximum matching size of all ' + trials + ' random graphs exactly, never overestimating; self-reduction recovers a maximum matching';
};
