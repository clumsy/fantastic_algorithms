'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const proper = (n, E, col) => { const seen = Array.from({ length: n }, () => new Set()); for (let i = 0; i < E.length; i++) { const [u, v] = E[i], c = col[i]; if (c < 0 || seen[u].has(c) || seen[v].has(c)) return false; seen[u].add(c); seen[v].add(c); } return true; };
    let graphs = 0, atDelta = 0, greedyWorse = 0;
    for (let t = 0; t < 3000; t++) {
        const n = 2 + R(30), p = [0.1, 0.3, 0.7][t % 3], E = [];
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (R(1000) < p * 1000) E.push(R(2) ? [u, v] : [v, u]);
        for (let i = E.length - 1; i > 0; i--) { const j = R(i + 1); [E[i], E[j]] = [E[j], E[i]]; }
        if (!E.length) continue;
        const r = C.misraGries(n, E);
        ok(proper(n, E, r.colour), 'proper colouring');
        ok(r.colours <= r.maxDegree + 1, 'at most Delta + 1: ' + r.colours + ' for Delta ' + r.maxDegree);
        if (r.colours === r.maxDegree) atDelta++;
        const g = C.greedyEdgeColouring(n, E); ok(proper(n, E, g.colour), 'greedy proper');
        if (g.colours > r.maxDegree + 1) greedyWorse++;
        graphs++;
    }
    // the Petersen graph needs Delta + 1 = 4
    const P = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 5], [1, 6], [2, 7], [3, 8], [4, 9], [5, 7], [7, 9], [9, 6], [6, 8], [8, 5]];
    const rp = C.misraGries(10, P); ok(proper(10, P, rp.colour) && rp.colours === 4, 'Petersen');
    // a large dense graph
    const n = 300, E = []; for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (R(10) < 3) E.push([u, v]);
    const t0 = Date.now(), r = C.misraGries(n, E), ms = Date.now() - t0;
    ok(proper(n, E, r.colour) && r.colours <= r.maxDegree + 1, 'large');
    return graphs + ' random graphs coloured properly with at most Delta + 1 colours (' + atDelta + ' with exactly Delta), where greedy needed more than Delta + 1 on ' + greedyWorse +
        '; Petersen takes 4; 300 vertices and ' + E.length + ' edges (Delta ' + r.maxDegree + ') in ' + ms + ' ms with ' + r.colours + ' colours';
    {
    // the post's four matches in a row, and five teams that all play each other
    ok(C.greedyEdgeColouring(5, [[0, 1], [1, 2], [3, 4], [2, 3]]).colours === 3 && C.misraGries(5, [[0, 1], [1, 2], [3, 4], [2, 3]]).colours <= 3, 'four matches');
    const all5 = []; for (let u = 0; u < 5; u++) for (let v = u + 1; v < 5; v++) all5.push([u, v]); ok(C.misraGries(5, all5).colours === 5, 'five teams');
    }
};
