'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const arr = n => Array.from({ length: n }, () => R(21) - 10);
    let cases = 0;
    for (let t = 0; t < 3000; t++) {
        const n = 1 + R(25), a = t % 7 === 0 ? arr(n).map(x => -Math.abs(x) - 1) : arr(n);
        let best = -Infinity;
        for (let i = 0; i < n; i++) { let s = 0; for (let j = i; j < n; j++) { s += a[j]; best = Math.max(best, s); } }
        const k = C.maxSubarray(a);
        ok(k.sum === best && a.slice(k.lo, k.hi).reduce((x, y) => x + y, 0) === best && k.hi > k.lo, 'kadane ' + a);
        ok(C.maxSubarrayDC(a) === best, 'divide and conquer');
        // circular: every start and every length up to n
        let cb = -Infinity;
        for (let i = 0; i < n; i++) { let s = 0; for (let l = 0; l < n; l++) { s += a[(i + l) % n]; cb = Math.max(cb, s); } }
        ok(C.maxCircular(a) === cb, 'circular ' + a);
        const L = 1 + R(n);
        let lb = -Infinity;
        for (let i = 0; i < n; i++) { let s = 0; for (let j = i; j < n; j++) { s += a[j]; if (j - i + 1 >= L) lb = Math.max(lb, s); } }
        ok(C.maxSubarrayMinLength(a, L) === lb, 'min length');
        cases++;
    }
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(7), m = 1 + R(7), M = Array.from({ length: n }, () => arr(m));
        let best = -Infinity;
        for (let a = 0; a < n; a++) for (let b = a + 1; b <= n; b++) for (let c = 0; c < m; c++) for (let d = c + 1; d <= m; d++) { let s = 0; for (let i = a; i < b; i++) for (let j = c; j < d; j++) s += M[i][j]; best = Math.max(best, s); }
        const r = C.maxSubmatrix(M);
        let s = 0; for (let i = r.top; i < r.bottom; i++) for (let j = r.left; j < r.right; j++) s += M[i][j];
        ok(r.sum === best && s === best, '2D');
    }
    // a million elements in one pass
    const big = arr(1000000), t0 = Date.now(), K = C.maxSubarray(big), ms = Date.now() - t0;
    ok(C.maxSubarrayDC(big) === K.sum, 'big');
    {
    // the post's eight days: what was earned since the start, and the best stretch from day 3 to day 6
    const shop = [2, -3, 4, -1, 2, 1, -5, 3]; let now = 0; const since = shop.map(x => (now = now <= 0 ? x : now + x)), top = C.maxSubarray(shop);
    ok(since.join() === '2,-1,4,3,5,6,1,4' && JSON.stringify(top).match(/-?[0-9]+/g).join() === '6,2,6', 'eight days ' + since + ' ' + JSON.stringify(top));
    }
    return 'Kadane, divide and conquer, the circular and minimum-length variants matched all subarrays on ' + cases + ' random arrays; the O(n^2 m) rectangle matched all rectangles on 300 matrices; a million elements took ' + ms + ' ms';
};
