'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let se = 0, N = 0;
    for (let t = 0; t < 60; t++) { const A = new Set(), B = new Set(); for (let i = 0; i < 300; i++) { const x = 'w' + R(500); if (Math.random() < 0.7) A.add(x); if (Math.random() < 0.7) B.add(x); }
      se += (C.estimate(C.minhash(A, 128), C.minhash(B, 128)) - C.jaccard(A, B)) ** 2; N++; }
    ok(Math.sqrt(se / N) < 0.07, 'rms ' + Math.sqrt(se / N)); ok(Math.abs(C.candidateProbability(0.8, 20, 5) - 0.99965) < 1e-4, 'S-curve');
};
