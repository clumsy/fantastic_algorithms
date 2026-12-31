'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let queries = 0;
    // the post's week in the shop, the hotel, the days that add up to ten, and the square of the table
    const week = [3, 5, 2, 6, 4, 7], T = C.prefixSums(week);
    ok(T.join() === '0,3,8,10,16,20,27' && C.rangeSum(T, 1, 5) === 17 && C.rangeSum(T, 2, 5) === 12 && C.countSubarraysWithSum(week, 10) === 2, 'the shop');
    ok(C.applyRangeAdds(8, [[1, 4, 5], [3, 7, 2]]).join() === '0,5,5,7,2,2,2,0', 'the hotel');
    ok(C.rectSum(C.prefixSums2D([[1, 2, 3], [4, 5, 6], [7, 8, 9]]), 1, 1, 3, 3) === 28, 'the square');
    for (let t = 0; t < 300; t++) {
        const n = R(80), a = Array.from({ length: n }, () => R(41) - 20), P = C.prefixSums(a);
        for (let q = 0; q < 50; q++) {
            const l = R(n + 1), r = l + R(n - l + 1);
            ok(C.rangeSum(P, l, r) === a.slice(l, r).reduce((x, y) => x + y, 0), 'range sum'); queries++;
        }
        // difference array against applying every update directly
        const ups = Array.from({ length: R(30) }, () => { const l = R(n + 1), r = l + R(n - l + 1); return [l, r, R(21) - 10]; });
        const direct = new Array(n).fill(0); for (const [l, r, v] of ups) for (let i = l; i < r; i++) direct[i] += v;
        ok(JSON.stringify(C.applyRangeAdds(n, ups)) === JSON.stringify(direct), 'difference array');
        // subarrays with sum k against all pairs, with negatives
        const k = R(21) - 10; let brute = 0;
        for (let l = 0; l < n; l++) { let s = 0; for (let r = l; r < n; r++) { s += a[r]; if (s === k) brute++; } }
        ok(C.countSubarraysWithSum(a, k) === brute, 'subarray count');
    }
    // 2D rectangle sums
    for (let t = 0; t < 100; t++) {
        const h = 1 + R(20), w = 1 + R(20), g = Array.from({ length: h }, () => Array.from({ length: w }, () => R(19) - 9)), S = C.prefixSums2D(g);
        for (let q = 0; q < 30; q++) {
            const r0 = R(h + 1), r1 = r0 + R(h - r0 + 1), c0 = R(w + 1), c1 = c0 + R(w - c0 + 1);
            let s = 0; for (let i = r0; i < r1; i++) for (let j = c0; j < c1; j++) s += g[i][j];
            ok(C.rectSum(S, r0, c0, r1, c1) === s, 'rectangle'); queries++;
        }
    }
    // weighted sampling: every u lands in the right interval, and frequencies follow the weights
    const wts = [1, 0, 3, 6], P = C.prefixSums(wts), cnt = [0, 0, 0, 0], N = 100000;
    for (let u = 0; u < 10; u++) ok(C.sampleIndex(P, u) === (u < 1 ? 0 : u < 4 ? 2 : 3), 'interval ' + u);
    for (let i = 0; i < N; i++) cnt[C.sampleIndex(P, Math.random() * 10)]++;
    ok(cnt[1] === 0 && Math.abs(cnt[3] / N - 0.6) < 0.01 && Math.abs(cnt[0] / N - 0.1) < 0.01, 'frequencies ' + cnt);
    return queries + ' range and rectangle sums equal direct summation; difference arrays equal applying each update; subarrays with sum k counted in one pass equal checking all pairs, with negative values, on 300 arrays; weighted sampling gave ' + cnt.map(c => (c / N).toFixed(3)).join(', ') + ' for weights 1, 0, 3, 6';
};
