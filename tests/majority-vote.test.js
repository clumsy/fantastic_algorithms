'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 800; t++) {
      const n = 1 + R(40), s = Array.from({ length: n }, () => 'abcde'[Math.floor(Math.random() ** 2 * 5)]);
      const f = {}; s.forEach(x => f[x] = (f[x] || 0) + 1);
      const m = Object.keys(f).find(x => f[x] > n / 2); if (m !== undefined) ok(C.majority(s) === m, 'majority');
      for (const k of [2, 3, 4]) { const M = C.misraGries(s, k); ok(M.size <= k - 1, 'counters');
        for (const x in f) { const e = M.get(x) || 0; ok(e <= f[x] && e >= f[x] - n / k, 'bound'); } }
    }
    {
    // the post's nine and ten slips
    ok(C.majority([...'ABBCAABAA']) === 'A' && C.majority([...'ABC']) === 'C', 'nine slips');
    const M = C.misraGries([...'ABCBAADBAB'], 3); ok(M.size === 2 && M.get('A') === 2 && M.get('B') === 2, 'ten slips');
    }
};
