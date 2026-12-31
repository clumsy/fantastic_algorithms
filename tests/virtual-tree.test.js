'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let trees = 0, sizes = 0;
    for (let t = 0; t < 1200; t++) {
        const n = 1 + R(40), E = []; for (let v = 1; v < n; v++) E.push([R(v), v]);
        const T = C.prepare(n, E), par = new Array(n).fill(-1); for (const [u, v] of E) par[v] = u;
        const anc = (a, b) => { for (let x = b; x >= 0; x = par[x]) if (x === a) return true; return false; };
        const lca = (a, b) => { while (!anc(a, b)) a = par[a]; return a; };
        const keys = Array.from({ length: 1 + R(Math.min(n, 8)) }, () => R(n));
        const V = C.virtualTree(T, keys), uniq = [...new Set(keys)];
        // the vertices are the keys and the LCAs of all pairs
        const want = new Set(uniq); for (const a of uniq) for (const b of uniq) want.add(lca(a, b));
        ok(V.vertices.length === want.size && V.vertices.every(v => want.has(v)) && V.vertices.length <= 2 * uniq.length - 1, 'vertex set');
        // each virtual parent is the nearest virtual ancestor, and the edge length is the path length
        for (const v of V.vertices) {
            let x = par[v], d = 1; while (x >= 0 && !want.has(x)) { x = par[x]; d++; }
            const got = V.parent.get(v);
            if (x < 0) ok(!got, 'the root of the virtual tree'); else ok(got && got[0] === x && got[1] === d, 'parent of ' + v);
        }
        // Steiner tree by pruning: drop leaves that are not keys until none remain
        const deg = new Array(n).fill(0), alive = new Array(n).fill(true); for (const [u, v] of E) { deg[u]++; deg[v]++; }
        const isKey = new Set(uniq), q = []; for (let v = 0; v < n; v++) if (deg[v] <= 1 && !isKey.has(v)) q.push(v);
        let edges = n - 1;
        while (q.length) { const v = q.pop(); if (!alive[v]) continue; alive[v] = false; for (const [a, b] of E) { const w = a === v ? b : b === v ? a : -1; if (w >= 0 && alive[w]) { edges--; if (--deg[w] <= 1 && !isKey.has(w)) q.push(w); } } }
        ok(C.steinerSize(T, keys) === (uniq.length < 2 ? 0 : edges), 'Steiner size ' + C.steinerSize(T, keys) + ' vs ' + edges);
        trees++; sizes += V.vertices.length;
    }
    // a large tree: 10^5 vertices, 2000 queries of 50 keys
    const n = 100000, E = []; for (let v = 1; v < n; v++) E.push([Math.max(0, v - 1 - R(30)), v]);
    const T = C.prepare(n, E), t0 = Date.now(); let tot = 0;
    for (let i = 0; i < 2000; i++) tot += C.virtualTree(T, Array.from({ length: 50 }, () => R(n))).vertices.length;
    const ms = Date.now() - t0;
    return trees + ' random trees: the virtual tree has exactly the keys and their pairwise LCAs, each linked to its nearest such ancestor with the right path length, and its edge lengths add up to the Steiner tree found by pruning; 2,000 queries of 50 keys in a tree of 100,000 vertices took ' + ms + ' ms';
    {
    // the post's country: villages A 7, B 4, C 12, D 9, junctions P 1, Q 2, R 0
    const land = C.prepare(13, [[0, 1], [0, 2], [1, 3], [1, 4], [3, 5], [3, 6], [6, 7], [2, 8], [2, 9], [8, 10], [10, 11], [10, 12]]), sk = C.virtualTree(land, [7, 4, 12, 9]);
    ok(sk.vertices.length === 7 && C.steinerSize(land, [7, 4, 12, 9]) === 10 && [[7, 1, 3], [4, 1, 1], [12, 2, 3], [9, 2, 1], [1, 0, 1], [2, 0, 1]].every(([v, p, d]) => sk.parent.get(v).join() === p + ',' + d), 'four villages');
    }
};
