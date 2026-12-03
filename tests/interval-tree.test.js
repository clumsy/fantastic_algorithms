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
    return '1e5 intervals: depth ' + d + ', ' + (st.nodes / 1000).toFixed(1) + ' nodes per query';
};
