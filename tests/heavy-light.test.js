'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const randomTree = (n, deep) => { const adj = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) { const p = deep ? Math.max(0, v - 1 - R(3)) : R(v); adj[p].push(v); adj[v].push(p); } return adj; };
    let worstRanges = 0, worstN = 0;
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(200), adj = randomTree(n, R(2) === 1), H = C.buildHLD(adj, R(n));
        ok(new Set(H.pos).size === n && H.pos.every(p => p >= 0 && p < n), 'positions are a permutation');
        for (let v = 0; v < n; v++) if (H.heavy[v] >= 0) ok(H.pos[H.heavy[v]] === H.pos[v] + 1 && H.head[H.heavy[v]] === H.head[v], 'chains are contiguous');
        // light edges on a root path: at most log2 n
        for (let v = 0; v < n; v++) { let light = 0; for (let u = v; H.parent[u] >= 0; u = H.parent[u]) if (H.heavy[H.parent[u]] !== u) light++; ok(light <= Math.log2(n), 'light edges ' + light + ' for n = ' + n); }
        const val = Array.from({ length: n }, () => R(1000) - 500), T = new C.SegTree(n);
        val.forEach((x, v) => T.set(H.pos[v], x));
        const path = (u, v) => { const a = []; const anc = new Set(); for (let x = u; x >= 0; x = H.parent[x]) anc.add(x); let w = v; const b = []; while (!anc.has(w)) { b.push(w); w = H.parent[w]; } for (let x = u; x !== w; x = H.parent[x]) a.push(x); return [...a, w, ...b.reverse()]; };
        for (let q = 0; q < 30; q++) {
            if (R(3) === 0) { const v = R(n); val[v] = R(1000) - 500; T.set(H.pos[v], val[v]); }
            const u = R(n), v = R(n), P = path(u, v), [s, m] = C.pathQuery(H, T, u, v), pr = C.pathRanges(H, u, v);
            ok(s === P.reduce((a, x) => a + val[x], 0) && m === Math.max(...P.map(x => val[x])), 'path query');
            ok(pr.ranges.reduce((a, [l, r]) => a + r - l + 1, 0) === P.length && pr.lca === P.find(x => H.depth[x] === Math.min(...P.map(y => H.depth[y]))), 'ranges cover the path, lca');
            if (pr.ranges.length > worstRanges) { worstRanges = pr.ranges.length; worstN = n; }
        }
    }
    {
    // the post's nine villages: the row, and the stretches from H to I
    const V = 'ABCDEFGHI', nb = Array.from({ length: 9 }, () => []); for (const e of ['AB', 'AC', 'BD', 'BE', 'DF', 'DG', 'FH', 'CI']) { const [a, b] = [...e].map(x => V.indexOf(x)); nb[a].push(b); nb[b].push(a); }
    const riv = C.buildHLD(nb, 0), rowOf = [...V].sort((a, b) => riv.pos[V.indexOf(a)] - riv.pos[V.indexOf(b)]).join(''); ok(rowOf === 'ABDFHGECI' && JSON.stringify(C.pathRanges(riv, 7, 8).ranges) === '[[7,8],[0,4]]', 'nine villages ' + rowOf);
    }
    return 'path sums and maxima with updates match brute force on 300 random trees; at most log2 n light edges on every root path; the most ranges for one path was ' + worstRanges + ' (n = ' + worstN + ')';
};
