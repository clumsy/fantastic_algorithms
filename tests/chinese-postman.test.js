'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let count = 0, doubled = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 2 + R(7), edges = [];
        for (let v = 1; v < n; v++) edges.push([R(v), v, R(10)]);       // a random tree keeps it connected
        while (edges.length < n - 1 + R(7) && edges.length < 13) { const u = R(n), v = R(n); if (u !== v) edges.push([u, v, R(10)]); }
        const r = C.chinesePostman(n, edges), info = 'n=' + n + ' ' + JSON.stringify(edges);
        ok(r.cost === C.postmanBrute(n, edges), 'not the least: ' + info + ' got ' + r.cost);
        // the walk is closed, follows edges, uses each one at least once and has one step per edge and copy
        const W = r.walk, isEdge = (a, b) => edges.some(([u, v]) => (u === a && v === b) || (u === b && v === a));
        ok(W[0] === W[W.length - 1], 'not closed; ' + info);
        for (let k = 0; k + 1 < W.length; k++) ok(isEdge(W[k], W[k + 1]), 'walk leaves the graph; ' + info);
        ok(W.length - 1 === edges.length + r.extra.length && r.extra.length <= edges.length, 'walk length; ' + info);
        const cover = new Set(); for (let k = 0; k + 1 < W.length; k++) cover.add(Math.min(W[k], W[k + 1]) + ' ' + Math.max(W[k], W[k + 1]));
        ok(edges.every(([u, v]) => cover.has(Math.min(u, v) + ' ' + Math.max(u, v))), 'an edge is never walked; ' + info);
        doubled += r.extra.length;
        count++;
    }
    // a graph with all degrees even needs nothing extra; a path is walked twice; a disconnected one has no walk
    const sq = [[0, 1, 1], [1, 2, 2], [2, 3, 3], [3, 0, 4]];
    ok(C.chinesePostman(4, sq).cost === 10 && C.chinesePostman(4, sq).extra.length === 0, 'even degrees');
    ok(C.chinesePostman(3, [[0, 1, 2], [1, 2, 5]]).cost === 14, 'path');
    ok(C.chinesePostman(4, [[0, 1, 1], [2, 3, 1]]) === null, 'disconnected');
    {
    // the post's four crossings
    const four = C.chinesePostman(4, [[0, 1, 1], [2, 3, 1], [0, 2, 3], [1, 3, 3], [0, 3, 4], [1, 2, 4]]); ok(four.cost === 18 && four.odd.length === 4 && [...four.extra].sort().join() === '0,1', 'four crossings');
    }
    return 'least total equal to brute force over all sets of repeated edges on ' + count + ' random connected graphs with up to 8 vertices and 13 edges (' + doubled + ' edges walked twice in all); every walk closed, along edges, covering each edge';
};
