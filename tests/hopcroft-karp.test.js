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
    for (let t = 0; t < 200; t++) {                // the step-through finds a matching of the same size
        const nL = 1 + R(9), nR = 1 + R(9), adj = Array.from({ length: nL }, () => [...new Set(Array.from({ length: R(4) }, () => R(nR)))]);
        const s = C.hopcroftKarpSteps(nL, nR, adj), last = s.frames[s.frames.length - 1];
        ok(s.size === C.hopcroftKarp(nL, nR, adj).size && last.size === s.size, 'steps: same size');
        last.matchL.forEach((v, u) => { if (v >= 0) ok(adj[u].includes(v) && last.matchR[v] === u, 'steps: consistent'); });
        s.frames.filter(f => f.line === 3).forEach(f => { ok(f.path.length >= 1 && f.path.every(([u, v]) => adj[u].includes(v)), 'path edges exist'); ok(f.path.slice(1).every(([u], i) => f.matchL[f.path[i][0]] === f.path[i][1] && u !== f.path[i][0]), 'path alternates'); });
    }
    const n = 2000, adj = Array.from({ length: n }, (_, u) => [u, (u + 1) % n, (u * 7 + 3) % n]), st = { phases: 0 };
    ok(C.hopcroftKarp(n, n, adj, st).size === n && st.phases <= 2 * Math.sqrt(2 * n), 'phases ' + st.phases);
    return st.phases + ' phases for 2000 + 2000 vertices';
    {
    // the post's helpers: 0 bar, 1 grill, 2 music, 3 door, 4 dishes; and the three who prove it
    const party = [[0, 1], [0], [1, 2, 4], [2], [3]], stp = { phases: 0 }, m = C.hopcroftKarp(5, 5, party, stp);
    ok(m.size === 5 && stp.phases === 2 && m.matchL.join() === '1,0,4,2,3', 'five helpers ' + m.matchL);
    const three = [[0], [0], [0, 1]], m3 = C.hopcroftKarp(3, 2, three), cv = C.vertexCover(3, three, m3.matchL, m3.matchR);
    ok(m3.size === 2 && cv.left.join() === '2' && cv.right.join() === '0', 'the bar and Cleo');
    }
};
