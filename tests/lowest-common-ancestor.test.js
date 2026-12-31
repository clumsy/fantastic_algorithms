'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const naive = (parent, u, v) => { const anc = new Set(); for (let x = u; x >= 0; x = parent[x]) anc.add(x); for (let x = v; x >= 0; x = parent[x]) if (anc.has(x)) return x; return -1; };
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(40), order = Array.from({ length: n }, (_, i) => i).sort(() => Math.random() - 0.5), parent = new Array(n).fill(-1);
        for (let i = 1; i < n; i++) parent[order[i]] = order[t % 3 === 0 ? i - 1 : R(i)];   // some trees are long paths
        const L = new C.LCALifting(parent), E = new C.LCAEuler(parent);
        ok(E.tour.length === 2 * n - 1, 'tour length');
        for (let q = 0; q < 30; q++) { const u = R(n), v = R(n), w = naive(parent, u, v); ok(L.lca(u, v) === w && E.lca(u, v) === w, 'lca ' + u + ' ' + v); }
    }
    for (let t = 0; t < 200; t++) {
        const a = Array.from({ length: 1 + R(50) }, () => R(100)), S = new C.SparseTable(a), l = R(a.length), r = l + R(a.length - l);
        ok(S.query(l, r) === Math.min(...a.slice(l, r + 1)), 'rmq');
    }
    const n = 200000, parent = Array.from({ length: n }, (_, i) => i - 1);          // a path: depth n - 1
    const L = new C.LCALifting(parent), E = new C.LCAEuler(parent), tr = [];
    ok(L.lca(n - 1, 5, tr) === 5 && E.lca(n - 1, 5) === 5, 'deep path');
    {
    // the post's family
    const mothers = [-1, 0, 0, 1, 1, 2, 2, 3, 3, 4, 6, 6, 7, 10, 12, 13], jumps = [], fam = new C.LCALifting(mothers);
    ok(fam.lca(14, 9, jumps) === 1 && jumps.map(j => j.slice(1, -1).join()).join('|') === '14,7|7,3,9,4' && new C.LCAEuler(mothers).lca(14, 9) === 1, 'cousins ' + JSON.stringify(jumps));
    }
    return 'a path of 200,000 vertices: ' + tr.length + ' lifts for one query';
};
