'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const key = a => a.map(([x, y, i]) => i).sort((p, q) => p - q).join();
    for (let t = 0; t < 300; t++) {
        const n = R(40), g = t % 2 ? 10 : 1000;
        const iv = Array.from({ length: n }, (_, i) => { const a = R(g), b = a + R(g / 2 | 0 || 1); return [a, b, i]; });
        const T = C.intervalTree(iv);
        for (let q = 0; q < 30; q++) {
            const x = R(g + 5) - 2;
            ok(key(C.stab(T, x)) === key(iv.filter(([a, b]) => a <= x && x <= b)), 'stab ' + x);
        }
    }
    const n = 100000, iv = Array.from({ length: n }, (_, i) => { const a = Math.random() * 1e6; return [a, a + Math.random() * 1000, i]; }), T = C.intervalTree(iv);
    const d = C.treeDepth(T), st = { nodes: 0 };
    for (let q = 0; q < 1000; q++) C.stab(T, Math.random() * 1e6, [], st);
    ok(d <= 2 * Math.ceil(Math.log2(2 * n)), 'depth ' + d);
    {
    // the post's day: the three piles, and who is there at half past ten
    const day = [[8, 10, 'A'], [9, 12, 'B'], [10, 11, 'C'], [11, 14, 'D'], [13, 15, 'E'], [14, 17, 'F'], [16, 18, 'G']], T = C.intervalTree(day), st = { nodes: 0 }, ids = a => a.map(m => m[2]).join('');
    ok(T.center === 13 && ids(T.byLo) === 'DE' && T.left.center === 10 && ids(T.left.byHi) === 'BCA' && T.right.center === 17 && ids(C.stab(T, 10.5, [], st)) === 'BC' && st.nodes === 2, 'seven meetings');
    }
    return '1e5 intervals: depth ' + d + ', ' + (st.nodes / 1000).toFixed(1) + ' nodes per query';
};
