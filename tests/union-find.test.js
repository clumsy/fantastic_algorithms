'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (const opts of [{}, { byRank: false }, { compress: false }, { byRank: false, compress: false }]) {
        for (let t = 0; t < 100; t++) {
            const n = 1 + R(40), uf = new C.UnionFind(n, opts), comp = Array.from({ length: n }, (_, i) => i);
            for (let q = 0; q < 80; q++) {
                const a = R(n), b = R(n);
                if (R(2)) { const merged = uf.union(a, b), ca = comp[a], cb = comp[b]; ok(merged === (ca !== cb), 'union result'); for (let i = 0; i < n; i++) if (comp[i] === cb) comp[i] = ca; }
                else ok((uf.find(a) === uf.find(b)) === (comp[a] === comp[b]), 'same set');
            }
        }
    }
    // a bad sequence: naive unions build a chain, rank and compression keep finds short
    const n = 100000, hops = {};
    for (const [name, opts] of [['naive', { byRank: false, compress: false }], ['both', {}]]) {
        const uf = new C.UnionFind(n, opts);
        for (let i = 1; i < n; i++) uf.union(i - 1, i);
        uf.hops = 0; for (let q = 0; q < 2000; q++) uf.find(R(n));
        hops[name] = uf.hops / 2000;
    }
    ok(hops.both < 3, 'rank and compression keep paths short');
    return 'a chain of 100,000 unions: ' + hops.naive.toFixed(0) + ' hops per find naively, ' + hops.both.toFixed(2) + ' with rank and compression';
};
