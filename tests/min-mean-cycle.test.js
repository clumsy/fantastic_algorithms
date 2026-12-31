'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const brute = (n, E) => {                     // every simple cycle by DFS from its smallest vertex
        let best = Infinity;
        const w = Array.from({ length: n }, () => new Array(n).fill(Infinity));
        for (const [u, v, c] of E) w[u][v] = Math.min(w[u][v], c);
        const go = (s, v, len, cnt, seen) => {
            for (let x = s; x < n; x++) if (w[v][x] < Infinity) {
                if (x === s) best = Math.min(best, (len + w[v][x]) / (cnt + 1));
                else if (!(seen & (1 << x))) go(s, x, len + w[v][x], cnt + 1, seen | (1 << x));
            }
        };
        for (let s = 0; s < n; s++) go(s, s, 0, 0, 1 << s);
        return best;
    };
    let withCycle = 0;
    for (let t = 0; t < 500; t++) {
        const n = 1 + R(6), E = Array.from({ length: R(3 * n) }, () => [R(n), R(n), R(21) - 10]);
        const r = C.minMeanCycle(n, E), b = brute(n, E);
        if (b === Infinity) { ok(r === null, 'no cycle'); continue; }
        withCycle++;
        ok(r && Math.abs(r.mean - b) < 1e-9, 'mean ' + (r && r.mean) + ' vs ' + b);
        ok(r.cycle && r.cycle.length >= 1, 'cycle returned');
        const m = r.cycle.reduce((s, x, i) => s + C.edgeWeight(E, x, r.cycle[(i + 1) % r.cycle.length]), 0) / r.cycle.length;
        ok(Math.abs(m - b) < 1e-9, 'cycle has the minimum mean');
    }
    return withCycle + ' random graphs with cycles agree with brute force';
    {
    // the post's three stops
    const tram = C.minMeanCycle(3, [[0, 1, 4], [1, 0, 2], [1, 2, 1], [2, 1, 3], [2, 0, 2]]);
    ok(tram.mean === 2 && tram.cycle.slice().sort().join() === '1,2', 'the tram');
    }
};
