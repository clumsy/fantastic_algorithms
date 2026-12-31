'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const bfs = (n, E, skip, s, t) => {                // shortest path s..t avoiding edge skip
        const d = new Array(n).fill(-1); d[s] = 0; const q = [s];
        for (let i = 0; i < q.length; i++) E.forEach(([a, b], j) => { if (j === skip) return; for (const [x, y] of [[a, b], [b, a]]) if (x === q[i] && d[y] < 0) { d[y] = d[x] + 1; q.push(y); } });
        return d[t];
    };
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(10), E = [];
        for (let i = 0; i < R(2 * n); i++) { const u = R(n), v = R(n); if (u !== v) E.push([u, v]); }
        let best = Infinity;
        E.forEach(([u, v], i) => { const d = bfs(n, E, i, u, v); if (d >= 0) best = Math.min(best, d + 1); });
        const r = C.shortestCycle(n, E);
        ok(r.length === best, 'girth ' + r.length + ' vs ' + best);
        if (r.cycle) {
            ok(r.cycle.length === best && new Set(r.cycle).size === best, 'simple cycle of that length');
            for (let i = 0; i < r.cycle.length; i++) { const x = r.cycle[i], y = r.cycle[(i + 1) % r.cycle.length]; ok(E.some(([a, b]) => (a === x && b === y) || (a === y && b === x)), 'cycle edges exist'); }
        }
    }
    // Petersen graph: girth 5
    const P = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 5], [1, 6], [2, 7], [3, 8], [4, 9], [5, 7], [7, 9], [9, 6], [6, 8], [8, 5]];
    ok(C.shortestCycle(10, P).length === 5, 'Petersen');
    {
    // the post's six villages, with and without the road from B to D
    const ringE = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0]], short6 = C.shortestCycle(6, [...ringE, [1, 3]]);
    ok(short6.length === 3 && short6.cycle.slice().sort().join() === '1,2,3' && C.shortestCycle(6, ringE).length === 6, 'six villages');
    }
};
