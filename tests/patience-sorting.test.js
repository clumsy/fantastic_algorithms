'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 800; t++) { const a = Array.from({ length: R(30) }, () => R(25)), { piles, lis } = C.patience(a);
      const dp = a.map(() => 1); for (let i = 0; i < a.length; i++) for (let j = 0; j < i; j++) if (a[j] < a[i]) dp[i] = Math.max(dp[i], dp[j] + 1);
      const L = a.length ? Math.max(...dp) : 0; ok(piles.length === L && lis.length === L, 'lis length'); for (let i = 1; i < lis.length; i++) ok(lis[i - 1] < lis[i], 'increasing');
      ok(JSON.stringify(C.patienceSort(a)) === JSON.stringify(a.slice().sort((x, y) => x - y)), 'sorted'); }
    {
    // the post's eight cards
    const eight = C.patience([5, 2, 8, 6, 3, 6, 9, 7]); ok(JSON.stringify(eight.piles) === '[[5,2],[8,6,3],[6],[9,7]]' && eight.lis.join() === '2,3,6,7', 'eight cards');
    let sum = 0; for (let t = 0; t < 400; t++) { const a = [...Array(52).keys()]; for (let i = 51; i > 0; i--) { const j = R(i + 1); [a[i], a[j]] = [a[j], a[i]]; } sum += C.patience(a).piles.length; } ok(sum / 400 > 10.8 && sum / 400 < 12.4, 'a pack: ' + sum / 400);
    }
};
