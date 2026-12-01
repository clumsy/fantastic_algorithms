'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 100; t++) { const T = new C.Treap(), S = new Set();
      for (let op = 0; op < 200; op++) { const k = R(80); if (Math.random() < 0.6) { ok(T.insert(k) === !S.has(k), 'insert'); S.add(k); } else { ok(T.delete(k) === S.has(k), 'delete'); S.delete(k); } }
      const want = [...S].sort((a, b) => a - b); ok(JSON.stringify(T.keys()) === JSON.stringify(want), 'keys'); want.forEach((k, i) => ok(T.kth(i) === k, 'kth')); }
    const big = new C.Treap(); for (let i = 0; i < 20000; i++) big.insert(i); ok(big.height() < 60, 'balanced: ' + big.height());
};
