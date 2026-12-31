'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 150; t++) { const c = new C.Cuckoo(16, [t * 2 + 1, t * 2 + 2]), ref = new Set();
      for (let op = 0; op < 150; op++) { const x = 'k' + R(60);
        if (Math.random() < 0.7) { const r = c.insert(x); if (!r.ok) c.rehash([r.homeless]); ref.add(x); } else { ok(c.delete(x) === ref.has(x), 'delete'); ref.delete(x); }
        for (const y of ref) ok(c.has(y), 'has'); ok(c.size === ref.size, 'size'); } }
    {
    // the post's animals, and the way of the gnu
    const z = new C.Cuckoo(8, [6, 13], 16); ['ant', 'bee', 'cat', 'dog', 'eel', 'fox'].forEach(x => z.insert(x));
    ok(z.insert('gnu').path.map(([x, t, s]) => x + ' ' + 'LR'[t] + (s + 1)).join() === 'gnu L2,bee R7,cat L7,dog R2', 'the gnu moves in');
    }
};
