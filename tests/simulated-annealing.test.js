'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const pts = (n, seed) => { const r = C.mulberry(seed); return Array.from({ length: n }, () => [r(), r()]); };
    // small instances: annealing finds the optimum that Held-Karp finds
    const heldKarp = P => {
        const n = P.length, d = (u, v) => Math.hypot(P[u][0] - P[v][0], P[u][1] - P[v][1]), F = new Float64Array((1 << n) * n).fill(Infinity);
        F[1 * n + 0] = 0;
        for (let S = 1; S < 1 << n; S += 2) for (let v = 0; v < n; v++) { const f = F[S * n + v]; if (f === Infinity) continue; for (let w = 1; w < n; w++) if (!(S >> w & 1)) { const T = S | 1 << w; if (f + d(v, w) < F[T * n + w]) F[T * n + w] = f + d(v, w); } }
        let best = Infinity; for (let v = 1; v < n; v++) best = Math.min(best, F[((1 << n) - 1) * n + v] + d(v, 0)); return best;
    };
    let optimal = 0, small = 0;
    for (let t = 0; t < 60; t++) {
        const n = 5 + R(6), P = pts(n, 100 + t), opt = heldKarp(P), a = C.annealTour(P, { moves: 20000, seed: t + 1 });
        ok(a.tour.slice().sort((x, y) => x - y).every((v, i) => v === i), 'a permutation');
        ok(a.length >= opt - 1e-9, 'never below the optimum');
        if (a.length <= opt + 1e-9) optimal++; small++;
    }
    ok(optimal >= small - 2, 'optimal on small instances ' + optimal + '/' + small);
    // 200 cities: annealing beats plain 2-opt descent from random starts, and is close to the
    // Beardwood-Halton-Hammersley estimate 0.7124 sqrt(n A) for large random instances
    const P = pts(200, 7), runs = 5;
    let sa = 0, two = 0, saBest = Infinity, twoBest = Infinity, up = 0, acc = 0;
    for (let s = 1; s <= runs; s++) {
        const a = C.annealTour(P, { seed: s }), b = C.twoOptDescent(P, s);
        sa += a.length; two += b.length; saBest = Math.min(saBest, a.length); twoBest = Math.min(twoBest, b.length); up += a.uphill; acc += a.accepted;
        ok(Math.abs(a.length - C.tourLength(P, a.tour)) < 1e-9, 'tracked length');
    }
    sa /= runs; two /= runs;
    ok(sa < two, 'annealing beats descent on average ' + sa + ' ' + two);
    // at a fixed temperature the chain visits states in proportion to exp(-E/T)
    const E = [0, 1, 1, 2, 3, 0.5], T = 0.8, v = C.metropolisVisits(E, T, 2000000, 3);
    const Z = E.reduce((s, e) => s + Math.exp(-e / T), 0);
    E.forEach((e, i) => ok(Math.abs(v[i] - Math.exp(-e / T) / Z) < 0.005, 'Boltzmann ' + i + ' ' + v[i]));
    const cold = C.metropolisVisits(E, 0.05, 200000, 4);
    ok(cold[0] > 0.99, 'cold chain sits in the minimum ' + cold[0]);
    {
    // the post's hill: the chances of going up by 1 and by 2 at three temperatures
    const up = (d, T) => Math.exp(-d / T); ok([2, 1, 0.5].map(T => [up(1, T), up(2, T), up(3, T)].map(p => (100 * p).toFixed(p < 0.01 ? 1 : 0)).join('/')).join() === '61/37/22,37/14/5,14/2/0.2' && Math.round(1 / up(1, 0.1) / 1000) === 22, 'over the hill');
    }
    return 'annealing matched Held-Karp on ' + optimal + ' of ' + small + ' small instances; on 200 random cities it averaged ' + sa.toFixed(3) + ' against ' + two.toFixed(3) + ' for 2-opt descent from random starts (best ' + saBest.toFixed(3) + ' and ' + twoBest.toFixed(3) + '; estimate 0.7124 sqrt(200) = ' + (0.7124 * Math.sqrt(200)).toFixed(3) + '), with ' + (100 * up / acc).toFixed(0) + '% of accepted moves uphill; at fixed T the visits matched exp(-E/T) within 0.005';
};
