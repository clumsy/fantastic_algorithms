'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let graphs = 0;
    // the post's maze: who is waiting after each step, the shortest way with 5 corridors, and the way with 7 when alone
    const nm = 'sabcdefgh', maze = C.buildAdj(9, 'sa sb ac bc bd ce de df eg fg gh ab'.split(' ').map(e => [...e].map(c => nm.indexOf(c))), false), word = l => l.map(v => nm[v]).join('');
    const steps = [], wide = C.bfs(9, maze, 0, steps), deep = C.dfs(9, maze, false);
    ok(steps.map(x => nm[x.u] + ':' + word(x.queue)).join(' ') === 's:ab a:bc b:cd c:de d:ef e:fg f:g g:h h:' && word(C.bfsPath(wide.parent, 0, 8)) === 'sacegh', 'with helpers');
    ok(word(C.bfsPath(deep.parent, 0, 8)) === 'sacbdegh' && word(nm.split('').map((_, v) => v).sort((a, b) => deep.disc[a] - deep.disc[b])) === 'sacbdegfh', 'alone');
    // getting dressed: trousers 0, shoes 1, belt 2, socks 3; and with the shoes before the trousers it can't be done
    const dress = [[0, 1], [0, 2], [3, 1]], dr = C.dfs(4, C.buildAdj(4, dress, true), true);
    ok(dr.finishOrder.join('') === '1203' && dr.topo.join('') === '3021' && C.dfs(4, C.buildAdj(4, [...dress, [1, 0]], true), true).hasCycle, 'getting dressed');
    for (let t = 0; t < 1500; t++) {
        const directed = t % 2 === 1, n = 1 + R(13), m = R(3 * n), E = [];
        for (let e = 0; e < m; e++) E.push([R(n), R(n)]);
        const adj = C.buildAdj(n, E, directed);
        // all-pairs shortest edge counts by Floyd-Warshall
        const D = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => i === j ? 0 : Infinity));
        for (const [u, v] of E) { if (u !== v) { D[u][v] = 1; if (!directed) D[v][u] = 1; } }
        for (let k = 0; k < n; k++) for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) if (D[i][k] + D[k][j] < D[i][j]) D[i][j] = D[i][k] + D[k][j];
        const s = R(n), b = C.bfs(n, adj, s);
        for (let v = 0; v < n; v++) {
            ok(b.dist[v] === (D[s][v] === Infinity ? -1 : D[s][v]), 'bfs distance');
            if (b.dist[v] >= 0) { const p = C.bfsPath(b.parent, s, v); ok(p.length === b.dist[v] + 1 && p[0] === s && p[p.length - 1] === v, 'bfs path'); }
        }
        for (let i = 1; i < b.order.length; i++) ok(b.dist[b.order[i]] >= b.dist[b.order[i - 1]], 'queue sorted by distance');
        // the iterative DFS is the recursive one, step for step
        const d = C.dfs(n, adj, directed), r = C.dfsRecursive(n, adj, directed);
        ok(JSON.stringify([d.disc, d.fin, d.type]) === JSON.stringify([r.disc, r.fin, r.type]), 'iterative = recursive');
        // parenthesis theorem: intervals nest or are disjoint, and nest exactly for tree descendants
        const anc = (a, v) => { for (; v >= 0; v = d.parent[v]) if (v === a) return true; return false; };
        for (let u = 0; u < n; u++) for (let v = 0; v < n; v++) if (u !== v) {
            const nest = d.disc[u] < d.disc[v] && d.fin[v] < d.fin[u], apart = d.fin[u] < d.disc[v] || d.fin[v] < d.disc[u];
            ok(nest || apart || (d.disc[v] < d.disc[u] && d.fin[u] < d.fin[v]), 'parenthesis');
            ok(nest === anc(u, v), 'nested iff descendant');
        }
        // edge types: tree and forward go to descendants, back to ancestors, cross to earlier finished vertices
        E.forEach(([u0, v0], id) => {
            const ty = d.type[id];
            ok(ty !== undefined, 'every edge typed');
            if (!directed) { ok(ty === 'tree' || ty === 'back', 'undirected types'); return; }
            if (ty === 'tree') ok(d.parent[v0] === u0, 'tree');
            if (ty === 'forward') ok(u0 !== v0 && anc(u0, v0), 'forward to a descendant');
            if (ty === 'back') ok(anc(v0, u0), 'back to an ancestor');
            if (ty === 'cross') ok(d.fin[v0] < d.disc[u0], 'cross');
        });
        if (directed) {
            // Kahn's algorithm decides acyclicity independently
            const indeg = new Array(n).fill(0); for (const [, v] of E) indeg[v]++;
            const q = []; for (let v = 0; v < n; v++) if (!indeg[v]) q.push(v);
            for (let h = 0; h < q.length; h++) for (const [v] of adj[q[h]]) if (!--indeg[v]) q.push(v);
            ok(d.hasCycle === (q.length < n), 'cycle iff back edge');
            if (d.topo) { const pos = []; d.topo.forEach((v, i) => pos[v] = i); for (const [u, v] of E) ok(pos[u] < pos[v], 'topological order'); }
        } else {
            // components against union-find
            const p = Array.from({ length: n }, (_, i) => i), f = x => p[x] === x ? x : (p[x] = f(p[x]));
            for (const [u, v] of E) p[f(u)] = f(v);
            const c = C.components(n, adj);
            for (let u = 0; u < n; u++) for (let v = 0; v < n; v++) ok((c.comp[u] === c.comp[v]) === (f(u) === f(v)), 'components');
            ok(d.hasCycle === (E.length > n - c.count), 'undirected cycle iff more edges than a forest');
        }
        graphs++;
    }
    // a million-vertex path: no stack overflow, distance n - 1
    const n = 1000000, E = Array.from({ length: n - 1 }, (_, i) => [i, i + 1]), adj = C.buildAdj(n, E, true);
    const b = C.bfs(n, adj, 0), d = C.dfs(n, adj, true);
    ok(b.dist[n - 1] === n - 1 && d.fin[0] === 2 * n - 1 && d.topo[0] === 0, 'deep path');
    return 'BFS distances equal Floyd-Warshall and the iterative DFS equals the recursive one, times and edge types, on ' + graphs + ' random graphs, directed and undirected; parenthesis theorem, edge types, cycle iff back edge (against Kahn), topological order and components (against union-find) hold; a million-vertex path searched without overflowing the stack';
};
