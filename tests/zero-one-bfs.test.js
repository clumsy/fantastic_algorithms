'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(12), adj = Array.from({ length: n }, () => []), E = [];
        for (let i = 0; i < R(4 * n); i++) { const e = [R(n), R(n), R(2)]; E.push(e); adj[e[0]].push([e[1], e[2]]); }
        const d = C.zeroOneBFS(n, adj, 0);
        const bf = new Array(n).fill(Infinity); bf[0] = 0;          // Bellman-Ford
        for (let k = 0; k < n; k++) for (const [u, v, w] of E) if (bf[u] + w < bf[v]) bf[v] = bf[u] + w;
        ok(d.join() === bf.join(), 'distances');
    }
    for (let t = 0; t < 200; t++) {                // the step-through ends with the same distances
        const n = 1 + R(10), adj = Array.from({ length: n }, () => []);
        for (let i = 0; i < R(3 * n); i++) adj[R(n)].push([R(n), R(2)]);
        const fr = C.zeroOneSteps(n, adj, 0), last = fr[fr.length - 1];
        ok(last.line === 6 && last.dist.join() === C.zeroOneBFS(n, adj, 0).join(), 'steps give the same distances');
    }
    const q = new C.Deque(); for (let i = 0; i < 100; i++) { if (i % 3) q.pushBack(i); else q.pushFront(i); }
    const out = []; while (q.size) out.push(q.popFront());
    const want = []; for (let i = 0; i < 100; i++) { if (i % 3) want.push(i); else want.unshift(i); }
    ok(out.join() === want.join(), 'deque order');
    // a 1000 x 1000 grid where moving within a row of equal colour is free
    const N = 1000, colour = Array.from({ length: N * N }, () => Math.random() < 0.5 ? 0 : 1), adj = Array.from({ length: N * N }, () => []);
    for (let r = 0; r < N; r++) for (let c = 0; c < N; c++) { const u = r * N + c; for (const [dr, dc] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) { const rr = r + dr, cc = c + dc; if (rr >= 0 && cc >= 0 && rr < N && cc < N) adj[u].push([rr * N + cc, colour[rr * N + cc]]); } }
    const st = { settled: 0 }, d = C.zeroOneBFS(N * N, adj, 0, st);
    {
    // the post's maze: the row after each cell that is taken, up to m, and the exit
    const plan = ['..#..', '#.#.#', '...#.'], near = Array.from({ length: 15 }, () => []);
    for (let r = 0; r < 3; r++) for (let c = 0; c < 5; c++) for (const [a, b] of [[0, 1], [1, 0], [0, -1], [-1, 0]]) if (plan[r + a] && plan[r + a][c + b]) near[r * 5 + c].push([(r + a) * 5 + c + b, plan[r + a][c + b] === '#' ? 1 : 0]);
    const told = [], cell = v => 'abcdefghijklmno'[v]; C.zeroOneSteps(15, near, 0).forEach(f => { if (f.line === 2) told.push(cell(f.u)); if (f.line) told[told.length - 1] = told[told.length - 1][0] + ':' + f.dq.map(cell).join(''); });
    ok(told.slice(0, 6).join(' ') === 'a:bf b:gfc g:lfch l:kmfch k:mfch m:fchn' && C.zeroOneBFS(15, near, 0)[14] === 1, 'the row: ' + told);
    }
    return '1000 x 1000 grid, entering a cell costs its colour: distance to the far corner ' + d[N * N - 1];
};
