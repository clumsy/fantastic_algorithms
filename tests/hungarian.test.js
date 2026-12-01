'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const perms = n => n === 0 ? [[]] : perms(n - 1).flatMap(p => Array.from({ length: n }, (_, k) => [...p.slice(0, k), n - 1, ...p.slice(k)]));
    for (let t = 0; t < 150; t++) { const n = 1 + R(5), M = Array.from({ length: n }, () => Array.from({ length: n }, () => R(20) - 5));
      const best = Math.min(...perms(n).map(p => p.reduce((s, j, i) => s + M[i][j], 0))), h = C.hungarian(M);
      ok(h.total === best && new Set(h.assign).size === n, 'optimal');
      for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) ok(h.u[i] + h.v[j] <= M[i][j] + 1e-9, 'dual feasible'); }
};
