'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let count = 0;
    for (let t = 0; t < 3000; t++) {
        const n = 1 + R(10), p = [0.2, 0.5, 0.9][t % 3], W = [3, 20, 1000][R(3)], edges = [];
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < p) edges.push([u, v, 1 + R(W)]);
        const r = C.maxWeightMatching(n, edges), b = C.maxWeightBrute(n, edges);
        const seen = new Set(); let sum = 0;
        for (const [u, v] of r.pairs) {
            ok(!seen.has(u) && !seen.has(v), 'vertex used twice'); seen.add(u); seen.add(v);
            const e = edges.filter(([a, c]) => (a === u && c === v) || (a === v && c === u)); ok(e.length, 'pair is not an edge'); sum += Math.max(...e.map(x => x[2]));
        }
        ok(sum === r.total, 'total matches the pairs');
        ok(r.total === b, 'n=' + n + ' got ' + r.total + ' brute ' + b + ' ' + JSON.stringify(edges));
        count++;
    }
    // the case greedy gets wrong: a path 1-3-1 wants the two outer edges
    ok(C.maxWeightMatching(4, [[0, 1, 2], [1, 2, 3], [2, 3, 2]]).total === 4, 'path');
    // two triangles joined by a light bridge: the bridge plus one edge of each triangle, 5 + 1 + 5
    ok(C.maxWeightMatching(6, [[0, 1, 5], [1, 2, 5], [2, 0, 5], [2, 3, 1], [3, 4, 5], [4, 5, 5], [5, 3, 5]]).total === 11, 'two triangles');
    // a larger random graph, n = 60, checked only for validity and against a greedy lower bound
    const n = 60, edges = []; for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.3) edges.push([u, v, 1 + R(100)]);
    const big = C.maxWeightMatching(n, edges);
    const used = new Set(); let greedy = 0; for (const [u, v, w] of [...edges].sort((a, b) => b[2] - a[2])) if (!used.has(u) && !used.has(v)) { used.add(u); used.add(v); greedy += w; }
    ok(big.total >= greedy, 'at least greedy');
    {
    // the post's four players and the three friends
    const four = C.maxWeightMatching(4, [[0, 1, 2], [1, 2, 3], [2, 3, 2]]), three = C.maxWeightMatching(3, [[0, 1, 1], [1, 2, 1], [0, 2, 1]]);
    ok(four.total === 4 && four.pairs.join('|') === '0,1|2,3' && three.total === 1, 'four players');
    }
    return 'equal to brute force on ' + count + ' random graphs with up to 10 vertices; on n = 60, ' + big.total + ' against greedy ' + greedy;
};
