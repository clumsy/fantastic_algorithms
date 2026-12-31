'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms([...a.slice(0, i), ...a.slice(i + 1)]).map(p => [x, ...p]));
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(7), D = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => i === j ? 0 : R(4) === 0 ? Infinity : 1 + R(20)));
        const r = C.heldKarp(D);
        let best = n === 1 ? 0 : Infinity;
        for (const p of perms([...Array(n).keys()].slice(1))) { const tour = [0, ...p, 0]; let c = 0; for (let i = 0; i + 1 < tour.length; i++) c += D[tour[i]][tour[i + 1]]; best = Math.min(best, c); }
        ok(r.length === best, 'length ' + r.length + ' vs ' + best);
        if (best < Infinity && n > 1) {
            ok(r.tour.length === n + 1 && new Set(r.tour).size === n && r.tour[0] === 0 && r.tour[n] === 0, 'tour visits each city');
            let c = 0; for (let i = 0; i < n; i++) c += D[r.tour[i]][r.tour[i + 1]];
            ok(c === best, 'tour length');
        }
    }
    {
    // the post's four parcels: home, A, B, C, D
    const M = [[0, 3, 8, 4, 4], [3, 0, 5, 4, 7], [8, 5, 0, 7, 12], [4, 4, 7, 0, 6], [4, 7, 12, 6, 0]], best = C.heldKarp(M);
    ok(best.length === 25 && ['0,1,2,3,4,0', '0,4,3,2,1,0'].includes([...best.tour].join()), 'four parcels ' + best.tour);
    }
};
