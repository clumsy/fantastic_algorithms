// BEGIN core
// Dilworth's theorem: the fewest chains covering a partial order equals the size
// of its largest antichain. Fulkerson's proof is an algorithm: put each element
// on both sides of a bipartite graph with an edge u -> v when u < v; every
// matched edge links two elements of one chain, so chains = n - maximum matching.
function minChainCover(n, less) {                 // less(i, j): element i is below element j (a strict partial order)
    const adj = Array.from({ length: n }, (_, u) => { const a = []; for (let v = 0; v < n; v++) if (u !== v && less(u, v)) a.push(v); return a; });
    const matchR = new Int32Array(n).fill(-1), matchL = new Int32Array(n).fill(-1);
    const tryKuhn = (u, seen) => {                 // augmenting path from u (Kuhn's algorithm)
        for (const v of adj[u]) {
            if (seen[v]) continue;
            seen[v] = 1;
            if (matchR[v] < 0 || tryKuhn(matchR[v], seen)) { matchR[v] = u; matchL[u] = v; return true; }
        }
        return false;
    };
    let matched = 0;
    for (let u = 0; u < n; u++) if (tryKuhn(u, new Uint8Array(n))) matched++;
    // follow successors from every element that is nobody's successor
    const chains = [];
    for (let u = 0; u < n; u++) {
        if (matchR[u] >= 0) continue;
        const c = [];
        for (let v = u; v >= 0; v = matchL[v]) c.push(v);
        chains.push(c);
    }
    // a largest antichain (Kőnig): elements whose left copy is unreachable and right copy is not reached
    const visL = new Uint8Array(n), visR = new Uint8Array(n), q = [];
    for (let u = 0; u < n; u++) if (matchL[u] < 0) { visL[u] = 1; q.push(u); }
    for (let i = 0; i < q.length; i++) for (const v of adj[q[i]]) if (!visR[v]) { visR[v] = 1; const w = matchR[v]; if (w >= 0 && !visL[w]) { visL[w] = 1; q.push(w); } }
    const antichain = [];
    for (let u = 0; u < n; u++) if (visL[u] && !visR[u]) antichain.push(u);
    return { chains, antichain, matched };
}
// END core
