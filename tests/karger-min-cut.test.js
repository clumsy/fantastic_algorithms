'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const brute = (n, E) => { let best = Infinity; for (let m = 1; m < (1 << n) - 1; m++) { if (!(m & 1)) continue; let c = 0; for (const [u, v] of E) if (((m >> u) & 1) !== ((m >> v) & 1)) c++; best = Math.min(best, c); } return best; };
    for (let t = 0; t < 60; t++) { const n = 4 + R(4), E = []; for (let i = 1; i < n; i++) E.push([i, R(i)]); for (let e = 0; e < n; e++) { const u = R(n), v = R(n); if (u !== v) E.push([u, v]); }
      ok(C.kargerMinCut(n, E).cut === brute(n, E), 'min cut'); }
    {
    // the post's eight towns: the smallest result is 2, and about 21.6 percent of the attempts find it
    const E = []; for (const g of [[0, 1, 2, 3], [4, 5, 6, 7]]) g.forEach((u, i) => g.slice(i + 1).forEach(v => E.push([u, v]))); E.push([1, 4], [3, 6]);
    let hit = 0; const N = 20000; for (let t = 0; t < N; t++) { const c = C.kargerOnce(8, E).cut; ok(c >= 2, 'never too small'); if (c === 2) hit++; }
    ok(E.length === 14 && Math.abs(hit / N - 0.21585) < 0.015, 'eight towns ' + hit / N);
    }
};
