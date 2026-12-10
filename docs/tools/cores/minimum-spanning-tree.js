// BEGIN core
// Minimum spanning trees. The cut property: for any split of the vertices into two sides, a lightest edge across
// it belongs to some minimum spanning tree. Kruskal adds edges from lightest up, skipping those whose ends are
// already connected (union-find); Prim grows one tree, always taking the lightest edge leaving it (a heap);
// Boruvka lets every component take its lightest outgoing edge at once, halving the components each round.
// E: [u, v, w] undirected. Ties are broken by edge index so all three return the same tree.
function makeDSU(n) {
    const p = Int32Array.from({ length: n }, (_, i) => i), r = new Uint8Array(n);
    const find = x => { while (p[x] !== x) { p[x] = p[p[x]]; x = p[x]; } return x; };
    return { find, union(a, b) { a = find(a); b = find(b); if (a === b) return false; if (r[a] < r[b]) [a, b] = [b, a]; p[b] = a; if (r[a] === r[b]) r[a]++; return true; } };
}
const edgeLess = (E, i, j) => E[i][2] < E[j][2] || (E[i][2] === E[j][2] && i < j);
function kruskal(n, E) {
    const order = E.map((_, i) => i).sort((i, j) => E[i][2] - E[j][2] || i - j), d = makeDSU(n), tree = [];
    let weight = 0, looked = 0;
    for (const i of order) { looked++; if (d.union(E[i][0], E[i][1])) { tree.push(i); weight += E[i][2]; if (tree.length === n - 1) break; } }
    return { tree: tree.sort((a, b) => a - b), weight, components: n - tree.length, looked };
}
function prim(n, E) {                             // a minimum spanning forest, one Prim run per component
    const adj = Array.from({ length: n }, () => []); E.forEach(([u, v], i) => { adj[u].push(i); adj[v].push(i); });
    const inTree = new Uint8Array(n), tree = [], heap = [];
    const push = i => { heap.push(i); let k = heap.length - 1; while (k > 0) { const p = (k - 1) >> 1; if (!edgeLess(E, heap[k], heap[p])) break; [heap[k], heap[p]] = [heap[p], heap[k]]; k = p; } };
    const pop = () => { const top = heap[0], last = heap.pop(); if (heap.length) { heap[0] = last; let k = 0; for (;;) { let c = 2 * k + 1; if (c >= heap.length) break; if (c + 1 < heap.length && edgeLess(E, heap[c + 1], heap[c])) c++; if (!edgeLess(E, heap[c], heap[k])) break; [heap[k], heap[c]] = [heap[c], heap[k]]; k = c; } } return top; };
    let weight = 0;
    for (let s = 0; s < n; s++) {
        if (inTree[s]) continue;
        inTree[s] = 1; adj[s].forEach(push);
        while (heap.length) {
            const i = pop(), [u, v, w] = E[i], x = inTree[u] ? (inTree[v] ? -1 : v) : u;
            if (x < 0) continue;                  // both ends inside already: lazy deletion
            inTree[x] = 1; tree.push(i); weight += w; adj[x].forEach(push);
        }
    }
    return { tree: tree.sort((a, b) => a - b), weight };
}
function boruvka(n, E) {
    const d = makeDSU(n), tree = []; let weight = 0, rounds = 0, comps = n;
    for (;;) {
        const best = new Int32Array(n).fill(-1);
        E.forEach(([u, v], i) => { const a = d.find(u), b = d.find(v); if (a === b) return; if (best[a] < 0 || edgeLess(E, i, best[a])) best[a] = i; if (best[b] < 0 || edgeLess(E, i, best[b])) best[b] = i; });
        let added = 0;
        for (let c = 0; c < n; c++) { const i = best[c]; if (i >= 0 && d.union(E[i][0], E[i][1])) { tree.push(i); weight += E[i][2]; added++; comps--; } }
        rounds++;
        if (!added) break;
    }
    return { tree: tree.sort((a, b) => a - b), weight, rounds };
}
// the second-best spanning tree: swap one tree edge for one non-tree edge; for each non-tree edge (u, v), the best
// swap removes the heaviest tree edge on the tree path from u to v
function secondBest(n, E) {
    const { tree, weight } = kruskal(n, E), inT = new Set(tree), adj = Array.from({ length: n }, () => []);
    tree.forEach(i => { const [u, v, w] = E[i]; adj[u].push([v, w]); adj[v].push([u, w]); });
    let best = Infinity;
    for (let s = 0; s < n; s++) {                 // heaviest edge on the tree path from s to every vertex: one walk each
        const mx = new Array(n).fill(-Infinity), seen = new Uint8Array(n), st = [s]; seen[s] = 1;
        while (st.length) { const u = st.pop(); for (const [v, w] of adj[u]) if (!seen[v]) { seen[v] = 1; mx[v] = Math.max(mx[u], w); st.push(v); } }
        E.forEach(([u, v, w], i) => { if (!inT.has(i) && u === s && seen[v] && u !== v) best = Math.min(best, weight + w - mx[v]); });
    }
    return best;
}
// END core
