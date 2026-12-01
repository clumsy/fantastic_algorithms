'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 150; t++) { const c = new C.Cuckoo(16, [t * 2 + 1, t * 2 + 2]), ref = new Set();
      for (let op = 0; op < 150; op++) { const x = 'k' + R(60);
        if (Math.random() < 0.7) { const r = c.insert(x); if (!r.ok) c.rehash([r.homeless]); ref.add(x); } else { ok(c.delete(x) === ref.has(x), 'delete'); ref.delete(x); }
        for (const y of ref) ok(c.has(y), 'has'); ok(c.size === ref.size, 'size'); } }
};
