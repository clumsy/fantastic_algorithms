'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // finite state spaces: w is exactly stationary under the MH matrix, for random w and proposals
    for (let t = 0; t < 300; t++) {
        const n = 2 + R(8), w = Array.from({ length: n }, () => 0.1 + Math.random() * 5);
        const Q = Array.from({ length: n }, () => { const r = Array.from({ length: n }, () => R(3) ? Math.random() : 0); return r; });
        for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) if (Q[x][y] > 0 && !Q[y][x]) Q[y][x] = Math.random();   // q(y|x) > 0 iff q(x|y) > 0
        Q.forEach(r => { const s = r.reduce((a, b) => a + b, 0) || 1; r.forEach((v, j) => r[j] = v / s); });
        const P = C.mhMatrix(w, Q), Z = w.reduce((a, b) => a + b, 0), pi = w.map(v => v / Z);
        ok(P.every(r => r.every(v => v >= -1e-12) && Math.abs(r.reduce((a, b) => a + b, 0) - 1) < 1e-9), 'stochastic');
        for (let y = 0; y < n; y++) { const flow = pi.reduce((s, p, x) => s + p * P[x][y], 0); ok(Math.abs(flow - pi[y]) < 1e-12, 'pi P = pi'); }
        for (let x = 0; x < n; x++) for (let y = 0; y < n; y++) ok(Math.abs(pi[x] * P[x][y] - pi[y] * P[y][x]) < 1e-12, 'detailed balance');
    }
    // continuous: N(3, 2^2) known only up to a constant
    const { chain, acceptance } = C.metropolis(x => -((x - 3) ** 2) / 8, -20, 200000, 4);
    const kept = chain.slice(2000); let m = 0; for (const v of kept) m += v; m /= kept.length;
    let v = 0; for (const x of kept) v += (x - m) ** 2; v /= kept.length;
    const ess = C.effectiveSize(kept);
    ok(Math.abs(m - 3) < 5 * 2 / Math.sqrt(ess) && Math.abs(v - 4) < 0.25, 'normal mean ' + m + ' variance ' + v);
    // a bimodal target: a narrow step gets stuck in one mode, a wide step visits both
    const logp = x => Math.log(Math.exp(-((x + 4) ** 2) / 2) + Math.exp(-((x - 4) ** 2) / 2));
    const share = s => { const c = C.metropolis(logp, -4, 50000, s).chain; let k = 0; for (const x of c) if (x > 0) k++; return k / c.length; };
    const narrow = share(0.3), wide = share(5);
    ok(narrow < 0.1 && Math.abs(wide - 0.5) < 0.1, 'mixing: narrow ' + narrow + ', wide ' + wide);
    ok(C.effectiveSize(Float64Array.from({ length: 1000 }, () => Math.random())) > 600, 'ESS of independent draws');
    {
    // the post's islands with 1, 2 and 3: the spread stays as it is, and the numbers of the bent coin
    const h = 0.5, isl = C.mhMatrix([1, 2, 3], [[0, h, h], [h, 0, h], [h, h, 0]]), nxt = [0, 1, 2].map(y => [1, 2, 3].reduce((s, w, x) => s + w * isl[x][y], 0));
    ok(nxt.every((v, k) => Math.abs(v - (k + 1)) < 1e-12) && Math.abs(isl[2][0] - 1 / 6) < 1e-12 && Math.abs(isl[1][0] - 1 / 4) < 1e-12, 'three islands ' + nxt);
    const fit = q => q ** 7 * (1 - q) ** 3; ok(fit(0.5).toFixed(3) === '0.001' && fit(0.6).toFixed(4) === '0.0018', 'bent coin');
    }
    return 'MH matrices leave the target stationary with detailed balance; N(3, 4): mean ' + m.toFixed(3) + ', variance ' + v.toFixed(3) + ', acceptance ' + acceptance.toFixed(2) + ', ESS ' + Math.round(ess) + ' of ' + kept.length + '; two modes 8 apart: step 0.3 spends ' + (100 * narrow).toFixed(1) + '% in the far mode, step 5 ' + (100 * wide).toFixed(0) + '%';
};
