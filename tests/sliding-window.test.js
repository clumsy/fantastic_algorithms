'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) {
        const n = R(30), x = Array.from({ length: n }, () => 'abcde'[R(1 + R(5))]), k = 1 + R(4);
        const d = (i, j) => new Set(x.slice(i, j)).size;
        // brute force: windows with exactly k distinct that cannot be extended either way
        const want = [];
        for (let i = 0; i < n; i++) for (let j = i + 1; j <= n; j++) if (d(i, j) === k && (i === 0 || d(i - 1, j) > k) && (j === n || d(i, j + 1) > k)) want.push([i, j]);
        ok(JSON.stringify(C.windowsKDistinct(x, k)) === JSON.stringify(want), 'largest windows ' + x.join('') + ' k=' + k);
        let cnt = 0, best = 0; for (let i = 0; i < n; i++) for (let j = i + 1; j <= n; j++) { const q = d(i, j); if (q === k) cnt++; if (q <= k) best = Math.max(best, j - i); }
        ok(C.countExactlyK(x, k) === cnt, 'count');
        const [a, b] = C.longestAtMostK(x, k); ok(b - a === best && d(a, b) <= k, 'longest');
    }
    const n = 1e6, x = Array.from({ length: n }, () => R(50)), tr = [];
    const w = C.windowsKDistinct(x.slice(0, 10000), 10, tr);
    ok(tr.length <= 2 * 10000 + w.length, 'each pointer moves at most n times');
    {
    // the post's eleven trees with two baskets
    const trees = [...'AAPAPCPPCCA']; ok(JSON.stringify(C.windowsKDistinct(trees, 2)) === '[[0,5],[4,10],[8,11]]' && JSON.stringify(C.longestAtMostK(trees, 2)) === '[4,10]', 'eleven trees');
    }
    return 'a million values from 50: ' + C.countExactlyK(x, 10).toLocaleString() + ' windows with exactly 10 distinct values';
};
