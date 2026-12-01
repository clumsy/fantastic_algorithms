'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const kuhn = (nL, nR, adj) => { const mR = new Array(nR).fill(-1); const tryK = (u, seen) => { for (const v of adj[u]) if (!seen[v]) { seen[v] = 1; if (mR[v] < 0 || tryK(mR[v], seen)) { mR[v] = u; return true; } } return false; };
        let s = 0; for (let u = 0; u < nL; u++) if (tryK(u, new Uint8Array(nR))) s++; return s; };
    for (let t = 0; t < 400; t++) {
        const nL = 1 + R(12), nR = 1 + R(12), adj = Array.from({ length: nL }, () => [...new Set(Array.from({ length: R(4) }, () => R(nR)))]);
        const h = C.hopcroftKarp(nL, nR, adj);
        ok(h.size === kuhn(nL, nR, adj), 'maximum');
        h.matchL.forEach((v, u) => { if (v >= 0) ok(adj[u].includes(v) && h.matchR[v] === u, 'consistent'); });
        const cov = C.vertexCover(nL, adj, h.matchL, h.matchR), L = new Set(cov.left), Rr = new Set(cov.right);
        ok(cov.left.length + cov.right.length === h.size, 'Konig: cover size = matching size');
        adj.forEach((vs, u) => vs.forEach(v => ok(L.has(u) || Rr.has(v), 'cover covers every edge')));
    }
    const n = 2000, adj = Array.from({ length: n }, (_, u) => [u, (u + 1) % n, (u * 7 + 3) % n]), st = { phases: 0 };
    ok(C.hopcroftKarp(n, n, adj, st).size === n && st.phases <= 2 * Math.sqrt(2 * n), 'phases ' + st.phases);
    return st.phases + ' phases for 2000 + 2000 vertices';
};
