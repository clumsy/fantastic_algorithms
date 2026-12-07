// BEGIN core
// The Chinese postman problem: the shortest closed walk that uses every edge of a connected undirected graph
// at least once. A walk that uses every edge exactly once (an Eulerian tour) exists exactly when every vertex
// has even degree; otherwise some edges must be walked twice. The odd-degree vertices come in an even number;
// pair them up so the sum of shortest-path distances between partners is least (a minimum weight perfect
// matching, here by the weighted blossom code with weights C - distance), add a copy of each partner pair's
// shortest path, and every degree is even. An Eulerian tour of the result is an optimal walk
// (Guan 1960; Edmonds and Johnson 1973). Edges [u, v, w] with w >= 0.
function chinesePostman(n, edges) {             // returns {walk, cost, extra: indices of edges walked twice, odd}
    const INF = Infinity, d = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => i === j ? 0 : INF)), via = Array.from({ length: n }, () => new Array(n).fill(-1));
    edges.forEach(([u, v, w], i) => { if (u !== v && w < d[u][v]) { d[u][v] = d[v][u] = w; via[u][v] = via[v][u] = i; } });
    const nxt = d.map((row, i) => row.map((x, j) => x < INF ? j : -1));
    for (let k = 0; k < n; k++) for (let i = 0; i < n; i++) for (let j = 0; j < n; j++)   // Floyd-Warshall, with next hops for the paths
        if (d[i][k] + d[k][j] < d[i][j]) { d[i][j] = d[i][k] + d[k][j]; nxt[i][j] = nxt[i][k]; }
    const deg = new Array(n).fill(0);
    edges.forEach(([u, v]) => { deg[u]++; deg[v]++; });
    const used = deg.map(x => x > 0), first = used.indexOf(true);
    if (first >= 0 && used.some((u, v) => u && d[first][v] === INF)) return null;   // the edges are not connected
    const odd = [];
    for (let v = 0; v < n; v++) if (deg[v] % 2) odd.push(v);
    // minimum weight perfect matching of the odd vertices by distance: maximise C - d over a complete graph,
    // with C large enough that a perfect matching always beats a smaller one
    let C = 1;
    for (let a = 0; a < odd.length; a++) for (let b = a + 1; b < odd.length; b++) C += d[odd[a]][odd[b]];
    const M = [];
    for (let a = 0; a < odd.length; a++) for (let b = a + 1; b < odd.length; b++) M.push([a, b, C - d[odd[a]][odd[b]]]);
    const pairs = maxWeightMatching(odd.length, M).pairs.map(([a, b]) => [odd[a], odd[b]]);
    // copy each pair's shortest path; where two paths share an edge (possible with zero-weight ties), dropping
    // both copies keeps every degree even and costs nothing, so each edge is added at most once
    const times = new Array(edges.length).fill(0);
    for (const [s, t] of pairs) for (let x = s; x !== t; x = nxt[x][t]) times[via[x][nxt[x][t]]]++;
    const extra = times.map((k, i) => k % 2 ? i : -1).filter(i => i >= 0);
    const all = [...edges.map(([u, v]) => [u, v]), ...extra.map(i => [edges[i][0], edges[i][1]])];
    const walk = edges.length ? eulerianTour(n, all, false, edges[0][0]) : [];
    let cost = 0;
    edges.forEach(([, , w]) => { cost += w; });
    extra.forEach(i => { cost += edges[i][2]; });
    return { walk, cost, extra, odd, pairs };
}

function postmanBrute(n, edges) {               // the least total over every set of edges to walk twice that makes all degrees even
    let best = Infinity, base = 0;
    edges.forEach(([, , w]) => { base += w; });
    for (let s = 0; s < 1 << edges.length; s++) {
        const deg = new Array(n).fill(0);
        let w = 0;
        edges.forEach(([u, v, x], i) => { deg[u]++; deg[v]++; if (s >> i & 1) { deg[u]++; deg[v]++; w += x; } });
        if (deg.every(x => x % 2 === 0) && w < best) best = w;
    }
    return base + best;
}

// Maximum weight matching in a general graph: Edmonds' weighted blossom algorithm, O(n^3).
// A primal-dual method: every vertex u has a label lab[u] and every odd cycle shrunk into a
// blossom b has a label lab[b], with lab[u] + lab[v] (+ blossoms containing both) >= 2 w(u, v)
// on every edge. Search for augmenting paths along tight edges (slack 0), shrinking odd cycles
// into blossoms as in the unweighted algorithm; when stuck, change the labels by the largest
// amount that keeps them feasible, which makes a new edge tight, empties a blossom's label (it
// is expanded), or ends the phase. Vertices are 1..n inside; edges are [u, v, w] with u, v from 0.
function maxWeightMatching(n, edges) {
    const N = 2 * n + 1, INF = 1e18;
    const gu = Array.from({ length: N }, (_, u) => Array.from({ length: N }, (_, v) => u)), gv = Array.from({ length: N }, (_, u) => Array.from({ length: N }, (_, v) => v));
    const gw = Array.from({ length: N }, () => new Array(N).fill(0));
    for (const [a, b, w] of edges) { const u = a + 1, v = b + 1; if (u !== v && w > gw[u][v]) gw[u][v] = gw[v][u] = w; }
    const lab = new Array(N).fill(0), match = new Array(N).fill(0), slack = new Array(N).fill(0), st = new Array(N).fill(0), pa = new Array(N).fill(0), S = new Array(N).fill(0), vis = new Array(N).fill(0);
    const flowerFrom = Array.from({ length: N }, () => new Array(n + 1).fill(0)), flower = Array.from({ length: N }, () => []);
    let nx = n, q = [], stamp = 0;
    const eDelta = (u, v) => lab[gu[u][v]] + lab[gv[u][v]] - gw[u][v] * 2;
    const updateSlack = (u, x) => { if (!slack[x] || eDelta(u, x) < eDelta(slack[x], x)) slack[x] = u; };
    const setSlack = x => { slack[x] = 0; for (let u = 1; u <= n; u++) if (gw[u][x] > 0 && st[u] !== x && S[st[u]] === 0) updateSlack(u, x); };
    const qPush = x => { if (x <= n) q.push(x); else for (const y of flower[x]) qPush(y); };
    const setSt = (x, b) => { st[x] = b; if (x > n) for (const y of flower[x]) setSt(y, b); };
    const getPr = (b, xr) => {
        const pr = flower[b].indexOf(xr);
        if (pr % 2 === 1) { const f = flower[b]; flower[b] = [f[0], ...f.slice(1).reverse()]; return flower[b].length - pr; }
        return pr;
    };
    const setMatch = (u, v) => {
        match[u] = gv[u][v];
        if (u > n) {
            const xr = flowerFrom[u][gu[u][v]], pr = getPr(u, xr);
            for (let i = 0; i < pr; i++) setMatch(flower[u][i], flower[u][i ^ 1]);
            setMatch(xr, v);
            flower[u] = [...flower[u].slice(pr), ...flower[u].slice(0, pr)];
        }
    };
    const augment = (u, v) => { for (;;) { const xnv = st[match[u]]; setMatch(u, v); if (!xnv) return; setMatch(xnv, st[pa[xnv]]); u = st[pa[xnv]]; v = xnv; } };
    const getLca = (u, v) => {
        stamp++;
        while (u || v) {
            if (u) { if (vis[u] === stamp) return u; vis[u] = stamp; u = st[match[u]]; if (u) u = st[pa[u]]; }
            [u, v] = [v, u];
        }
        return 0;
    };
    const addBlossom = (u, lca, v) => {
        let b = n + 1; while (b <= nx && st[b]) b++;
        if (b > nx) nx++;
        lab[b] = 0; S[b] = 0; match[b] = match[lca];
        const f = [lca];
        for (let x = u, y; x !== lca; x = st[pa[y]]) { f.push(x); y = st[match[x]]; f.push(y); qPush(y); }
        const g2 = f.slice(1).reverse(); flower[b] = [lca, ...g2];
        for (let x = v, y; x !== lca; x = st[pa[y]]) { flower[b].push(x); y = st[match[x]]; flower[b].push(y); qPush(y); }
        setSt(b, b);
        for (let x = 1; x <= nx; x++) { gw[b][x] = gw[x][b] = 0; }
        for (let x = 1; x <= n; x++) flowerFrom[b][x] = 0;
        for (const xs of flower[b]) {
            for (let x = 1; x <= nx; x++) if (gw[b][x] === 0 || eDelta(xs, x) < eDelta(b, x)) { gu[b][x] = gu[xs][x]; gv[b][x] = gv[xs][x]; gw[b][x] = gw[xs][x]; gu[x][b] = gu[x][xs]; gv[x][b] = gv[x][xs]; gw[x][b] = gw[x][xs]; }
            for (let x = 1; x <= n; x++) if (flowerFrom[xs][x]) flowerFrom[b][x] = xs;
        }
        setSlack(b);
    };
    const expandBlossom = b => {
        for (const y of flower[b]) setSt(y, y);
        const xr = flowerFrom[b][gu[b][pa[b]]], pr = getPr(b, xr);
        for (let i = 0; i < pr; i += 2) {
            const xs = flower[b][i], xns = flower[b][i + 1];
            pa[xs] = gu[xns][xs]; S[xs] = 1; S[xns] = 0; slack[xs] = 0; setSlack(xns); qPush(xns);
        }
        S[xr] = 1; pa[xr] = pa[b];
        for (let i = pr + 1; i < flower[b].length; i++) { const xs = flower[b][i]; S[xs] = -1; setSlack(xs); }
        st[b] = 0;
    };
    const onFoundEdge = (eu, ev) => {
        const u = st[eu], v = st[ev];
        if (S[v] === -1) { pa[v] = eu; S[v] = 1; const nu = st[match[v]]; slack[v] = slack[nu] = 0; S[nu] = 0; qPush(nu); }
        else if (S[v] === 0) { const lca = getLca(u, v); if (!lca) { augment(u, v); augment(v, u); return true; } addBlossom(u, lca, v); }
        return false;
    };
    const phase = () => {
        for (let x = 1; x <= nx; x++) { S[x] = -1; slack[x] = 0; }
        q = [];
        for (let x = 1; x <= nx; x++) if (st[x] === x && !match[x]) { pa[x] = 0; S[x] = 0; qPush(x); }
        if (!q.length) return false;
        for (;;) {
            while (q.length) {
                const u = q.shift();
                if (S[st[u]] === 1) continue;
                for (let v = 1; v <= n; v++) if (gw[u][v] > 0 && st[u] !== st[v]) {
                    if (eDelta(u, v) === 0) { if (onFoundEdge(gu[u][v], gv[u][v])) return true; }
                    else updateSlack(u, st[v]);
                }
            }
            let d = INF;
            for (let b = n + 1; b <= nx; b++) if (st[b] === b && S[b] === 1) d = Math.min(d, Math.floor(lab[b] / 2));
            for (let x = 1; x <= nx; x++) if (st[x] === x && slack[x]) {
                if (S[x] === -1) d = Math.min(d, eDelta(slack[x], x));
                else if (S[x] === 0) d = Math.min(d, Math.floor(eDelta(slack[x], x) / 2));
            }
            for (let u = 1; u <= n; u++) {
                if (S[st[u]] === 0) { if (lab[u] <= d) return false; lab[u] -= d; }
                else if (S[st[u]] === 1) lab[u] += d;
            }
            for (let b = n + 1; b <= nx; b++) if (st[b] === b) { if (S[st[b]] === 0) lab[b] += d * 2; else if (S[st[b]] === 1) lab[b] -= d * 2; }
            q = [];
            for (let x = 1; x <= nx; x++) if (st[x] === x && slack[x] && st[slack[x]] !== x && eDelta(slack[x], x) === 0) if (onFoundEdge(gu[slack[x]][x], gv[slack[x]][x])) return true;
            for (let b = n + 1; b <= nx; b++) if (st[b] === b && S[b] === 1 && lab[b] === 0) expandBlossom(b);
        }
    };
    for (let u = 0; u <= n; u++) st[u] = u;
    let wmax = 0;
    for (let u = 1; u <= n; u++) for (let v = 1; v <= n; v++) { flowerFrom[u][v] = u === v ? u : 0; wmax = Math.max(wmax, gw[u][v]); }
    for (let u = 1; u <= n; u++) lab[u] = wmax;
    while (phase()) {}
    const pairs = [];
    let total = 0;
    for (let u = 1; u <= n; u++) if (match[u] && match[u] > u) { pairs.push([u - 1, match[u] - 1]); total += gw[u][match[u]]; }
    return { pairs, total };
}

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
// END core
