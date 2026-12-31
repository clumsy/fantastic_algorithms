'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's town: five walks and their areas, three streets in the lamp's strip, and the block it is in
    const V7 = [[40, 200], [150, 240], [270, 210], [330, 120], [220, 40], [100, 70], [190, 140]].map(([x, y]) => [x, 280 - y]), S10 = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [5, 6], [6, 2], [1, 6], [6, 4]];
    const town = C.planarFaces(V7, S10), names = town.faces.map((f, i) => f.map(v => 'ABCDEFG'[v]).join('') + ' ' + town.area[i]);
    ok(names.join() === 'AFEDCB -37600,ABGF 14250,BCG 5400,CDEG 12400,EFG 5550', 'the town: ' + names);
    const strips = C.buildLocator(V7, S10, town), lamp = [245, 130];
    ok(strips.slabs.length === 6 && strips.slabs[4].map(e => 'ABCDEFG'[e.u] + 'ABCDEFG'[e.v]).join() === 'BC,GC,ED' && C.locatePoint(strips, lamp) === 3, 'the lamp');
    const crosses = (a, b, c, d) => C.orient(a, b, c) * C.orient(a, b, d) < 0 && C.orient(c, d, a) * C.orient(c, d, b) < 0;
    const onOpen = (a, b, p) => C.orient(a, b, p) === 0 && Math.min(a[0], b[0]) <= p[0] && p[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= p[1] && p[1] <= Math.max(a[1], b[1]) && !(p[0] === a[0] && p[1] === a[1]) && !(p[0] === b[0] && p[1] === b[1]);
    // a random connected plane graph: greedy triangulation (shortest non-crossing edges first), then edges removed
    // at random while the graph stays connected, which leaves bigger faces and bridges
    function randomGraph(n, s) {
        const key = new Set(), P = [];
        while (P.length < n) { const p = [R(s), R(s)]; if (!key.has(p + '')) { key.add(p + ''); P.push(p); } }
        const cand = [];
        for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) cand.push([i, j, (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2]);
        cand.sort((a, b) => a[2] - b[2]);
        const E = [];
        for (const [i, j] of cand) {
            if (E.some(([u, v]) => crosses(P[i], P[j], P[u], P[v]))) continue;
            if (P.some((p, k) => k !== i && k !== j && onOpen(P[i], P[j], p))) continue;
            E.push([i, j]);
        }
        const connected = es => { const adj = P.map(() => []); es.forEach(([u, v]) => { adj[u].push(v); adj[v].push(u); }); const seen = new Set([0]), st = [0]; while (st.length) for (const w of adj[st.pop()]) if (!seen.has(w)) { seen.add(w); st.push(w); } return seen.size === n; };
        let F = E.slice();
        for (let t = 0; t < F.length * 0.6; t++) { const k = R(F.length), G = F.filter((_, i) => i !== k); if (connected(G)) F = G; }
        return { P, E: F };
    }
    const inPoly = (poly, q) => { let w = false; for (let i = 0, j = poly.length - 1; i < poly.length; j = i++) { const a = poly[i], b = poly[j]; if ((a[1] > q[1]) !== (b[1] > q[1]) && q[0] < a[0] + (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1])) w = !w; } return w; };
    let graphs = 0, faces = 0, queries = 0, inside = 0, maxDeg = 0;
    for (let t = 0; t < 300; t++) {
        const n = 3 + R(t < 200 ? 12 : 40), { P, E } = randomGraph(n, Math.ceil(Math.sqrt(n)) + 2 + R(30));
        const F = C.planarFaces(P, E);
        ok(n - E.length + F.faces.length === 2, 'Euler: V - E + F = 2 for a connected graph ' + [n, E.length, F.faces.length]);
        ok(F.area.filter(a => a <= 0).length === 1, 'exactly one outer walk');
        ok(F.faces.reduce((s, f) => s + f.length, 0) === 2 * E.length, 'every directed edge on one walk');
        ok(Math.abs(F.area.reduce((a, b) => a + b, 0)) < 1e-9, 'the areas cancel');
        const L = C.buildLocator(P, E, F);
        const bounded = F.faces.map((f, i) => i).filter(i => F.area[i] > 0);
        for (let k = 0; k < 200; k++) {
            const mx = Math.max(...P.map(p => p[0])) + 1, my = Math.max(...P.map(p => p[1])) + 1, q = [Math.random() * mx - 0.5, Math.random() * my - 0.5];
            let want = -1, best = Infinity;
            for (const i of bounded) if (inPoly(F.faces[i].map(v => P[v]), q) && F.area[i] < best) { best = F.area[i]; want = i; }
            ok(C.locatePoint(L, q) === want, 'locate ' + JSON.stringify([q, want, C.locatePoint(L, q)]));
            queries++; if (want >= 0) inside++;
        }
        graphs++; faces += F.faces.length; maxDeg = Math.max(maxDeg, ...F.adj.map(a => a.length));
    }
    ok(inside > queries / 5, 'enough queries inside faces ' + inside);
    // a square with both diagonals' halves: four triangles around a centre vertex
    const S = C.planarFaces([[0, 0], [2, 0], [2, 2], [0, 2], [1, 1]], [[0, 1], [1, 2], [2, 3], [3, 0], [0, 4], [1, 4], [2, 4], [3, 4]]);
    ok(S.faces.length === 5 && S.area.filter(a => a === 1).length === 4 && S.area.includes(-4), 'square: four triangles and the outside');
    return graphs + ' random connected plane graphs satisfied V - E + F = 2 with ' + faces + ' faces, one outer walk each and areas that cancel; ' + queries + ' point locations (' + inside + ' inside a bounded face) matched testing every face';
};
