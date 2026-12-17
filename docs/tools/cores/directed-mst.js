// BEGIN core
// Minimum spanning arborescence (Chu-Liu 1965, Edmonds 1967): the cheapest set of edges by which a root reaches
// every vertex of a directed graph, one edge into each other vertex. Give every vertex its cheapest incoming edge.
// If those edges contain no cycle they are the answer. Otherwise contract a cycle into one vertex, charge each edge
// entering it the difference to the cycle edge it would replace, solve the smaller graph, and expand: the edge
// chosen into the cycle replaces one cycle edge. O(VE).
function arborescence(n, edges, root) {           // edges: [u, v, w]; returns { weight, chosen: edge indices } or null
    const solve = (n, E, root) => {               // E: { u, v, w, id } with ids into the level above
        const best = new Array(n).fill(null);
        for (const e of E) if (e.u !== e.v && e.v !== root && (!best[e.v] || e.w < best[e.v].w)) best[e.v] = e;
        for (let v = 0; v < n; v++) if (v !== root && !best[v]) return null;           // v is unreachable
        // find the cycles among the chosen edges
        const comp = new Array(n).fill(-1), seen = new Array(n).fill(-1);
        let k = 0;
        for (let s = 0; s < n; s++) {
            let v = s;
            while (v !== root && seen[v] === -1 && comp[v] === -1) { seen[v] = s; v = best[v].u; }
            if (v !== root && comp[v] === -1 && seen[v] === s) {                       // a new cycle through v
                for (let w = best[v].u; w !== v; w = best[w].u) comp[w] = k;
                comp[v] = k++;
            }
        }
        if (k === 0) return best.filter(Boolean).map(e => e.id);
        const cyc = k;
        for (let v = 0; v < n; v++) if (comp[v] === -1) comp[v] = k++;                   // every other vertex alone
        const E2 = [];
        E.forEach((e, i) => {
            if (comp[e.u] === comp[e.v]) return;
            const into = comp[e.v] < cyc ? e.w - best[e.v].w : e.w;                     // pay only the difference
            E2.push({ u: comp[e.u], v: comp[e.v], w: into, id: i });
        });
        const sub = solve(k, E2, comp[root]);
        if (!sub) return null;
        const chosen = new Set(), entered = new Set();
        for (const i of sub) { chosen.add(E[i].id); if (comp[E[i].v] < cyc) entered.add(E[i].v); }
        for (let v = 0; v < n; v++) if (comp[v] < cyc && !entered.has(v)) chosen.add(best[v].id);   // keep the rest of each cycle
        return [...chosen];
    };
    const chosen = solve(n, edges.map(([u, v, w], i) => ({ u, v, w, id: i })), root);
    if (!chosen) return null;
    return { weight: chosen.reduce((s, i) => s + edges[i][2], 0), chosen: chosen.sort((a, b) => a - b) };
}
// END core
