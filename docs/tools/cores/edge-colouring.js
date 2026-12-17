// BEGIN core
// Edge colouring with at most Delta + 1 colours (Vizing 1964), by Misra and Gries's constructive proof (1992): colour
// the edges one at a time. For an uncoloured edge (u, v), build a fan of neighbours of u, each joined to u by an edge
// whose colour is free at the previous one; take a colour c free at u and d free at the fan's last vertex; swap c and
// d along the path of d and c edges from u; then shift the colours one step along a prefix of the fan, freeing an
// edge at the end for d. O(nm) time.
function misraGries(n, edges) {                   // returns { colour: per edge, colours: number used }
    const col = Array.from({ length: n }, () => new Map());           // col[u].get(v) = colour of edge uv
    const used = Array.from({ length: n }, () => new Map());          // used[x].get(c) = the neighbour by colour c
    const deg = new Array(n).fill(0); for (const [u, v] of edges) { deg[u]++; deg[v]++; }
    const D = Math.max(0, ...deg);
    const set = (a, b, c) => { col[a].set(b, c); col[b].set(a, c); used[a].set(c, b); used[b].set(c, a); };
    const unset = (a, b) => { const c = col[a].get(b); col[a].delete(b); col[b].delete(a); used[a].delete(c); used[b].delete(c); };
    const free = (x, c) => !used[x].has(c);
    const freeColour = x => { for (let c = 0; c <= D; c++) if (free(x, c)) return c; return -1; };
    const nbrs = Array.from({ length: n }, () => []); for (const [u, v] of edges) { nbrs[u].push(v); nbrs[v].push(u); }
    for (const [u, v] of edges) {
        if (u === v || col[u].has(v)) continue;
        // a maximal fan F = [v, f1, f2, ...]: the colour of (u, f_{i+1}) is free at f_i
        const F = [v], inF = new Set([v]);
        for (;;) {
            const last = F[F.length - 1];
            const w = nbrs[u].find(x => !inF.has(x) && col[u].has(x) && free(last, col[u].get(x)));
            if (w === undefined) break;
            F.push(w); inF.add(w);
        }
        const c = freeColour(u), d = freeColour(F[F.length - 1]);
        // invert the path from u that alternates d and c edges (it starts with d, since c is free at u)
        const path = []; let cur = u, want = d;
        while (used[cur].has(want)) { const nx = used[cur].get(want); path.push([cur, nx, want]); cur = nx; want = want === d ? c : d; }
        for (const [a, b] of path) unset(a, b);
        for (const [a, b, k] of path) set(a, b, k === d ? c : d);
        // the first fan vertex w with d free such that F[0..w] is still a fan; rotate the colours along it
        let j = 0;
        for (; j < F.length; j++) {
            if (j > 0 && !(col[u].has(F[j]) && free(F[j - 1], col[u].get(F[j])))) { j = F.length; break; }
            if (free(F[j], d)) break;
        }
        if (j >= F.length) throw new Error('no fan vertex with d free');
        for (let i = 0; i < j; i++) { const k = col[u].get(F[i + 1]); unset(u, F[i + 1]); set(u, F[i], k); }
        set(u, F[j], d);
    }
    const colour = edges.map(([u, v]) => (u === v ? -1 : col[u].get(v)));
    return { colour, colours: new Set(colour.filter(c => c >= 0)).size, maxDegree: D };
}
function greedyEdgeColouring(n, edges) {          // the smallest colour free at both ends; up to 2 Delta - 1 colours
    const used = Array.from({ length: n }, () => new Set());
    const colour = edges.map(([u, v]) => { let c = 0; while (used[u].has(c) || used[v].has(c)) c++; used[u].add(c); used[v].add(c); return c; });
    return { colour, colours: new Set(colour).size };
}
// END core
