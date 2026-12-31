'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(14), adj = Array.from({ length: n }, () => []);
        for (let e = 0; e < R(3 * n); e++) adj[R(n)].push(R(n));
        const reach = Array.from({ length: n }, (_, i) => { const r = new Uint8Array(n); r[i] = 1; const q = [i]; while (q.length) { const x = q.pop(); for (const y of adj[x]) if (!r[y]) { r[y] = 1; q.push(y); } } return r; });
        const { comps } = C.tarjanSCC(n, adj), { id, edges } = C.condensation(n, adj, comps);
        ok(comps.reduce((s, c) => s + c.length, 0) === n, 'partition');
        for (let a = 0; a < n; a++) for (let b = 0; b < n; b++) ok((id[a] === id[b]) === !!(reach[a][b] && reach[b][a]), 'same component iff mutually reachable');
        for (const [x, y] of edges) ok(x > y, 'reverse topological order');
        const fr = C.tarjanSteps(n, adj), last = fr[fr.length - 1];
        ok(!n || (last.comp.every(c => c >= 0) && new Set(last.comp).size === comps.length), 'steps end with the same components');
    }
    const n = 200000, adj = Array.from({ length: n }, (_, i) => [(i + 1) % n]);
    ok(C.tarjanSCC(n, adj).comps.length === 1, 'deep cycle without stack overflow');
    {
    // the post's eight places: a to h are 0 to 7
    const town = [[1], [2], [0, 3], [4], [5, 6], [3, 7], [7], [6]], got = C.tarjanSCC(8, town);
    ok(got.comps.map(c => c.slice().sort().join('')).join('|') === '67|345|012' && [...got.index].join() === '0,1,2,3,4,5,7,6' && [...got.low].join() === '0,0,0,3,3,3,6,6', 'eight places ' + got.index + ' ' + got.low);
    }
};
