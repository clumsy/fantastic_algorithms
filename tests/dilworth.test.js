'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(9), pts = Array.from({ length: n }, () => [R(6), R(6)]);
        const less = (i, j) => i !== j && pts[i][0] <= pts[j][0] && pts[i][1] <= pts[j][1] && (pts[i][0] < pts[j][0] || pts[i][1] < pts[j][1] || i < j);
        const { chains, antichain } = C.minChainCover(n, less);
        ok(chains.flat().sort((a, b) => a - b).join() === [...Array(n).keys()].join(), 'chains partition the elements');
        for (const c of chains) for (let i = 0; i + 1 < c.length; i++) ok(less(c[i], c[i + 1]), 'chain is increasing');
        for (const a of antichain) for (const b of antichain) ok(a === b || (!less(a, b) && !less(b, a)), 'antichain');
        ok(antichain.length === chains.length, 'Dilworth: |antichain| = #chains');
        let best = 0;                              // brute force largest antichain
        for (let m = 0; m < 1 << n; m++) { const s = [...Array(n).keys()].filter(i => m >> i & 1); if (s.every(a => s.every(b => a === b || !less(a, b)))) best = Math.max(best, s.length); }
        ok(best === chains.length, 'minimum ' + chains.length + ' vs brute ' + best);
    }
};
