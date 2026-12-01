'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) {
      const U = 1 + R(30), S = new C.SparseSet(U, () => R(2 * U) - 3), ref = new Set();
      for (let op = 0; op < 200; op++) { const x = R(U), r = Math.random();
        if (r < 0.45) { ok(S.add(x) === !ref.has(x), 'add'); ref.add(x); } else if (r < 0.9) { ok(S.delete(x) === ref.has(x), 'delete'); ref.delete(x); } else { S.clear(); ref.clear(); }
        for (let y = 0; y < U; y++) ok(S.has(y) === ref.has(y), 'has'); }
    }
};
