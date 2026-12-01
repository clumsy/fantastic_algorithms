'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 800; t++) { const a = Array.from({ length: R(30) }, () => R(25)), { piles, lis } = C.patience(a);
      const dp = a.map(() => 1); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) if (a[j] < a[i]) dp[i] = Math.max(dp[i], dp[j] + 1);
      const L = a.length ? Math.max(...dp) : 0; ok(piles.length === L && lis.length === L, 'lis length'); for (let i = 1; i < lis.length; i++) ok(lis[i - 1] < lis[i], 'increasing');
      ok(JSON.stringify(C.patienceSort(a)) === JSON.stringify(a.slice().sort((x, y) => x - y)), 'sorted'); }
};
