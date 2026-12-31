'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 100; t++) { const T = new C.Treap(), S = new Set();
      for (let op = 0; op < 200; op++) { const k = R(80); if (Math.random() < 0.6) { ok(T.insert(k) === !S.has(k), 'insert'); S.add(k); } else { ok(T.delete(k) === S.has(k), 'delete'); S.delete(k); } }
      const want = [...S].sort((a, b) => a - b); ok(JSON.stringify(T.keys()) === JSON.stringify(want), 'keys'); want.forEach((k, i) => ok(T.kth(i) === k, 'kth')); }
    const big = new C.Treap(); for (let i = 0; i < 20000; i++) big.insert(i); ok(big.height() < 60, 'balanced: ' + big.height());
    {
    // the post's seven numbers with their lots, then 35 with 80
    const T = new C.Treap(), show = t => t ? t.key + '(' + show(t.left) + ',' + show(t.right) + ')' : '';
    [[10, 12], [20, 63], [30, 18], [40, 40], [50, 91], [60, 55], [70, 77]].forEach(([k, p]) => T.insert(k, p / 100)); const seven = show(T.root); T.insert(35, 0.8);
    ok(seven === '50(20(10(,),40(30(,),)),70(60(,),))' && show(T.root) === '50(35(20(10(,),30(,)),40(,)),70(60(,),))', 'seven lots ' + seven + ' ' + show(T.root));
    }
};
