'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: every set of n - 1 edges that connects all vertices (undirected), or in which every vertex but the
    // root has exactly one edge in and the root is reached by all (directed)
    const choose = (m, k, f) => { const pick = []; const go = i => { if (pick.length === k) { f(pick); return; } for (let j = i; j < m; j++) { pick.push(j); go(j + 1); pick.pop(); } }; go(0); };
    const bruteTrees = (n, E) => {
        let c = 0n;
        choose(E.length, n - 1, pick => {
            const p = [...Array(n).keys()], find = x => p[x] === x ? x : (p[x] = find(p[x]));
            let w = 1n, okTree = true;
            for (const i of pick) { const [u, v, x = 1] = E[i]; const a = find(u), b = find(v); if (a === b) { okTree = false; break; } p[a] = b; w *= BigInt(x); }
            if (okTree) c += w;
        });
        return n <= 1 ? 1n : c;
    };
    const bruteArbs = (n, E, r) => {
        let c = 0n;
        choose(E.length, n - 1, pick => {
            const into = new Array(n).fill(-1);
            for (const i of pick) { const [u, v] = E[i]; if (v === r || into[v] >= 0 || u === v) return; into[v] = u; }
            for (let v = 0; v < n; v++) { let x = v, steps = 0; while (x !== r && steps <= n) { x = into[x]; steps++; if (x < 0) return; } if (x !== r) return; }
            c++;
        });
        return n <= 1 ? 1n : c;
    };
    let count = 0, nonzero = 0, arbs = 0;
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(6), E = [], weighted = t % 3 === 0;
        const m = R(10);
        for (let i = 0; i < m; i++) { const u = R(n), v = R(n); E.push(weighted ? [u, v, 1 + R(4)] : [u, v]); }   // multigraphs and loops allowed
        const tr = bruteTrees(n, E);
        ok(C.countSpanningTrees(n, E) === tr, 'trees n=' + n + ' ' + JSON.stringify(E));
        if (n > 2 && tr > 0n) nonzero++;
        if (!weighted) {
            ok(C.countSpanningTreesMod(n, E) === Number(bruteTrees(n, E) % BigInt(C.P)), 'mod P');
            const r = R(n);
            const ar = bruteArbs(n, E, r); if (n > 2 && ar > 0n) arbs++;
            ok(C.countArborescences(n, E, r) === ar, 'arborescences n=' + n + ' root ' + r + ' ' + JSON.stringify(E));
        }
        count++;
    }
    ok(nonzero > 60 && arbs > 15, 'enough connected cases: ' + nonzero + ' ' + arbs);
    // Cayley: n^(n-2) for complete graphs; cycles n; complete bipartite m^(n-1) n^(m-1); 3D grid against mod P
    const K = n => { const E = []; for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) E.push([u, v]); return E; };
    for (let n = 2; n <= 12; n++) ok(C.countSpanningTrees(n, K(n)) === BigInt(n) ** BigInt(n - 2), 'Cayley ' + n);
    ok(C.countSpanningTrees(9, [...Array(9).keys()].map(i => [i, (i + 1) % 9])) === 9n, 'cycle');
    const Kmn = []; for (let a = 0; a < 4; a++) for (let b = 4; b < 9; b++) Kmn.push([a, b]);
    ok(C.countSpanningTrees(9, Kmn) === 4n ** 4n * 5n ** 3n, 'K4,5');
    const K30 = K(30);
    ok(C.countSpanningTrees(30, K30) === 30n ** 28n && C.countSpanningTreesMod(30, K30) === Number(30n ** 28n % BigInt(C.P)), 'K30 exact and mod P');
    // edge shares: every edge of K_n is in 2/n of the trees (effective resistance 2/n); a bridge in all of them
    ok(C.edgeShares(6, K(6)).every(x => Math.abs(x - 2 / 6) < 1e-5), 'K6 shares');
    const sh = C.edgeShares(4, [[0, 1], [1, 2], [2, 0], [2, 3]]);
    ok(Math.abs(sh[3] - 1) < 1e-9 && sh.slice(0, 3).every(x => Math.abs(x - 2 / 3) < 1e-5), 'bridge share');
    {
    // the post's four villages: 8 plans, 3 without the road a-b and 5 with it, whichever village is struck out
    const E4 = [[0, 1], [1, 2], [2, 3], [3, 0], [0, 2]], T4 = C.laplacian(4, E4, false);
    ok(C.countSpanningTrees(4, E4) === 8n && [0, 1, 2, 3].every(r => C.detBareiss(C.minor(T4, r)) === 8n) && C.countSpanningTrees(4, E4.slice(1)) === 3n && Math.abs(C.edgeShares(4, E4)[0] - 5 / 8) < 1e-12, 'four villages');
    }
    return 'spanning trees (weighted and multigraphs), counts mod P and arborescences equal to brute force over edge subsets on ' + count + ' random graphs (' + nonzero + ' with 3 or more vertices and some tree, ' + arbs + ' with some arborescence); Cayley n^(n-2) up to 30, cycles, K(4,5); edge shares 2/n in K_n and 1 for a bridge';
};
