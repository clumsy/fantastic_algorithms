// BEGIN core
// Line graphs. The line graph L(G) has a vertex for each edge of G, and two of them are adjacent when the edges
// share an endpoint. Recognising one: H is a line graph exactly when its edges split into cliques, one per
// vertex of G, with every vertex of H in at most two of them (Krausz, 1943), which van Rooij and Wilf (1965)
// turned into a local test: no induced claw K(1,3), and two "odd" triangles that share an edge span a K4.
// Graphs are adjacency matrices of booleans.
function lineGraph(n, edges) {                    // the line graph of G = (n vertices, edges)
    const m = edges.length, H = Array.from({ length: m }, () => new Array(m).fill(false));
    for (let i = 0; i < m; i++) for (let j = i + 1; j < m; j++) {
        const [a, b] = edges[i], [c, d] = edges[j];
        if (a === c || a === d || b === c || b === d) H[i][j] = H[j][i] = true;
    }
    return H;
}
function hasClaw(H) {                             // a vertex with three pairwise non-adjacent neighbours
    const n = H.length;
    for (let v = 0; v < n; v++) {
        const N = []; for (let u = 0; u < n; u++) if (H[v][u]) N.push(u);
        for (let i = 0; i < N.length; i++) for (let j = i + 1; j < N.length; j++) if (!H[N[i]][N[j]])
            for (let k = j + 1; k < N.length; k++) if (!H[N[i]][N[k]] && !H[N[j]][N[k]]) return true;
    }
    return false;
}
// a triangle is odd when some vertex is adjacent to an odd number (1 or 3) of its corners; in a line graph the
// edges of an odd triangle meet at one vertex of G, while an even one can also be a triangle of G
function isOddTriangle(H, a, b, c) {
    for (let x = 0; x < H.length; x++) if (x !== a && x !== b && x !== c && ((H[x][a] + H[x][b] + H[x][c]) & 1)) return true;
    return false;
}
// van Rooij and Wilf: claw-free, and two odd triangles abc and abd on a common edge have c adjacent to d. O(n^4)
function isLineGraph(H) {
    if (hasClaw(H)) return false;
    const n = H.length;
    for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) {
        if (!H[a][b]) continue;
        const odd = [];
        for (let c = 0; c < n; c++) if (c !== a && c !== b && H[a][c] && H[b][c] && isOddTriangle(H, a, b, c)) odd.push(c);
        for (let i = 0; i < odd.length; i++) for (let j = i + 1; j < odd.length; j++) if (!H[odd[i]][odd[j]]) return false;
    }
    return true;
}
// a root graph G with L(G) = H, or null: a Krausz cover found by backtracking. Each clique is a vertex of G and each
// vertex of H, an edge of G, joins the (at most two) cliques it lies in; a vertex in one clique gets a new
// endpoint of its own. Exponential in the worst case, fine for the small graphs of the demo.
function rootGraph(H) {
    const n = H.length, cliquesOf = Array.from({ length: n }, () => []), cliques = [], covered = H.map(r => r.map(() => false));
    const next = () => { for (let a = 0; a < n; a++) for (let b = a + 1; b < n; b++) if (H[a][b] && !covered[a][b]) return [a, b]; return null; };
    const go = () => {
        const e = next();
        if (!e) return true;
        const [a, b] = e;
        if (cliquesOf[a].length >= 2 || cliquesOf[b].length >= 2) return false;
        // the clique through a b: a and b, plus a set of common neighbours that are pairwise adjacent, have room for
        // another clique, and are joined to a and b by uncovered edges. Try the largest such sets first.
        const cand = [];
        for (let c = 0; c < n; c++) if (c !== a && c !== b && H[a][c] && H[b][c] && !covered[a][c] && !covered[b][c] && cliquesOf[c].length < 2) cand.push(c);
        const pick = (i, K) => {
            if (i === cand.length) {
                const members = [a, b, ...K];
                for (let x = 0; x < members.length; x++) for (let y = x + 1; y < members.length; y++) covered[members[x]][members[y]] = covered[members[y]][members[x]] = true;
                const id = cliques.length; cliques.push(members); members.forEach(v => cliquesOf[v].push(id));
                if (go()) return true;
                members.forEach(v => cliquesOf[v].pop()); cliques.pop();
                for (let x = 0; x < members.length; x++) for (let y = x + 1; y < members.length; y++) covered[members[x]][members[y]] = covered[members[y]][members[x]] = false;
                return false;
            }
            const c = cand[i];
            if (K.every(k => H[k][c] && !covered[k][c])) { K.push(c); if (pick(i + 1, K)) return true; K.pop(); }
            return pick(i + 1, K);
        };
        return pick(0, []);
    };
    if (!go()) return null;
    // vertices of G: one per clique, plus a private endpoint for every vertex of H that lies in fewer than two
    let nv = cliques.length;
    const edges = cliquesOf.map(cs => { const e = cs.slice(); while (e.length < 2) e.push(nv++); return e; });
    // two adjacent vertices of H with no clique in common would have been covered by one, so L(G) = H; check anyway
    const L = lineGraph(nv, edges);
    for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (i !== j && L[i][j] !== H[i][j]) return null;
    return { n: nv, edges };
}
// END core
