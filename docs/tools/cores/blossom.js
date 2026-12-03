// BEGIN core
// Edmonds' blossom algorithm for maximum matching in a general graph, O(V^3).
// Odd cycles ("blossoms") found during the search are contracted by giving
// their vertices a common base.
function maxMatching(n, edges, trace = null) {
    const adj = Array.from({ length: n }, () => []);
    for (const [u, v] of edges) if (u !== v) { adj[u].push(v); adj[v].push(u); }
    const match = new Int32Array(n).fill(-1);
    const parent = new Int32Array(n), base = new Int32Array(n), used = new Uint8Array(n), blossom = new Uint8Array(n);
    let queue = [];

    const lca = (a, b) => {                          // lowest common ancestor in the alternating tree
        const seen = new Uint8Array(n);
        for (;;) { a = base[a]; seen[a] = 1; if (match[a] < 0) break; a = parent[match[a]]; }
        for (;;) { b = base[b]; if (seen[b]) return b; b = parent[match[b]]; }
    };
    const markPath = (v, b, child) => {
        while (base[v] !== b) {
            blossom[base[v]] = blossom[base[match[v]]] = 1;
            parent[v] = child; child = match[v]; v = parent[match[v]];
        }
    };
    const findPath = root => {
        used.fill(0); parent.fill(-1);
        for (let i = 0; i < n; i++) base[i] = i;
        used[root] = 1; queue = [root];
        for (let qh = 0; qh < queue.length; qh++) {
            const v = queue[qh];
            for (const to of adj[v]) {
                if (base[v] === base[to] || match[v] === to) continue;
                if (to === root || (match[to] >= 0 && parent[match[to]] >= 0)) {
                    // an odd cycle: contract it
                    const cb = lca(v, to);
                    blossom.fill(0);
                    markPath(v, cb, to); markPath(to, cb, v);
                    if (trace) trace.push({ blossomBase: cb });
                    for (let i = 0; i < n; i++) if (blossom[base[i]]) { base[i] = cb; if (!used[i]) { used[i] = 1; queue.push(i); } }
                } else if (parent[to] < 0) {
                    parent[to] = v;
                    if (match[to] < 0) return to;           // an augmenting path ends here
                    used[match[to]] = 1; queue.push(match[to]);
                }
            }
        }
        return -1;
    };
    for (let v = 0; v < n; v++) {
        if (match[v] >= 0) continue;
        const end = findPath(v);
        for (let u = end; u >= 0;) {                         // flip the augmenting path
            const pv = parent[u], ppv = match[pv];
            match[u] = pv; match[pv] = u; u = ppv;
        }
    }
    const pairs = [];
    for (let v = 0; v < n; v++) if (match[v] > v) pairs.push([v, match[v]]);
    return pairs;
}
// END core
