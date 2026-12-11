// BEGIN core
// Manhattan distance |x1 - x2| + |y1 - y2|: the farthest pair in O(n), the 45° rotation that turns it into
// the Chebyshev distance max(|dx|, |dy|), and the Manhattan minimum spanning tree in O(n log n) from at most
// 4n candidate edges, one sweep per pair of octants. Points are integer [x, y].
function manhattan(p, q) { return Math.abs(p[0] - q[0]) + Math.abs(p[1] - q[1]); }
function chebyshev(p, q) { return Math.max(Math.abs(p[0] - q[0]), Math.abs(p[1] - q[1])); }
// (x, y) -> (x + y, x - y) turns Manhattan distances into Chebyshev ones: |dx| + |dy| = max(|dx + dy|, |dx - dy|)
function rotate45(p) { return [p[0] + p[1], p[0] - p[1]]; }

// |dx| + |dy| is the largest of the four sums ±dx ±dy, so the farthest pair is the largest spread of x + y or of x - y
function farthestPair(P) {
    let best = { d: -1, i: 0, j: 0 };
    for (const f of [p => p[0] + p[1], p => p[0] - p[1]]) {
        let lo = 0, hi = 0;
        P.forEach((p, k) => { if (f(p) < f(P[lo])) lo = k; if (f(p) > f(P[hi])) hi = k; });
        if (f(P[hi]) - f(P[lo]) > best.d) best = { d: f(P[hi]) - f(P[lo]), i: lo, j: hi };
    }
    return best;
}

// candidate edges for the Manhattan MST: for every point, its nearest neighbour in each of the 8 octants around
// it (by symmetry, 4 sweeps cover them all, since an edge found from one end serves the other). In each sweep the
// points are visited in order of x + y, and an ordered map keyed by -y holds the points still waiting for their
// nearest neighbour in the octant above and to the right; each point in turn claims those it is nearest to.
// The map here is a sorted array with binary search; a balanced tree makes the sweep O(n log n).
function manhattanCandidates(points) {
    const ps = points.map(p => [p[0], p[1]]), id = ps.map((_, i) => i), edges = [];
    for (let k = 0; k < 4; k++) {
        id.sort((i, j) => (ps[i][0] - ps[j][0]) - (ps[j][1] - ps[i][1]) || i - j);
        const keys = [], vals = [];                     // the sweep map: keys ascending
        const lower = key => { let lo = 0, hi = keys.length; while (lo < hi) { const m = (lo + hi) >> 1; if (keys[m] < key) lo = m + 1; else hi = m; } return lo; };
        for (const i of id) {
            let at = lower(-ps[i][1]), end = at;
            while (end < keys.length) {
                const j = vals[end], dx = ps[i][0] - ps[j][0], dy = ps[i][1] - ps[j][1];
                if (dy > dx) break;
                edges.push([dx + dy, i, j]);
                end++;
            }
            keys.splice(at, end - at); vals.splice(at, end - at);
            const pos = lower(-ps[i][1]);
            if (pos < keys.length && keys[pos] === -ps[i][1]) vals[pos] = i;
            else { keys.splice(pos, 0, -ps[i][1]); vals.splice(pos, 0, i); }
        }
        for (const p of ps) { if (k & 1) p[0] = -p[0]; else { const t = p[0]; p[0] = p[1]; p[1] = t; } }
    }
    return edges;
}

// Kruskal on the candidates, with union-find
function manhattanMST(points) {
    const parent = points.map((_, i) => i), find = x => { while (parent[x] !== x) { parent[x] = parent[parent[x]]; x = parent[x]; } return x; };
    const E = manhattanCandidates(points).sort((a, b) => a[0] - b[0]), tree = [];
    let weight = 0;
    for (const [w, i, j] of E) { const a = find(i), b = find(j); if (a !== b) { parent[a] = b; tree.push([i, j]); weight += w; } }
    return { weight, tree, candidates: E.length };
}

// Prim on the complete graph, O(n²): the check for the sweep
function manhattanMSTPrim(points) {
    const n = points.length, inTree = new Array(n).fill(false), best = new Array(n).fill(Infinity);
    let weight = 0; best[0] = 0;
    for (let k = 0; k < n; k++) {
        let u = -1;
        for (let v = 0; v < n; v++) if (!inTree[v] && (u < 0 || best[v] < best[u])) u = v;
        inTree[u] = true; weight += best[u];
        for (let v = 0; v < n; v++) if (!inTree[v]) best[v] = Math.min(best[v], manhattan(points[u], points[v]));
    }
    return weight;
}
// END core
