'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
      const n = 1 + R(10), w = Array.from({ length: n }, () => (R(5) === 0 ? 0 : 1 + R(9))); if (w.every(v => !v)) w[0] = 1;
      const tot = w.reduce((a, b) => a + b), T = C.buildAlias(w), area = new Array(n).fill(0);
      for (let i = 0; i < n; i++) { area[i] += T.prob[i]; if (T.prob[i] < 1) area[T.alias[i]] += 1 - T.prob[i]; }
      for (let i = 0; i < n; i++) ok(Math.abs(area[i] / n - w[i] / tot) < 1e-9, 'column areas');
    }
};
