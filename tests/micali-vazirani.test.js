'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let graphs = 0, phasesMax = 0, pathsTotal = 0, petals = 0, longest = 0;
    for (let t = 0; t < 6000; t++) {
        const n = 1 + R(t < 3000 ? 11 : 16), p = t < 3000 ? [0.15, 0.3, 0.5, 0.8][t % 4] : (1.2 + R(20) / 10) / n, edges = [];
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < p) edges.push([u, v]);
        // half the graphs start from a random maximal matching, which leaves long augmenting paths through odd cycles
        const start = [], taken = new Array(n).fill(false);
        if (t % 2) [...edges].sort(() => Math.random() - 0.5).forEach(([u, v]) => { if (!taken[u] && !taken[v]) { taken[u] = taken[v] = true; start.push([u, v]); } });
        const key = new Set(edges.map(([u, v]) => u + ' ' + v)), isEdge = (u, v) => key.has(Math.min(u, v) + ' ' + Math.max(u, v));
        const trace = [], pairs = C.mvMatching(n, edges, trace, start), info = 'n=' + n + ' ' + JSON.stringify(edges) + ' start ' + JSON.stringify(start);
        const mate = new Array(n).fill(-1);
        start.forEach(([u, v]) => { mate[u] = v; mate[v] = u; });
        trace.forEach(({ paths, petals: pc }) => {
            petals += pc;
            const L = C.shortestAugmenting(n, edges, mate), used = new Set();
            if (!paths.length) { ok(L === Infinity, 'phase found nothing but an augmenting path of length ' + L + ' exists; ' + info); return; }
            for (const P of paths) {
                ok(P.length - 1 === L, 'path of length ' + (P.length - 1) + ', shortest ' + L + '; ' + info + ' path ' + P);
                ok(mate[P[0]] < 0 && mate[P[P.length - 1]] < 0, 'ends not free; ' + info);
                for (let k = 0; k < P.length; k++) { ok(!used.has(P[k]), 'paths share a vertex; ' + info); used.add(P[k]); }
                for (let k = 0; k + 1 < P.length; k++) ok(isEdge(P[k], P[k + 1]) && (mate[P[k]] === P[k + 1]) === (k % 2 === 1), 'not an alternating path; ' + info + ' path ' + P);
            }
            for (const P of paths) for (let k = 0; k + 1 < P.length; k += 2) { mate[P[k]] = P[k + 1]; mate[P[k + 1]] = P[k]; }
            ok(C.shortestAugmenting(n, edges, mate) > L, 'the set of paths was not maximal; ' + info);
            pathsTotal += paths.length; paths.forEach(P => { longest = Math.max(longest, P.length - 1); });
        });
        ok(pairs.length === C.maxMatchingBrute(n, edges), 'not maximum; ' + info);
        ok(pairs.every(([u, v]) => mate[u] === v), 'pairs match the trace');
        phasesMax = Math.max(phasesMax, trace.length - 1);
        graphs++;
    }
    ok(petals > 1000 && longest >= 9, 'blossoms and long paths exercised: ' + petals + ' petals, longest ' + longest);
    {
    // the post's climbers: with Hal a way of 7 steps, without him a ring and nothing to do
    const who = 'Ann Bob Cleo Dan Eve Finn Gus Hal'.split(' '), know = 'Bob Cleo, Dan Eve, Finn Gus, Ann Bob, Cleo Dan, Cleo Gus, Eve Finn, Dan Hal'.split(', ').map(e => e.split(' ').map(x => who.indexOf(x))), start = know.slice(0, 3), t8 = [], t7 = [];
    ok(C.mvMatching(8, know, t8, start).length === 4 && ['Hal Dan Eve Finn Gus Cleo Bob Ann', 'Ann Bob Cleo Gus Finn Eve Dan Hal'].includes(t8[0].paths[0].map(v => who[v]).join(' ')), 'with Hal');
    ok(C.mvMatching(7, know.slice(0, 7), t7, start).length === 3 && t7[0].petals === 1 && !t7[0].paths.length, 'without Hal');
    }
    return 'maximum on ' + graphs + ' random graphs with up to 16 vertices, half from a random maximal matching; every phase found vertex-disjoint shortest augmenting paths (' + pathsTotal + ' in all, up to length ' + longest + ', ' + petals + ' petals formed), and after each phase the shortest one left was longer; at most ' + phasesMax + ' phases';
};
