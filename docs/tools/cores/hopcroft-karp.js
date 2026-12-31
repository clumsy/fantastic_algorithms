// BEGIN core
// Hopcroft-Karp maximum bipartite matching in O(E sqrt V): each phase finds a
// maximal set of shortest vertex-disjoint augmenting paths (BFS for the layers,
// DFS along them).
function hopcroftKarp(nLeft, nRight, adj, stats = null) {
    const matchL = new Int32Array(nLeft).fill(-1), matchR = new Int32Array(nRight).fill(-1), dist = new Int32Array(nLeft);
    const bfs = () => {
        const q = []; let found = false;
        for (let u = 0; u < nLeft; u++) { if (matchL[u] < 0) { dist[u] = 0; q.push(u); } else dist[u] = -1; }
        for (let i = 0; i < q.length; i++) {
            const u = q[i];
            for (const v of adj[u]) {
                const w = matchR[v];
                if (w < 0) found = true;                         // a free right vertex: a shortest path ends here
                else if (dist[w] < 0) { dist[w] = dist[u] + 1; q.push(w); }
            }
        }
        return found;
    };
    const dfs = u => {
        for (const v of adj[u]) {
            const w = matchR[v];
            if (w < 0 || (dist[w] === dist[u] + 1 && dfs(w))) { matchL[u] = v; matchR[v] = u; return true; }
        }
        dist[u] = -1;                                             // dead end for this phase
        return false;
    };
    let size = 0;
    while (bfs()) {
        if (stats) stats.phases++;
        for (let u = 0; u < nLeft; u++) if (matchL[u] < 0 && dfs(u)) size++;
    }
    return { size, matchL: Array.from(matchL), matchR: Array.from(matchR) };
}

// Konig: a minimum vertex cover from a maximum matching
function vertexCover(nLeft, adj, matchL, matchR) {
    const visL = new Uint8Array(nLeft), visR = new Uint8Array(matchR.length), q = [];
    for (let u = 0; u < nLeft; u++) if (matchL[u] < 0) { visL[u] = 1; q.push(u); }
    for (let i = 0; i < q.length; i++) for (const v of adj[q[i]]) if (!visR[v]) { visR[v] = 1; const w = matchR[v]; if (w >= 0 && !visL[w]) { visL[w] = 1; q.push(w); } }
    const left = [], right = [];
    for (let u = 0; u < nLeft; u++) if (!visL[u]) left.push(u);
    for (let v = 0; v < matchR.length; v++) if (visR[v]) right.push(v);
    return { left, right };
}
// the same phases with a frame for each layering and each augmenting path, for the player
function hopcroftKarpSteps(nLeft, nRight, adj, name = u => String(u)) {     // name(u): a left vertex's label
    const matchL = new Array(nLeft).fill(-1), matchR = new Array(nRight).fill(-1), dist = new Array(nLeft).fill(-1), frames = [];
    let size = 0, phase = 0;
    const snap = (line, path, note) => frames.push({ line, path, dist: dist.slice(), matchL: matchL.slice(), matchR: matchR.slice(), size, phase, note });
    snap(0, [], 'nobody has a job yet');
    for (;;) {
        const q = []; let found = false;
        for (let u = 0; u < nLeft; u++) { if (matchL[u] < 0) { dist[u] = 0; q.push(u); } else dist[u] = -1; }
        for (let i = 0; i < q.length; i++) for (const v of adj[q[i]]) { const w = matchR[v]; if (w < 0) found = true; else if (dist[w] < 0) { dist[w] = dist[q[i]] + 1; q.push(w); } }
        if (!found) { snap(5, [], 'no chain is left, so ' + size + ' is the most you can place'); break; }
        phase++;
        snap(1, [], 'round ' + phase + ': how many steps is everybody away from somebody without a job?');
        const path = [];
        const dfs = u => {
            for (const v of adj[u]) {
                const w = matchR[v];
                path.push([u, v]);
                if (w < 0 || (dist[w] === dist[u] + 1 && dfs(w))) { matchL[u] = v; matchR[v] = u; return true; }
                path.pop();
            }
            dist[u] = -1;
            return false;
        };
        for (let u = 0; u < nLeft; u++) if (matchL[u] < 0) {
            path.length = 0;
            if (dfs(u)) { size++; snap(3, path.slice(), (path.length === 1 ? name(u) + ' takes a free job' : name(u) + ' gets a job, and ' + (path.length - 1) + (path.length === 2 ? ' other moves' : ' others move') + ' over') + ': now ' + size + (size === 1 ? ' has' : ' have') + ' one'); }
            else snap(4, [], 'no chain of this length for ' + name(u) + ' in this round');
        }
    }
    return { size, frames };
}
// END core
