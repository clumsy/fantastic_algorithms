// BEGIN core
// Maximum matching in a general graph by Micali and Vazirani: phases, as in Hopcroft-Karp, each finding a
// maximal set of vertex-disjoint shortest augmenting paths. A phase is an alternating BFS from the free vertices
// that gives every vertex its evenlevel and oddlevel (lengths of the shortest even and odd alternating paths to
// it), with a double depth first search (DDFS) on each "bridge", an edge that is not on any shortest path to its
// endpoints. DDFS either finds two disjoint paths down to two different free vertices (an augmenting path) or a
// bottleneck vertex every path passes through; then the vertices it visited form a "petal" with that bud, and
// get their second level. Vertices are 0..n-1; edges [u, v]. Following Vazirani, "A Simplification of the MV
// Matching Algorithm and its Proof" (2012-2013). trace, if given, receives {paths, petals} per phase; start is an
// optional matching to begin from, as [u, v] pairs.
function mvMatching(n, edges, trace, start) {
    const INF = 1e9, adj = Array.from({ length: n }, () => []), eu = [], ev = [];
    edges.forEach(([u, v]) => { if (u !== v) { adj[u].push([v, eu.length]); adj[v].push([u, eu.length]); eu.push(u); ev.push(v); } });
    const mate = new Array(n).fill(-1);
    (start || []).forEach(([u, v]) => { mate[u] = v; mate[v] = u; });
    let even, odd, preds, succ, predLeft, bud, erased, scanned, pending, bucket, bridges, colour, parG, viaG, parR, viaR, petalOf, petals, mark, it, stamp = 0;
    const minl = v => Math.min(even[v], odd[v]);
    const budStar = v => { while (bud[v] >= 0) v = bud[v]; return v; };
    const tenacity = e => { const u = eu[e], v = ev[e]; return mate[u] === v ? odd[u] + odd[v] + 1 : even[u] + even[v] + 1; };
    const tryBridge = e => { const t = tenacity(e); if (t < INF) { bridges[(t - 1) / 2] = bridges[(t - 1) / 2] || []; bridges[(t - 1) / 2].push(e); return true; } return false; };
    function setLevel(v, lvl) {                    // a vertex gets its evenlevel or oddlevel; bridges waiting on it may now have a tenacity
        if (lvl % 2) odd[v] = lvl; else even[v] = lvl;
        (bucket[lvl] = bucket[lvl] || []).push(v);
        pending[v] = pending[v].filter(e => !tryBridge(e));
    }
    // ---- paths through petals: open(x) is the alternating path from x down to its bud whose first edge is matched
    // (x reached "evenly"): outer vertices walk down their predecessors, inner ones go up to the petal's bridge,
    // across it and down the other side
    function chain(p, w) {                         // p, then through the buds of nested petals, down to w
        const path = [p];
        while (p !== w) { const q = open(p); for (let k = 1; k < q.length; k++) path.push(q[k]); p = q[q.length - 1]; }
        return path;
    }
    function hop(u, p, w) { return [u, ...chain(p, w)]; }   // u, its predecessor p, ..., w = bud* of p at the time
    function treePath(P, root, x, c) {            // root ... x along the DDFS tree of colour c in petal P
        const segs = [];
        let y = x;
        while (y !== root) {
            const u = y === P.bud ? P.bPar[c] : (c === 0 ? parG[y] : parR[y]), p = y === P.bud ? P.bVia[c] : (c === 0 ? viaG[y] : viaR[y]);
            segs.push(hop(u, p, y)); y = u;
        }
        const path = [root];
        for (let k = segs.length - 1; k >= 0; k--) for (let j = 1; j < segs[k].length; j++) path.push(segs[k][j]);
        return path;
    }
    function within(p, P) {                        // follow buds from p until a vertex of petal P or its bud
        while (p !== P.bud && petalOf[p] !== P) { if (bud[p] < 0) return -1; p = bud[p]; }
        return erased[p] ? -1 : p;
    }
    function open(x) {
        const P = petalOf[x];
        if (even[x] < odd[x]) {                    // outer: down the predecessors, staying in the petal
            const seen = new Set();
            const down = y => {
                if (y === P.bud) return [y];
                if (seen.has(y)) return null; seen.add(y);
                for (const p of preds[y]) {
                    if (erased[p]) continue;
                    const w = within(p, P); if (w < 0) continue;
                    const rest = down(w); if (!rest) continue;
                    return [...hop(y, p, w), ...rest.slice(1)];
                }
                return null;
            };
            return down(x);
        }
        const c = colour[x], near = c === 0 ? P.s : P.t, far = c === 0 ? P.t : P.s;
        const up = [...chain(near, P.root[c]), ...treePath(P, P.root[c], x, c).slice(1)].reverse();
        return [...up, ...chain(far, P.root[1 - c]), ...treePath(P, P.root[1 - c], P.bud, 1 - c).slice(1)];
    }
    // ---- double depth first search on the bridge (s, t): green from bud*(s), red from bud*(t)
    function ddfs(s, t, ten) {
        const g0 = budStar(s), r0 = budStar(t);
        if (g0 === r0 || erased[g0] || erased[r0]) return null;
        stamp++;
        const S = [[g0], [r0]], centre = [g0, r0], visited = [g0, r0];
        mark[g0] = stamp; colour[g0] = 0; it[g0] = 0; parG[g0] = -1;
        mark[r0] = stamp; colour[r0] = 1; it[r0] = 0; parR[r0] = -1;
        const setPar = (c, w, u, p) => { if (c === 0) { parG[w] = u; viaG[w] = p; } else { parR[w] = u; viaR[w] = p; } };
        // one step of DFS c: 'moved', 'meet' (the edge leads to the other DFS's centre), 'skip' or 'empty'
        function step(c, sub) {
            const u = centre[c];
            while (it[u] < preds[u].length) {
                const p = preds[u][it[u]++];
                if (erased[p]) continue;
                const w = budStar(p);
                if (erased[w]) continue;
                if (mark[w] !== stamp) { mark[w] = stamp; colour[w] = c; it[w] = 0; setPar(c, w, u, p); S[c].push(w); centre[c] = w; visited.push(w); return 'moved'; }
                if (!sub && w === centre[1 - c]) { setPar(c, w, u, p); return 'meet'; }
            }
            if (S[c].length && S[c][S[c].length - 1] === u) S[c].pop();
            if (!S[c].length) return 'empty';
            centre[c] = S[c][S[c].length - 1];
            return 'skip';
        }
        function retreat(c, v) {                   // DFS c backtracks from v and looks for another vertex at v's level or lower
            if (centre[c] === v) { S[c].pop(); if (!S[c].length) return false; centre[c] = S[c][S[c].length - 1]; }
            for (;;) {
                const r = step(c, true);
                if (r === 'empty') return false;
                if (r === 'moved' && minl(centre[c]) <= minl(v)) return true;
            }
        }
        for (;;) {
            const g = centre[0], r = centre[1];
            if (g !== r && minl(g) === 0 && minl(r) === 0) return { aug: true, g, r, g0, r0 };
            const c = minl(r) >= minl(g) ? 1 : 0;  // the higher one moves; red first on a tie
            const res = step(c, false);
            if (res === 'empty') return null;      // this side has no way down any more (vertices erased)
            if (res !== 'meet') continue;
            const v = centre[1 - c];               // the two DFSs met at v
            const first = 1 - c;                   // v is on the stack of this one
            if (retreat(0, v)) {                   // green gives v up
                if (first === 0) { colour[v] = 1; S[1].push(v); }
                centre[1] = v; colour[v] = 1;
            } else if (retreat(1, v)) {            // red gives v up; green takes it without pushing it
                centre[0] = v; colour[v] = 0;
            } else {                               // v is the bottleneck: the bud of a new petal
                const P = { bud: v, s, t, root: [g0, r0], bPar: [parG[v], parR[v]], bVia: [viaG[v], viaR[v]] };
                petals.push(P);
                for (const x of visited) if (x !== v) { bud[x] = v; petalOf[x] = P; setLevel(x, ten - minl(x)); }
                return null;
            }
        }
    }
    const edgeOf = (u, v) => adj[u].find(([w]) => w === v)[1];
    function augmentAlong(path) {
        for (let k = 0; k + 1 < path.length; k += 2) { mate[path[k]] = path[k + 1]; mate[path[k + 1]] = path[k]; }
        const q = [...path];
        path.forEach(v => { erased[v] = true; });
        while (q.length) {                         // vertices left with no predecessors cannot be on a shortest path any more
            const v = q.pop();
            for (const w of succ[v]) if (!erased[w] && --predLeft[w] === 0) { erased[w] = true; q.push(w); }
        }
    }
    for (;;) {                                     // one phase
        even = new Array(n).fill(INF); odd = new Array(n).fill(INF); preds = Array.from({ length: n }, () => []); succ = Array.from({ length: n }, () => []);
        bud = new Array(n).fill(-1); erased = new Array(n).fill(false); scanned = new Array(eu.length).fill(false); pending = Array.from({ length: n }, () => []);
        colour = new Array(n).fill(-1); parG = new Array(n).fill(-1); viaG = new Array(n).fill(-1); parR = new Array(n).fill(-1); viaR = new Array(n).fill(-1);
        petalOf = new Array(n).fill(null); petals = []; mark = new Array(n).fill(0); it = new Array(n).fill(0); bucket = []; bridges = []; predLeft = new Array(n).fill(0);
        for (let v = 0; v < n; v++) if (mate[v] < 0) setLevel(v, 0);
        const paths = [];
        for (let i = 0; i <= n && !paths.length; i++) {
            for (const u of bucket[i] || []) {    // MIN: one BFS step from the vertices at level i
                const nb = i % 2 ? (mate[u] >= 0 ? [[mate[u], edgeOf(u, mate[u])]] : []) : adj[u].filter(([v]) => v !== mate[u]);
                for (const [v, e] of nb) {
                    if (scanned[e]) continue;
                    scanned[e] = true;
                    if (minl(v) >= i + 1) {
                        if (minl(v) > i + 1) setLevel(v, i + 1);
                        preds[v].push(u); succ[u].push(v); predLeft[v]++;
                    } else if (!tryBridge(e)) pending[v].push(e);
                }
            }
            const B = bridges[i] || [];
            for (let k = 0; k < B.length; k++) {   // MAX: DDFS on every bridge of tenacity 2i + 1
                const s = eu[B[k]], t = ev[B[k]];
                if (erased[s] || erased[t]) continue;
                const res = ddfs(s, t, 2 * i + 1);
                if (!res) continue;
                const P0 = { s, t, root: [res.g0, res.r0] };
                const downG = [...chain(s, res.g0), ...topTree(res.g0, res.g, 0).slice(1)], downR = [...chain(t, res.r0), ...topTree(res.r0, res.r, 1).slice(1)];
                const path = [...downG.reverse(), ...downR];
                paths.push(path);
                augmentAlong(path);
            }
        }
        if (trace) trace.push({ paths: paths.map(p => p.slice()), petals: petals.length });
        if (!paths.length) break;
    }
    function topTree(root, x, c) {                 // root ... x along the current DDFS tree of colour c
        const segs = [];
        let y = x;
        while (y !== root) { const u = c === 0 ? parG[y] : parR[y], p = c === 0 ? viaG[y] : viaR[y]; segs.push(hop(u, p, y)); y = u; }
        const path = [root];
        for (let k = segs.length - 1; k >= 0; k--) for (let j = 1; j < segs[k].length; j++) path.push(segs[k][j]);
        return path;
    }
    const pairs = [];
    for (let v = 0; v < n; v++) if (mate[v] > v) pairs.push([v, mate[v]]);
    return pairs;
}

function maxMatchingBrute(n, edges) {             // the size of a maximum matching, over all choices for the first vertex
    const A = Array.from({ length: n }, () => new Array(n).fill(false));
    edges.forEach(([u, v]) => { if (u !== v) A[u][v] = A[v][u] = true; });
    const used = new Array(n).fill(false);
    const go = i => { while (i < n && used[i]) i++; if (i >= n) return 0; used[i] = true; let best = go(i + 1); for (let j = i + 1; j < n; j++) if (!used[j] && A[i][j]) { used[j] = true; best = Math.max(best, 1 + go(i + 1)); used[j] = false; } used[i] = false; return best; };
    return go(0);
}

function shortestAugmenting(n, edges, mate) {     // the length of a shortest augmenting path, by trying every simple alternating path
    const A = Array.from({ length: n }, () => []);
    edges.forEach(([u, v]) => { if (u !== v) { A[u].push(v); A[v].push(u); } });
    let best = Infinity;
    const on = new Array(n).fill(false);
    const go = (v, len, wantMatched) => {
        if (len >= best) return;
        for (const w of A[v]) {
            if (on[w] || (mate[v] === w) !== wantMatched) continue;
            if (!wantMatched && mate[w] < 0) { best = Math.min(best, len + 1); continue; }
            on[w] = true; go(w, len + 1, !wantMatched); on[w] = false;
        }
    };
    for (let f = 0; f < n; f++) if (mate[f] < 0) { on[f] = true; go(f, 0, false); on[f] = false; }
    return best;
}
// END core
