'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) { const k = 1 + R(7), U = 1 << k, V = new C.VEB(k), S = new Set();
      for (let op = 0; op < 80; op++) { const x = R(U); if (Math.random() < 0.6) { V.insert(x); S.add(x); } else if (S.has(x)) { V.delete(x); S.delete(x); }
        const sorted = [...S].sort((a, b) => a - b);
        for (let y = 0; y < U; y++) { ok(V.member(y) === S.has(y), 'member');
          ok((V.successor(y) ?? undefined) === sorted.find(z => z > y), 'successor'); ok((V.predecessor(y) ?? undefined) === [...sorted].reverse().find(z => z < y), 'predecessor'); } } }
};
