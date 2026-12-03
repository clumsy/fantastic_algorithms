// BEGIN core
// Bridges, articulation points and biconnected components of an undirected
// graph in one depth-first search. low[v] is the smallest discovery time
// reachable from v's subtree using one back edge; a tree edge (p, v) is a
// bridge when low[v] > disc[p], and p separates v's subtree when low[v] >= disc[p].
function biconnected(n, edges) {                  // edges: [u, v] pairs; parallel edges allowed
    const adj = Array.from({ length: n }, () => []);
    edges.forEach(([u, v], i) => { adj[u].push([v, i]); adj[v].push([u, i]); });
    const disc = new Int32Array(n).fill(-1), low = new Int32Array(n);
    const bridges = [], cut = new Set(), comps = [], estack = [];
    let time = 0;
    for (let s = 0; s < n; s++) {
        if (disc[s] >= 0) continue;
        disc[s] = low[s] = time++;
        let rootKids = 0;
        const work = [[s, -1, 0]];                // vertex, edge used to enter it, next neighbour index
        while (work.length) {
            const top = work[work.length - 1], [v, pe] = top;
            if (top[2] < adj[v].length) {
                const [w, ei] = adj[v][top[2]++];
                if (ei === pe) continue;          // don't go back along the same edge (parallel edges still count)
                if (disc[w] < 0) {
                    estack.push(ei);
                    disc[w] = low[w] = time++;
                    if (v === s) rootKids++;
                    work.push([w, ei, 0]);
                } else if (disc[w] < disc[v]) {   // back edge to an ancestor
                    estack.push(ei);
                    low[v] = Math.min(low[v], disc[w]);
                }
            } else {
                work.pop();
                if (!work.length) break;
                const p = work[work.length - 1][0];
                low[p] = Math.min(low[p], low[v]);
                if (low[v] >= disc[p]) {          // p separates v's subtree: pop one biconnected component
                    if (p !== s) cut.add(p);
                    const comp = [];
                    let e;
                    do { e = estack.pop(); comp.push(e); } while (e !== pe);
                    comps.push(comp);
                    if (low[v] > disc[p]) bridges.push(pe);
                }
            }
        }
        if (rootKids > 1) cut.add(s);
    }
    return { bridges, cutVertices: [...cut].sort((a, b) => a - b), components: comps };
}
// END core
