'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the two-state chain: 0 always goes to 1; 1 goes to 0 or stays, half and half. Stationary (1/3, 2/3).
    const f = (x, u) => x === 0 ? 1 : (u < 0.5 ? 0 : 1);
    let zeros = 0, fwdZeros = 0; const S = 30000;
    for (let s = 1; s <= S; s++) { if (C.cftpAll(2, f, s).state === 0) zeros++; if (C.forwardCoupling(2, f, s) === 0) fwdZeros++; }
    ok(Math.abs(zeros / S - 1 / 3) < 0.012, 'CFTP gives 1/3: ' + zeros / S);
    ok(fwdZeros === 0, 'forward coupling never outputs 0');
    // a random small chain on 5 states, written as f(x, u) by inverting each row's cumulative probabilities
    let tv = 0, chains = 0;
    for (let t = 0; t < 4; t++) {
        const n = 5, P = Array.from({ length: n }, () => { const r = Array.from({ length: n }, () => Math.random() + 0.05); const z = r.reduce((a, b) => a + b, 0); return r.map(x => x / z); });
        const g = (x, u) => { let c = 0; for (let j = 0; j < n; j++) { c += P[x][j]; if (u < c) return j; } return n - 1; };
        let pi = new Array(n).fill(1 / n); for (let k = 0; k < 500; k++) pi = pi.map((_, j) => pi.reduce((s, p, i) => s + p * P[i][j], 0));
        const cnt = new Array(n).fill(0), M = 20000;
        for (let s = 1; s <= M; s++) cnt[C.cftpAll(n, g, 1000 * t + s).state]++;
        const d = cnt.reduce((s, c, j) => s + Math.abs(c / M - pi[j]), 0) / 2;
        ok(d < 0.015, 'random chain total variation ' + d);
        tv = Math.max(tv, d); chains++;
    }
    // Ising on a 3 x 3 torus: compare the distribution of the magnetisation with exact enumeration of all 512 states
    const L = 3, beta = 0.3, n = 9, exact = new Map(); let Z = 0;
    for (let m = 0; m < 512; m++) {
        const s = [...Array(n)].map((_, i) => m >> i & 1 ? 1 : -1); let E = 0;
        for (let i = 0; i < n; i++) { const x = i % L, y = (i - x) / L; E += s[i] * s[y * L + (x + 1) % L] + s[i] * s[((y + 1) % L) * L + x]; }
        const w = Math.exp(beta * E), M = s.reduce((a, b) => a + b, 0); exact.set(M, (exact.get(M) || 0) + w); Z += w;
    }
    const got = new Map(), K = 20000;
    for (let s = 1; s <= K; s++) { const r = C.isingCFTP(L, beta, s); const M = r.spins.reduce((a, b) => a + b, 0); got.set(M, (got.get(M) || 0) + 1); }
    let d = 0; for (const [M, w] of exact) d += Math.abs((got.get(M) || 0) / K - w / Z); d /= 2;
    ok(d < 0.015, 'Ising 3 x 3 total variation ' + d);
    // a larger grid coalesces quickly when hot and slowly nearer the critical point; deep in the cold phase the
    // all-+ and all-- chains stay in their own phases for an exponentially long time
    const hot = C.isingCFTP(32, 0.2, 7), warm = C.isingCFTP(32, 0.35, 7), cold = C.isingCFTP(16, 0.7, 7, 256);
    ok(hot && warm && hot.sweeps < warm.sweeps && cold === null, 'coalescence on 32 x 32: ' + (hot && hot.sweeps) + ', ' + (warm && warm.sweeps) + ', ' + cold);
    return 'the two-state chain: CFTP gives state 0 with frequency ' + (zeros / S).toFixed(3) + ' (exact 1/3), coupling into the future never; ' + chains + ' random 5-state chains within total variation ' + tv.toFixed(3) + '; Ising on a 3 x 3 torus within ' + d.toFixed(3) + ' of exact enumeration; 32 x 32 coalesced in ' + hot.sweeps + ' and ' + warm.sweeps + ' sweeps at beta 0.2 and 0.35, and 16 x 16 did not within 256 at beta 0.7';
};
