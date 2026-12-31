'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 150; t++) {
        const T = new C.SplayTree(), S = new Set();
        for (let op = 0; op < 200; op++) {
            const k = R(60), r = Math.random();
            if (r < 0.5) { ok(T.insert(k) === !S.has(k), 'insert'); S.add(k); }
            else if (r < 0.8) { ok(T.delete(k) === S.has(k), 'delete'); S.delete(k); }
            else { ok(T.has(k) === S.has(k), 'has'); if (S.has(k)) ok(T.root.key === k, 'accessed key at root'); }
        }
        ok(JSON.stringify(T.keys()) === JSON.stringify([...S].sort((a, b) => a - b)), 'order');
    }
    // sequential access touches each key once: O(n) rotations in total
    const T = new C.SplayTree(), n = 20000;
    for (let i = 0; i < n; i++) T.insert(i);
    T.rotations = 0; for (let i = 0; i < n; i++) T.has(i);
    const sequential = T.rotations / n;
    ok(sequential < 6, 'sequential access ' + sequential);
    // random access stays logarithmic amortised
    T.rotations = 0; for (let i = 0; i < n; i++) T.has(R(n));
    ok(T.rotations / n < 3 * Math.log2(n), 'random access ' + T.rotations / n);
    {
    // the post's chains: the depths after asking for 1 among seven, and the steps for 1, 2, 3, ... among 1023
    const chain = n => { const T = new C.SplayTree(); for (let i = 1; i <= n; i++) T.insert(i); return T; }, s = chain(7), all = () => [1, 2, 3, 4, 5, 6, 7].map(k => s.depthOf(k)).join('');
    const was = all(); s.has(1); ok(was === '6543210' && all() === '0342312', 'seven numbers ' + all());
    const big = chain(1023), took = [1, 2, 3, 4, 5, 6, 7].map(k => { big.rotations = 0; big.has(k); return big.rotations; }); ok(took.join() === '1022,511,257,129,66,33,21', 'the chain folds ' + took);
    }
    return 'rotations per access: sequential ' + sequential.toFixed(2) + ', random ' + (T.rotations / n).toFixed(1);
};
