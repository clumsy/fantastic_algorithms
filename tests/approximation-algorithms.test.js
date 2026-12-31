'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's museum: six guards where four are enough; and its masts: West, Middle, East instead of North and South
    const hall = ['BF', 'AB', 'BC', 'CD', 'DE', 'EF', 'FA', 'FG', 'GH', 'HE'].map(e => [...e].map(c => 'ABCDEFGH'.indexOf(c)));
    const post = C.matchingVertexCover(8, hall).map(v => 'ABCDEFGH'[v]).sort().join('');
    ok(post === 'BCDFGH' && C.exactVertexCover(8, hall).length === 4 && hall.every(e => e.some(v => 'BDFH'.includes('ABCDEFGH'[v]))), 'museum ' + post);
    const col = (a, b) => { const s = []; for (let c = a; c < b; c++) s.push(c, c + 7); return s; }, places = [col(0, 4), col(4, 6), col(6, 7), [0, 1, 2, 3, 4, 5, 6], [7, 8, 9, 10, 11, 12, 13]];
    ok(C.greedySetCover(14, places).join() === '0,1,2' && C.exactSetCover(14, places).length === 2, 'masts');
    ok(C.harmonic(7).toFixed(2) === '2.59' && C.harmonic(1000).toFixed(1) === '7.5' && C.harmonic(1e6).toFixed(1) === '14.4', 'the limit');
    let worstVC = 1, worstSC = 1;
    for (let t = 0; t < 300; t++) {
        const n = 2 + R(12), edges = [];
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.3) edges.push([u, v]);
        const a = C.matchingVertexCover(n, edges), opt = C.exactVertexCover(n, edges), A = new Set(a), O = new Set(opt);
        ok(edges.every(([u, v]) => A.has(u) || A.has(v)) && edges.every(([u, v]) => O.has(u) || O.has(v)), 'covers');
        ok(a.length <= 2 * opt.length, 'factor 2: ' + a.length + ' vs ' + opt.length);
        if (opt.length) worstVC = Math.max(worstVC, a.length / opt.length);
        const ne = 3 + R(12), m = 2 + R(9), sets = Array.from({ length: m }, () => [...new Set(Array.from({ length: 1 + R(5) }, () => R(ne)))]);
        const g = C.greedySetCover(ne, sets), e = C.exactSetCover(ne, sets);
        ok((g === null) === (e === null), 'feasibility');
        if (g) {
            const cov = new Set(g.flatMap(i => sets[i])); ok(cov.size === ne, 'greedy covers');
            const d = Math.max(...sets.map(s => s.length));
            ok(g.length <= C.harmonic(d) * e.length + 1e-9, 'H(d) bound ' + g.length + ' vs ' + e.length);
            worstSC = Math.max(worstSC, g.length / e.length);
        }
    }
    // the classic bad case for greedy: two rows of 7 against column blocks of 8, 4 and 2 elements
    const top = [0, 1, 2, 3, 4, 5, 6], bottom = top.map(x => x + 7), block = (a, b) => [...top.slice(a, b), ...bottom.slice(a, b)];
    const bad = [top, bottom, block(0, 4), block(4, 6), block(6, 7)];
    ok(C.greedySetCover(14, bad).length === 3 && C.exactSetCover(14, bad).length === 2, 'greedy takes 3 sets where 2 suffice');
    return 'random instances: worst ratio ' + worstVC.toFixed(2) + ' for the vertex cover, ' + worstSC.toFixed(2) + ' for greedy set cover';
};
