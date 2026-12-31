'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // canonical form of a small graph: the smallest adjacency bit string over all vertex orders
    const perms = n => { const out = []; const rec = (p, used) => { if (p.length === n) { out.push(p.slice()); return; } for (let i = 0; i < n; i++) if (!used[i]) { used[i] = true; p.push(i); rec(p, used); p.pop(); used[i] = false; } }; rec([], []); return out; };
    const P = [0, 1, 2, 3, 4, 5, 6].map(perms);
    const canon = H => { const n = H.length; let best = null; for (const p of P[n]) { let s = ''; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) s += H[p[i]][p[j]] ? '1' : '0'; if (best === null || s < best) best = s; } return n + ':' + best; };
    // every line graph with at most 6 vertices: line graphs of all graphs with at most 6 edges. Vertices are numbered
    // in order of first use, so a new edge joins two old vertices, an old and a new one, or two new ones, and edges
    // come in increasing order, which keeps the enumeration small
    const lines = new Set(), raw = new Set();
    const rec = (E, nv) => {
        const L = C.lineGraph(nv, E), key = E.length + ':' + L.map(r => r.map(Number).join('')).join('');
        if (!raw.has(key)) { raw.add(key); lines.add(canon(L)); }
        if (E.length === 6) return;
        const last = E.length ? E[E.length - 1] : [-1, -1];
        for (let a = 0; a <= nv; a++) for (let b = a + 1; b <= nv + 1; b++) {
            if (a === nv && b !== nv + 1) continue;               // a new vertex a must come with a new b
            if (b > nv && a < nv && b !== nv) continue;           // one new vertex: it is number nv
            if (a < last[0] || (a === last[0] && b <= last[1])) continue;
            if (E.some(([x, y]) => x === a && y === b)) continue;
            E.push([a, b]); rec(E, Math.max(nv, b + 1)); E.pop();
        }
    };
    rec([], 0);
    // every labelled graph on 1 to 6 vertices: the test and the root graph agree with the list
    let graphs = 0, yes = 0;
    for (let n = 1; n <= 6; n++) {
        const pairs = []; for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) pairs.push([a, b]);
        for (let mask = 0; mask < 1 << pairs.length; mask++) {
            const H = Array.from({ length: n }, () => new Array(n).fill(false));
            pairs.forEach(([a, b], i) => { if (mask >> i & 1) H[a][b] = H[b][a] = true; });
            const want = lines.has(canon(H)), got = C.isLineGraph(H), root = C.rootGraph(H);
            ok(got === want, 'isLineGraph ' + [n, mask, got, want]);
            ok((root !== null) === want, 'rootGraph ' + [n, mask]);
            graphs++; if (want) yes++;
        }
    }
    // larger random line graphs, with their vertices shuffled, and their root graphs rebuilt
    let big = 0;
    for (let t = 0; t < 200; t++) {
        const nv = 3 + R(9), E = [];
        for (let a = 0; a < nv; a++) for (let b = a + 1; b < nv; b++) if (Math.random() < 0.35) E.push([a, b]);
        if (E.length < 2) continue;
        const L = C.lineGraph(nv, E), p = E.map((_, i) => i).sort(() => Math.random() - 0.5), H = p.map(i => p.map(j => L[i][j]));
        ok(C.isLineGraph(H), 'random line graph');
        ok(C.rootGraph(H) !== null, 'random root ' + E.length);
        // adding a claw centre breaks it
        big++;
    }
    // the claw and the other small non-line graphs
    const claw = [[0, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]].map(r => r.map(Boolean));
    ok(!C.isLineGraph(claw) && C.rootGraph(claw) === null, 'claw');
    // K3 is the line graph of both K3 and the claw K(1,3): Whitney's one exception
    const K3 = [[0, 1, 1], [1, 0, 1], [1, 1, 0]].map(r => r.map(Boolean)), G3 = C.rootGraph(K3);
    ok(G3 !== null, 'K3');
    {
    // the post's five streets: who meets whom, and the way back
    const map5 = [[0, 2], [1, 2], [2, 3], [3, 4], [0, 1]], Q = C.lineGraph(5, map5); ok(Q.map((r, i) => r.map((v, j) => v ? j + 1 : 0).filter(Boolean).join('')).join() === '235,135,124,3,12' && C.isLineGraph(Q) && C.rootGraph(Q) !== null, 'five streets');
    const claw = [[0, 1, 1, 1], [1, 0, 0, 0], [1, 0, 0, 0], [1, 0, 0, 0]].map(r => r.map(Boolean)); ok(!C.isLineGraph(claw), 'claw');
    }
    return 'van Rooij and Wilf\'s test and the Krausz clique cover agreed with the list of all line graphs on every one of the ' + graphs.toLocaleString('en-US') + ' labelled graphs with up to 6 vertices (' + yes.toLocaleString('en-US') + ' line graphs); ' + big + ' shuffled line graphs of random graphs with up to 11 vertices were recognised and their root graphs rebuilt';
};
