'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const brute = (n, E) => { const memo = new Map(); const go = mask => { if (memo.has(mask)) return memo.get(mask); let best = 0;
        for (let i = 0; i < E.length; i++) { const [u, v] = E[i]; if (u !== v && !(mask >> u & 1) && !(mask >> v & 1)) best = Math.max(best, 1 + go(mask | 1 << u | 1 << v)); }
        memo.set(mask, best); return best; }; return go(0); };
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(11), E = []; for (let e = 0; e < R(2 * n + 2); e++) E.push([R(n), R(n)]);
        const M = C.maxMatching(n, E), used = new Set();
        for (const [u, v] of M) { ok(!used.has(u) && !used.has(v), 'disjoint'); used.add(u); used.add(v); ok(E.some(([a, b]) => (a === u && b === v) || (a === v && b === u)), 'real edge'); }
        ok(M.length === brute(n, E), 'maximum');
    }
    // a 5-cycle with a tail: greedy augmenting without blossoms gets stuck
    ok(C.maxMatching(6, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 5]]).length === 3, 'blossom case');
    {
    // the post's climbers: four pairs, with one ring; and without Gus and Cleo's rope only three
    const climb = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 6], [6, 2], [3, 7]], rings = [], four = C.maxMatching(8, climb, rings);
    ok(four.map(p => p.slice().sort().join('')).sort().join() === '01,26,37,45' && rings.length >= 1, 'eight climbers ' + four.join('|'));
    }
};
