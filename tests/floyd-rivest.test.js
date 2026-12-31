'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(t < 200 ? 50 : 3000), a = Array.from({ length: n }, () => R(t % 2 ? 10 : 1e6)), s = a.slice().sort((x, y) => x - y), k = R(n);
        const b = a.slice(); ok(C.floydRivest(b, k) === s[k], 'value');
        for (let i = 0; i < n; i++) ok(i < k ? b[i] <= b[k] : i > k ? b[i] >= b[k] : true, 'partitioned');
        ok(b.slice().sort((x, y) => x - y).join() === s.join(), 'permutation');
        ok(C.quickselect(a.slice(), k) === s[k], 'quickselect');
    }
    const n = 1000000, a = Array.from({ length: n }, () => Math.random()), k = n >> 1;
    const fr = { comparisons: 0 }, qs = { comparisons: 0 };
    C.floydRivest(a.slice(), k, 0, n - 1, fr); C.quickselect(a.slice(), k, qs);
    ok(fr.comparisons < 1.7 * n && fr.comparisons < qs.comparisons, 'Floyd-Rivest comparisons ' + fr.comparisons / n);
    {
    // the post's 21 numbers
    ok(C.floydRivest([42, 39, 4, 65, 38, 41, 98, 68, 84, 59, 72, 66, 12, 55, 77, 30, 82, 94, 87, 3, 18], 10) === 59, 'the eleventh of 21');
    }
    return 'median of 1e6: Floyd-Rivest ' + (fr.comparisons / n).toFixed(2) + 'n comparisons, quickselect ' + (qs.comparisons / n).toFixed(2) + 'n';
};
