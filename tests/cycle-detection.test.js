'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1500; t++) { const m = 2 + R(300), c = R(m), f = x => (x * x + c) % m, x0 = R(m);
      const seen = new Map(); let x = x0, i = 0; while (!seen.has(x)) { seen.set(x, i++); x = f(x); } const mu = seen.get(x), lam = i - mu;
      for (const r of [C.floyd(f, x0), C.brent(f, x0)]) ok(r.mu === mu && r.lambda === lam, 'mu/lambda'); }
};
