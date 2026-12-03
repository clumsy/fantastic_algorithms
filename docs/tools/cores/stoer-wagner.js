// BEGIN core
// Stoer-Wagner: the minimum cut of an undirected graph with non-negative edge
// weights, deterministically, in n - 1 phases of O(n^2) each. A phase grows a set
// by always adding the vertex most tightly connected to it; the last vertex added,
// cut off from everything else, is a minimum cut between the last two vertices.
// Then those two are merged, and the best cut over all phases is the answer.
function stoerWagner(W, onPhase = null) {         // W: symmetric n x n matrix of weights
    const n = W.length, w = W.map(r => r.slice()), groups = Array.from({ length: n }, (_, i) => [i]);
    let active = Array.from({ length: n }, (_, i) => i), best = { weight: Infinity, side: [] };
    while (active.length > 1) {
        const conn = new Map(active.map(v => [v, 0])), order = [], added = new Set();
        let prev = -1, last = -1, cutOfPhase = 0;
        for (let k = 0; k < active.length; k++) {
            let pick = -1;
            for (const v of active) if (!added.has(v) && (pick < 0 || conn.get(v) > conn.get(pick))) pick = v;
            if (k === active.length - 1) cutOfPhase = conn.get(pick);
            added.add(pick); order.push(pick); prev = last; last = pick;
            for (const v of active) if (!added.has(v)) conn.set(v, conn.get(v) + w[pick][v]);
        }
        if (onPhase) onPhase({ order: order.slice(), cut: cutOfPhase, side: groups[last].slice(), merge: [prev, last] });
        if (cutOfPhase < best.weight) best = { weight: cutOfPhase, side: groups[last].slice() };
        for (const v of active) if (v !== prev && v !== last) { w[prev][v] += w[last][v]; w[v][prev] = w[prev][v]; }
        groups[prev].push(...groups[last]);       // merge last into prev
        active = active.filter(v => v !== last);
    }
    return best;
}

function cutWeight(W, side) {
    const S = new Set(side); let c = 0;
    for (let u = 0; u < W.length; u++) for (let v = u + 1; v < W.length; v++) if (S.has(u) !== S.has(v)) c += W[u][v];
    return c;
}
// END core
