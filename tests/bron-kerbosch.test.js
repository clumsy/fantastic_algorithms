'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's party of seven: five groups, 25 looks without the clever choice and 12 with it
    const party = C.graphFromEdges(7, [[0, 1], [0, 2], [0, 3], [1, 2], [1, 3], [2, 3], [2, 4], [3, 4], [4, 5], [5, 6], [1, 6]]), looks = [{ calls: 0 }, { calls: 0 }];
    const g7 = [true, false].map((p, i) => C.bronKerbosch(party, p, looks[i]).map(g => g.map(v => 'ABCDEFG'[v]).sort().join('')).sort().join());
    ok(g7.every(g => g === 'ABCD,BG,CDE,EF,FG') && looks[0].calls === 12 && looks[1].calls === 25, 'party ' + g7 + ' ' + looks.map(l => l.calls));
    const key = cs => cs.map(c => c.slice().sort((a, b) => a - b).join(',')).sort().join('|');
    let graphs = 0, cliques = 0;
    for (let t = 0; t < 400; t++) {
        const n = 1 + R(12), p = [0.2, 0.5, 0.8][t % 3], E = [];
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (R(1000) < p * 1000) E.push([u, v]);
        const adj = C.graphFromEdges(n, E);
        // brute force: every subset that is a clique and cannot be extended
        const isClique = m => { for (let u = 0; u < n; u++) if (m >> u & 1) for (let v = u + 1; v < n; v++) if ((m >> v & 1) && !adj[u].has(v)) return false; return true; };
        const want = [];
        for (let m = 1; m < 1 << n; m++) if (isClique(m)) { let maximal = true; for (let v = 0; v < n && maximal; v++) if (!(m >> v & 1) && isClique(m | 1 << v)) maximal = false; if (maximal) want.push([...Array(n).keys()].filter(v => m >> v & 1)); }
        const a = C.bronKerbosch(adj, true), b = C.bronKerbosch(adj, false);
        ok(key(a) === key(want) && key(b) === key(want) && a.length === want.length, 'maximal cliques');
        const best = Math.max(...want.map(c => c.length));
        ok(C.maximumClique(adj).length === best, 'maximum clique');
        let mis = 0; for (let m = 0; m < 1 << n; m++) { let ind = true; for (let u = 0; u < n && ind; u++) if (m >> u & 1) for (const v of adj[u]) if (m >> v & 1) { ind = false; break; } if (ind) mis = Math.max(mis, [...Array(n).keys()].filter(v => m >> v & 1).length); }
        ok(C.maximumIndependentSet(adj).length === mis, 'independent set');
        graphs++; cliques += want.length;
    }
    // Moon-Moser graphs reach 3^(n/3)
    for (let k = 1; k <= 6; k++) ok(C.bronKerbosch(C.moonMoser(k)).length === 3 ** k, 'Moon-Moser ' + k);
    // pivoting prunes: calls on a random graph with 50 vertices
    const n = 50, E = []; for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (R(2)) E.push([u, v]);
    const adj = C.graphFromEdges(n, E), s1 = { calls: 0 }, s2 = { calls: 0 };
    const c1 = C.bronKerbosch(adj, false, s1), c2 = C.bronKerbosch(adj, true, s2);
    ok(c1.length === c2.length, 'same count');
    const mm = { calls: 0 }; C.bronKerbosch(C.moonMoser(6), true, mm);
    return graphs + ' random graphs: ' + cliques + ' maximal cliques, maximum clique and independent set match brute force; Moon-Moser graphs give 3^k cliques up to k = 6 (729, in ' + mm.calls +
        ' calls); a random 50-vertex graph with edge probability 1/2 has ' + c2.length + ' maximal cliques, found in ' + s1.calls + ' calls without a pivot and ' + s2.calls + ' with one';
};
