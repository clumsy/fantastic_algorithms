'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 2000; t++) {
        const n = 1 + R(40), k = 1 + R(n), a = Array.from({ length: n }, () => R(3) ? R(20) - 8 : R(3));
        const want = []; for (let i = k - 1; i < n; i++) want.push(Math.max(...a.slice(i - k + 1, i + 1)));
        let pushes = 0, decreasing = true;
        const got = C.windowMax(a, k, s => { pushes++; for (let x = 1; x < s.live.length; x++) if (a[s.live[x - 1]] <= a[s.live[x]]) decreasing = false; });
        ok(JSON.stringify(got) === JSON.stringify(want), 'window max ' + JSON.stringify([a, k]));
        ok(decreasing && pushes === n, 'strictly decreasing queue');
        ok(C.maxGappedSum(a, k) === C.maxGappedSumNaive(a, k), 'gapped sum ' + JSON.stringify([a, k]));
    }
    // two stacks: sliding gcd, min and a non-commutative op (string concatenation keeps the order) against brute force
    const gcd = (x, y) => { while (y) [x, y] = [y, x % y]; return x; };
    for (let t = 0; t < 1000; t++) {
        const n = 1 + R(40), k = 1 + R(n), a = Array.from({ length: n }, () => 1 + R(60));
        for (const op of [gcd, Math.min, (x, y) => String(x) + ',' + String(y)]) {
            const want = []; for (let i = k - 1; i < n; i++) want.push(a.slice(i - k + 1, i + 1).reduce((x, y) => op(x, y)));
            ok(JSON.stringify(C.windowOp(a, k, op)) === JSON.stringify(want), 'two-stack window ' + JSON.stringify([a, k]));
        }
    }
    ok(JSON.stringify(C.windowOp([12, 18, 24, 9, 27, 36], 3, gcd)) === '[6,3,3,9]', 'the example');
    // amortised: a long run does at most 2n queue operations
    const n = 200000, a = Array.from({ length: n }, () => R(1000)), Q = new C.MonoQueue();
    for (let i = 0; i < n; i++) { Q.push(i, a, a[i]); Q.expire(i - 999); }
    ok(Q.q.length <= 2 * 1000 + 64, 'memory stays O(k): ' + Q.q.length);
    const b = Array.from({ length: 20000 }, () => R(200) - 100);
    ok(C.maxGappedSum(b, 5000) === C.maxGappedSumNaive(b, 5000), 'large k');
    {
    // the post's week, and the two piles for the greatest common divisor
    const gcd2 = (a, b) => b ? gcd2(b, a % b) : a;
    ok(C.windowMax([18, 21, 19, 17, 16, 23, 20], 3).join() === '21,21,19,23,23' && C.windowOp([12, 18, 24, 9, 27, 36], 3, gcd2).join() === '6,3,3,9', 'a week in spring');
    }
    return 'sliding maxima and the gapped-sum DP match brute force on 2000 random arrays, and two-stack windows of gcd, min and concatenation on 1000';
};
