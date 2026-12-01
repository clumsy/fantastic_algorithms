'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: explicit adjacency, BFS for paths
    const pathOf = (adj, u, v) => { const prev = new Map([[u, -1]]), q = [u]; while (q.length) { const x = q.shift(); if (x === v) break; for (const y of adj[x]) if (!prev.has(y)) { prev.set(y, x); q.push(y); } }
        if (!prev.has(v)) return null; const p = []; for (let x = v; x !== -1; x = prev.get(x)) p.push(x); return p; };
    for (let t = 0; t < 120; t++) {
        const n = 2 + R(14), vals = Array.from({ length: n }, () => R(10)), L = new C.LinkCut(n, vals), adj = Array.from({ length: n }, () => new Set());
        for (let op = 0; op < 150; op++) {
            const u = R(n), v = R(n), r = Math.random();
            if (r < 0.4 && u !== v) { const can = pathOf(adj, u, v) === null; ok(L.link(u, v) === can, 'link'); if (can) { adj[u].add(v); adj[v].add(u); } }
            else if (r < 0.6) { const e = adj[u].has(v); ok(L.cut(u, v) === e, 'cut'); if (e) { adj[u].delete(v); adj[v].delete(u); } }
            else if (r < 0.7) { const x = R(10); vals[u] = x; L.setValue(u, x); }
            else { const p = pathOf(adj, u, v); ok(L.connected(u, v) === (p !== null), 'connected'); if (p) ok(L.pathSum(u, v) === p.reduce((s, x) => s + vals[x], 0), 'path sum'); }
        }
    }
};
