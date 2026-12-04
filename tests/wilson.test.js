'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const key = parent => parent.map((p, v) => p < 0 ? '' : Math.min(p, v) + '-' + Math.max(p, v)).filter(Boolean).sort().join(',');
    const isTree = (adj, parent, root) => {
        if (parent[root] !== -1) return false;
        for (let v = 0; v < adj.length; v++) { let u = v, k = 0; while (u !== root) { if (!adj[u].includes(parent[u]) || ++k > adj.length) return false; u = parent[u]; } }
        return true;
    };
    // all spanning trees of small graphs by brute force, against Kirchhoff's count
    const trees = adj => {
        const n = adj.length, E = []; adj.forEach((a, u) => a.forEach(v => { if (u < v) E.push([u, v]); }));
        const out = new Set();
        const pick = (i, chosen) => {
            if (chosen.length === n - 1) {
                const P = [...Array(n).keys()], f = x => P[x] === x ? x : (P[x] = f(P[x]));
                for (const [u, v] of chosen) { const a = f(u), b = f(v); if (a === b) return; P[a] = b; }
                out.add(chosen.map(([u, v]) => u + '-' + v).sort().join(',')); return;
            }
            for (let j = i; j < E.length; j++) pick(j + 1, [...chosen, E[j]]);
        };
        pick(0, []); return out;
    };
    let worst = 0;
    for (let t = 0; t < 12; t++) {
        const n = 3 + R(4), adj = Array.from({ length: n }, () => []);
        for (let v = 1; v < n; v++) { const u = R(v); adj[u].push(v); adj[v].push(u); }        // connected
        for (let k = 0; k < 4; k++) { const u = R(n), v = R(n); if (u !== v && !adj[u].includes(v)) { adj[u].push(v); adj[v].push(u); } }
        const all = trees(adj), count = C.countSpanningTrees(adj);
        ok(all.size === count, 'Kirchhoff ' + all.size + ' vs ' + count);
        const N = 4000 * count, freq = new Map();
        for (let s = 0; s < N; s++) { const root = R(n), { parent } = C.wilson(adj, root); ok(isTree(adj, parent, root), 'a spanning tree'); const k = key(parent); freq.set(k, (freq.get(k) || 0) + 1); }
        ok([...freq.keys()].every(k => all.has(k)) && freq.size === count, 'every tree appears');
        let chi = 0; for (const k of all) chi += ((freq.get(k) || 0) - N / count) ** 2 / (N / count);
        const z = (chi - (count - 1)) / Math.sqrt(2 * Math.max(1, count - 1));      // chi-square, normal approximation
        worst = Math.max(worst, z);
        ok(z < 5, 'uniform: chi-square z ' + z.toFixed(2) + ' over ' + count + ' trees');
    }
    const G = C.gridGraph(4, 4);
    ok(C.countSpanningTrees(G) === 100352, 'the 4 x 4 grid has 100352 spanning trees');
    const big = C.wilson(C.gridGraph(60, 40));
    ok(isTree(C.gridGraph(60, 40), big.parent, 0), 'grid tree');
    return 'random graphs: every spanning tree appears equally often (worst chi-square z ' + worst.toFixed(2) + '); the 4 x 4 grid has 100352 trees; a 60 x 40 maze took ' + big.steps + ' walk steps';
};
