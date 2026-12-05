// BEGIN core
// Online bipartite matching: the right-hand vertices (say, ad slots) are known in advance; the
// left-hand ones (users) arrive one at a time with their edges, and each must be matched at once,
// for good, or never. Greedy (match to any free neighbour) gets at least half the maximum, and an
// adversary can hold it to exactly half. Ranking (Karp, Vazirani, Vazirani 1990): fix a random
// order of the right side once, and always match to the free neighbour that comes first in it.
// Its expected size is at least (1 - 1/e) of the maximum, about 0.632, and no online algorithm
// does better.
function greedyOnline(nRight, arrivals, pick = free => free[0]) {
    const used = new Array(nRight).fill(false); let size = 0;
    for (const nb of arrivals) { const free = nb.filter(v => !used[v]); if (free.length) { used[pick(free)] = true; size++; } }
    return size;
}

function ranking(nRight, arrivals, rand = Math.random, onStep = null) {
    const rank = [...Array(nRight).keys()];
    for (let i = rank.length - 1; i > 0; i--) { const j = Math.floor(rand() * (i + 1)); [rank[i], rank[j]] = [rank[j], rank[i]]; }
    const pos = new Array(nRight); rank.forEach((v, k) => pos[v] = k);
    const mate = new Array(nRight).fill(-1); let size = 0;
    arrivals.forEach((nb, u) => {
        let best = -1; for (const v of nb) if (mate[v] < 0 && (best < 0 || pos[v] < pos[best])) best = v;
        if (best >= 0) { mate[best] = u; size++; }
        if (onStep) onStep({ u, v: best, mate: mate.slice(), pos });
    });
    return { size, mate, pos };
}

function maxBipartite(nRight, arrivals) {         // Kuhn's augmenting paths, offline, for comparison
    const mate = new Array(nRight).fill(-1);
    const tryU = (u, seen) => { for (const v of arrivals[u]) if (!seen[v]) { seen[v] = true; if (mate[v] < 0 || tryU(mate[v], seen)) { mate[v] = u; return true; } } return false; };
    let size = 0; arrivals.forEach((_, u) => { if (tryU(u, new Array(nRight).fill(false))) size++; });
    return size;
}

// the hard instance: n users, n slots; user i can use slots i..n-1 (an upper triangle).
// A perfect matching exists (user i takes slot i), but greedy picking the last slot gets n/2.
function triangleInstance(n) { return Array.from({ length: n }, (_, i) => Array.from({ length: n - i }, (_, k) => i + k)); }
// END core
