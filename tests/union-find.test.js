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
    // broken, as in the demo: it only ever loses people, and its first loss is found
    let harmed = 0;
    for (let t = 0; t < 300; t++) {
        const n = 4 + R(12), good = new C.UnionFind(n), bad = new C.UnionFind(n, { roots: false, compress: t % 2 === 0 }); let lost = false;
        for (let q = 0; q < n; q++) {
            const a = R(n), b = R(n); good.union(a, b); bad.union(a, b);
            lost = lost || C.leftBehind(good, bad, a).length > 0;
            for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) {
                ok(bad.find(x) !== bad.find(y) || good.find(x) === good.find(y), 'broken: never joins strangers');
                ok(lost || (bad.find(x) === bad.find(y)) === (good.find(x) === good.find(y)), 'broken: right until the first loss');
            }
        }
        if (lost) harmed++;
    }
    ok(harmed > 200, 'joining the elements loses people: ' + harmed);
    const g = new C.UnionFind(8), w = new C.UnionFind(8, { roots: false }), at = [];
    for (const [a, b] of [[0, 1], [2, 3], [1, 3], [4, 5], [6, 7], [5, 7], [3, 7]]) { g.union(a, b); w.union(a, b); at.push(C.leftBehind(g, w, a).join(' ')); }
    ok(at[1] === '' && at[2] === '2' && w.parent.filter((p, i) => p === i).length === 4, 'the demo: 1 3 leaves 2 behind, four groups in the end: ' + at.join('|'));
    // a bad sequence: naive unions build a chain, rank and compression keep finds short
    const n = 100000, hops = {};
    for (const [name, opts] of [['naive', { byRank: false, compress: false }], ['both', {}]]) {
        const uf = new C.UnionFind(n, opts);
        for (let i = 1; i < n; i++) uf.union(i - 1, i);
        uf.hops = 0; for (let q = 0; q < 2000; q++) uf.find(R(n));
        hops[name] = uf.hops / 2000;
    }
    ok(hops.both < 3, 'rank and compression keep paths short');
    {
    // the post's islands A to F as 0 to 5, and the way G F D B A that is corrected
    const isl = new C.UnionFind(6, { compress: false }); for (const [a, b] of [[0, 1], [2, 3], [1, 3], [4, 5]]) isl.union(a, b);
    ok(isl.parent.join() === '0,0,0,2,4,4' && isl.find(3) === isl.find(1) && isl.find(3) !== isl.find(5), 'six islands ' + isl.parent);
    const w = new C.UnionFind(7); w.parent = [0, 0, 1, 1, 3, 3, 5]; ok(w.find(6) === 0 && w.parent.join() === '0,0,1,0,3,0,0', 'corrected ' + w.parent);
    }
    return 'a chain of 100,000 unions: ' + hops.naive.toFixed(0) + ' hops per find naively, ' + hops.both.toFixed(2) + ' with rank and compression';
};
