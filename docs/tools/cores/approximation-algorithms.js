// BEGIN core
// Two classic approximation algorithms for NP-hard covering problems, and exact
// solvers for small inputs to compare them with.

// Set cover, greedy: repeatedly take the set covering the most uncovered elements.
// At most H(d) = 1 + 1/2 + ... + 1/d times the optimum, d the largest set size.
function greedySetCover(nElements, sets) {
    const covered = new Uint8Array(nElements), chosen = [];
    let left = nElements;
    while (left > 0) {
        let best = -1, gain = 0;
        sets.forEach((s, i) => { let g = 0; for (const e of s) if (!covered[e]) g++; if (g > gain) { gain = g; best = i; } });
        if (best < 0) return null;                // some element is in no set
        chosen.push(best);
        for (const e of sets[best]) if (!covered[e]) { covered[e] = 1; left--; }
    }
    return chosen;
}

// Vertex cover, 2-approximation: both ends of every edge of a maximal matching.
// Any cover needs one end of each matched edge, and the matched edges are disjoint.
function matchingVertexCover(n, edges) {
    const inCover = new Uint8Array(n), cover = [];
    for (const [u, v] of edges) if (!inCover[u] && !inCover[v]) { inCover[u] = inCover[v] = 1; cover.push(u, v); }
    return cover;
}

// exact minimum vertex cover by branching on an uncovered edge: one of its ends is in. O(2^k m)
function exactVertexCover(n, edges) {
    let best = null;
    const go = (chosen, inC) => {
        if (best && chosen.length >= best.length) return;
        const e = edges.find(([u, v]) => !inC[u] && !inC[v]);
        if (!e) { best = chosen.slice(); return; }
        for (const x of e) { inC[x] = 1; chosen.push(x); go(chosen, inC); chosen.pop(); inC[x] = 0; }
    };
    go([], new Uint8Array(n));
    return best;
}

// exact minimum set cover over all subsets of the sets, for a few sets: O(2^m)
function exactSetCover(nElements, sets) {
    const masks = sets.map(s => s.reduce((m, e) => m | (1 << e), 0)), full = (1 << nElements) - 1;
    let best = null;
    for (let pick = 0; pick < 1 << sets.length; pick++) {
        let m = 0, k = 0;
        for (let i = 0; i < sets.length; i++) if (pick >> i & 1) { m |= masks[i]; k++; }
        if (m === full && (!best || k < best.length)) best = sets.map((_, i) => i).filter(i => pick >> i & 1);
    }
    return best;
}

const harmonic = d => { let h = 0; for (let i = 1; i <= d; i++) h += 1 / i; return h; };
// END core
