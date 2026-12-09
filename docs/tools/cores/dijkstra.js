// BEGIN core
// Dijkstra's single-source shortest paths for non-negative edge weights. adj[u] holds [v, w] pairs. Vertices are
// settled in order of distance: the unsettled vertex with the smallest tentative distance cannot be improved, since
// any other route to it leaves the settled set through a vertex that is at least as far and adds weights >= 0.
// Two versions: a binary heap with lazy deletion (a vertex may sit in the heap several times; stale entries are
// skipped when popped), O(E log V); and an array scan for the closest vertex, O(V^2), better for dense graphs.
function heapPush(h, item) {                      // min-heap of [dist, vertex] in an array
    h.push(item);
    let i = h.length - 1;
    while (i > 0) { const p = (i - 1) >> 1; if (h[p][0] <= h[i][0]) break; const t = h[p]; h[p] = h[i]; h[i] = t; i = p; }
}
function heapPop(h) {
    const top = h[0], last = h.pop();
    if (h.length) {
        h[0] = last;
        let i = 0;
        for (;;) {
            let c = 2 * i + 1;
            if (c >= h.length) break;
            if (c + 1 < h.length && h[c + 1][0] < h[c][0]) c++;
            if (h[c][0] >= h[i][0]) break;
            const t = h[c]; h[c] = h[i]; h[i] = t; i = c;
        }
    }
    return top;
}
function dijkstra(n, adj, s, trace) {
    for (let u = 0; u < n; u++) for (const [, w] of adj[u]) if (!(w >= 0)) throw new Error('Dijkstra needs non-negative weights');
    const dist = new Array(n).fill(Infinity), parent = new Array(n).fill(-1), done = new Uint8Array(n), order = [];
    const h = []; dist[s] = 0; heapPush(h, [0, s]);
    let pushes = 1, stale = 0;
    while (h.length) {
        const [d, u] = heapPop(h);
        if (done[u]) { stale++; continue; }       // an old entry for a vertex already settled at a smaller distance
        done[u] = 1; order.push(u);
        const relaxed = [];
        for (const [v, w] of adj[u]) {
            if (d + w < dist[v]) { dist[v] = d + w; parent[v] = u; heapPush(h, [dist[v], v]); pushes++; relaxed.push(v); }
        }
        if (trace) trace.push({ u, d, relaxed, dist: dist.slice(), parent: parent.slice(), heap: h.length });
    }
    return { dist, parent, order, pushes, stale };
}
function dijkstraArray(n, adj, s) {              // O(V^2): scan for the closest unsettled vertex
    const dist = new Array(n).fill(Infinity), parent = new Array(n).fill(-1), done = new Uint8Array(n);
    dist[s] = 0;
    for (let k = 0; k < n; k++) {
        let u = -1;
        for (let v = 0; v < n; v++) if (!done[v] && dist[v] < Infinity && (u < 0 || dist[v] < dist[u])) u = v;
        if (u < 0) break;
        done[u] = 1;
        for (const [v, w] of adj[u]) if (dist[u] + w < dist[v]) { dist[v] = dist[u] + w; parent[v] = u; }
    }
    return { dist, parent };
}
// the same loop without the weight check, to show what a negative edge does: a vertex settled too early is never
// revisited, so its distance (and everything computed from it) can be wrong
function dijkstraUnchecked(n, adj, s) {
    const dist = new Array(n).fill(Infinity), done = new Uint8Array(n), h = [];
    dist[s] = 0; heapPush(h, [0, s]);
    while (h.length) {
        const [d, u] = heapPop(h);
        if (done[u]) continue;
        done[u] = 1;
        for (const [v, w] of adj[u]) if (!done[v] && d + w < dist[v]) { dist[v] = d + w; heapPush(h, [dist[v], v]); }
    }
    return dist;
}
function pathTo(parent, s, t) {                  // the shortest path s .. t from the parent pointers, or null
    if (s !== t && parent[t] < 0) return null;
    const p = [t];
    while (p[p.length - 1] !== s) p.push(parent[p[p.length - 1]]);
    return p.reverse();
}
function weightedAdj(n, E, directed) {           // E: [u, v, w]
    const adj = Array.from({ length: n }, () => []);
    for (const [u, v, w] of E) { adj[u].push([v, w]); if (!directed) adj[v].push([u, w]); }
    return adj;
}
// END core
