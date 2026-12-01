'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const c = {}; for (let t = 0; t < 50000; t++) { const k = [...C.floydSample(5, 3)].sort().join(''); c[k] = (c[k] || 0) + 1; }
    ok(Object.keys(c).length === 10 && Object.values(c).every(v => Math.abs(v / 50000 - 0.1) < 0.008), 'uniform subsets');
    for (let t = 0; t < 500; t++) { const n = 1 + R(30), k = R(n + 1), s = C.floydSample(n, k); ok(s.size === k && [...s].every(x => x >= 1 && x <= n), 'size'); }
};
