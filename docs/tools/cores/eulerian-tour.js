// BEGIN core
// Hierholzer's algorithm: an Eulerian tour (every edge exactly once) in O(E).
// Walk unused edges until stuck; the walk is a closed loop. Backtrack along it,
// and wherever a vertex still has unused edges, splice in another loop from there.
function eulerianTour(n, edges, directed = false, start = null) {
    const adj = Array.from({ length: n }, () => []);
    edges.forEach(([u, v], i) => { adj[u].push([v, i]); if (!directed) adj[v].push([u, i]); });
    // degree conditions: all even (undirected), or in = out everywhere (directed); a path may have two odd ends
    const deg = new Int32Array(n), indeg = new Int32Array(n);
    edges.forEach(([u, v]) => { deg[u]++; if (directed) indeg[v]++; else deg[v]++; });
    let odd = [];                                 // vertices that must be the ends of an open path
    for (let v = 0; v < n; v++) {
        const d = directed ? deg[v] - indeg[v] : deg[v] % 2;
        if (directed && Math.abs(d) > 1) return null;
        if (d === 1) odd.push(v);
    }
    if (odd.length > (directed ? 1 : 2)) return null;
    let s = start;
    if (s === null) s = odd.length ? odd[0] : (edges.length ? edges[0][0] : 0);
    const used = new Uint8Array(edges.length), ptr = new Int32Array(n), stack = [s], path = [];
    while (stack.length) {
        const v = stack[stack.length - 1];
        while (ptr[v] < adj[v].length && used[adj[v][ptr[v]][1]]) ptr[v]++;
        if (ptr[v] === adj[v].length) { path.push(stack.pop()); continue; }
        const [w, i] = adj[v][ptr[v]++];
        used[i] = 1;
        stack.push(w);
    }
    path.reverse();
    return path.length === edges.length + 1 ? path : null;     // null: no tour (wrong degrees or disconnected)
}
// Hierholzer's stack, recorded for the player. Lines: 0 take an unused edge and push
// its far end, 1 stuck: pop the vertex onto the tour
function eulerianSteps(n, edges, directed = false, start = 0) {
    const adj = Array.from({ length: n }, () => []);
    edges.forEach(([u, v], i) => { adj[u].push([v, i]); if (!directed) adj[v].push([u, i]); });
    const used = new Array(edges.length).fill(false), order = new Array(edges.length).fill(0), ptr = new Array(n).fill(0), stack = [start], tour = [], frames = [];
    let k = 0;
    while (stack.length) {
        const v = stack[stack.length - 1];
        while (ptr[v] < adj[v].length && used[adj[v][ptr[v]][1]]) ptr[v]++;
        if (ptr[v] === adj[v].length) {
            tour.push(stack.pop());
            frames.push({ line: 1, v, edge: -1, used: used.slice(), order: order.slice(), stack: stack.slice(), tour: tour.slice() });
            continue;
        }
        const [w, i] = adj[v][ptr[v]++];
        used[i] = true; order[i] = ++k; stack.push(w);
        frames.push({ line: 0, v: w, from: v, edge: i, used: used.slice(), order: order.slice(), stack: stack.slice(), tour: tour.slice() });
    }
    return frames;
}
// END core
