'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let graphs = 0, maxRounds = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 1 + R(8), E = [];
        for (let e = 0; e < R(14); e++) E.push([R(n), R(n), R(t % 3 ? 10 : 3)]);
        // brute force: every subset of edges that is a spanning forest with the most edges, lightest weight
        const comps = (() => { const d = C.makeDSU(n); let c = n; for (const [u, v] of E) if (d.union(u, v)) c--; return c; })();
        let best = Infinity;
        for (let mask = 0; mask < 1 << E.length; mask++) {
            let cnt = 0, w = 0; const d = C.makeDSU(n); let okTree = true;
            for (let i = 0; i < E.length && okTree; i++) if (mask >> i & 1) { cnt++; w += E[i][2]; if (!d.union(E[i][0], E[i][1])) okTree = false; }
            if (okTree && cnt === n - comps && w < best) best = w;
        }
        const k = C.kruskal(n, E), p = C.prim(n, E), b = C.boruvka(n, E);
        ok(k.weight === best && p.weight === best && b.weight === best, 'weight ' + JSON.stringify([E, best, k.weight, p.weight, b.weight]));
        ok(k.tree.join() === p.tree.join() && k.tree.join() === b.tree.join(), 'the same tree with index tie-breaking');
        ok(k.tree.length === n - comps, 'spanning forest');
        maxRounds = Math.max(maxRounds, b.rounds);
        // second best: brute force over all spanning trees of a connected graph
        if (comps === 1 && E.length <= 12) {
            const ws = [];
            for (let mask = 0; mask < 1 << E.length; mask++) { let cnt = 0, w = 0, good = true; const d = C.makeDSU(n); for (let i = 0; i < E.length && good; i++) if (mask >> i & 1) { cnt++; w += E[i][2]; if (!d.union(E[i][0], E[i][1])) good = false; } if (good && cnt === n - 1) ws.push(w); }
            ws.sort((x, y) => x - y);
            if (ws.length > 1) ok(C.secondBest(n, E) === ws[1], 'second best ' + C.secondBest(n, E) + ' ' + ws[1]);
        }
        graphs++;
    }
    // larger: Boruvka rounds stay logarithmic; the three agree on 20,000 vertices
    const n = 20000, E = []; for (let i = 1; i < n; i++) E.push([i, R(i), R(1e6)]); for (let i = 0; i < 4 * n; i++) E.push([R(n), R(n), R(1e6)]);
    const k = C.kruskal(n, E), p = C.prim(n, E), b = C.boruvka(n, E);
    ok(k.weight === p.weight && k.weight === b.weight && b.rounds <= 16, 'large ' + b.rounds);
    return 'Kruskal, Prim and Boruvka found the minimum spanning forest weight that brute force over edge subsets found, and the same tree, on ' + graphs + ' random multigraphs with ties and loops; the second-best tree matched brute force; on 20,000 vertices and 100,000 edges all three agreed and Boruvka needed ' + b.rounds + ' rounds; Kruskal stopped after looking at ' + k.looked.toLocaleString('en-US') + ' of the edges';
};
