// BEGIN core
// Breadth-first and depth-first search over an adjacency list. Edges are numbered so that depth-first search can
// label each one: adj[u] holds [v, edge id] pairs. Both searches are iterative, so a path of a million vertices
// does not overflow the call stack.
function buildAdj(n, E, directed) {             // E: [u, v] pairs; undirected edges go both ways with the same id
    const adj = Array.from({ length: n }, () => []);
    E.forEach(([u, v], id) => { adj[u].push([v, id]); if (!directed && u !== v) adj[v].push([u, id]); });
    return adj;
}
// BFS from s: the queue holds vertices in order of distance, at most two distances at a time, so the first time a
// vertex is seen is along a path with the fewest edges. Returns distances (-1 if unreachable), the BFS tree and
// the layers of equal distance.
function bfs(n, adj, s, trace) {
    const dist = new Array(n).fill(-1), parent = new Array(n).fill(-1), order = [], layers = [];
    const queue = [s]; dist[s] = 0;
    for (let head = 0; head < queue.length; head++) {   // an array and a head index: a queue without shift()
        const u = queue[head]; order.push(u);
        (layers[dist[u]] = layers[dist[u]] || []).push(u);
        for (const [v] of adj[u]) if (dist[v] < 0) { dist[v] = dist[u] + 1; parent[v] = u; queue.push(v); }
        if (trace) trace.push({ u, queue: queue.slice(head + 1), dist: dist.slice(), parent: parent.slice() });
    }
    return { dist, parent, order, layers };
}
function bfsPath(parent, s, t) {                 // the path from s to t along the BFS tree, or null
    if (s !== t && parent[t] < 0) return null;
    const p = [t];
    while (p[p.length - 1] !== s) p.push(parent[p[p.length - 1]]);
    return p.reverse();
}
// DFS over all vertices in order, with an explicit stack of [vertex, next edge to look at] so the order and the
// discovery and finish times are exactly those of the recursive search. Each edge u -> v gets a type when it is
// first looked at from u: tree (v undiscovered), back (v on the stack: an ancestor, so a cycle), forward (v already
// finished and discovered after u: a descendant) or cross (v finished before u was discovered). In an undirected
// graph only tree and back edges occur; the edge back to the parent is skipped by its id.
function dfs(n, adj, directed, trace) {
    const disc = new Array(n).fill(-1), fin = new Array(n).fill(-1), parent = new Array(n).fill(-1);
    const type = [], finishOrder = [];
    let time = 0;
    for (let s = 0; s < n; s++) {
        if (disc[s] >= 0) continue;
        const stack = [[s, 0, -1]];               // [vertex, next index in adj, id of the edge we came in by]
        disc[s] = time++;
        if (trace) trace.push({ ev: 'discover', u: s, time: disc[s] });
        while (stack.length) {
            const top = stack[stack.length - 1], u = top[0];
            if (top[1] < adj[u].length) {
                const [v, id] = adj[u][top[1]++];
                if (!directed && (id === top[2] || type[id] !== undefined)) continue;   // each undirected edge once
                if (disc[v] < 0) {
                    type[id] = 'tree'; parent[v] = u; disc[v] = time++; stack.push([v, 0, id]);
                    if (trace) trace.push({ ev: 'discover', u: v, from: u, id, time: disc[v] });
                } else {
                    type[id] = fin[v] < 0 ? 'back' : !directed ? 'back' : disc[v] > disc[u] ? 'forward' : 'cross';
                    if (trace) trace.push({ ev: 'edge', u, v, id, type: type[id] });
                }
            } else {
                stack.pop(); fin[u] = time++; finishOrder.push(u);
                if (trace) trace.push({ ev: 'finish', u, time: fin[u] });
            }
        }
    }
    const hasCycle = type.some(t => t === 'back');
    // a directed graph has a topological order exactly when there is no back edge: reverse finishing order
    const topo = directed && !hasCycle ? finishOrder.slice().reverse() : null;
    return { disc, fin, parent, type, finishOrder, hasCycle, topo };
}
// the textbook recursive version, for comparison in the tests
function dfsRecursive(n, adj, directed) {
    const disc = new Array(n).fill(-1), fin = new Array(n).fill(-1), type = [];
    let time = 0;
    const visit = (u, inId) => {
        disc[u] = time++;
        for (const [v, id] of adj[u]) {
            if (!directed && (id === inId || type[id] !== undefined)) continue;
            if (disc[v] < 0) { type[id] = 'tree'; visit(v, id); }
            else type[id] = fin[v] < 0 || !directed ? 'back' : disc[v] > disc[u] ? 'forward' : 'cross';
        }
        fin[u] = time++;
    };
    for (let s = 0; s < n; s++) if (disc[s] < 0) visit(s, -1);
    return { disc, fin, type };
}
// connected components of an undirected graph, one BFS per unvisited vertex
function components(n, adj) {
    const comp = new Array(n).fill(-1);
    let c = 0;
    for (let s = 0; s < n; s++) {
        if (comp[s] >= 0) continue;
        const q = [s]; comp[s] = c;
        for (let h = 0; h < q.length; h++) for (const [v] of adj[q[h]]) if (comp[v] < 0) { comp[v] = c; q.push(v); }
        c++;
    }
    return { comp, count: c };
}
// END core
