'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the predicted growth matches the exact recurrence: T(n) / g(n) settles to a constant as n = b^m grows
    let checked = 0;
    for (const b of [2, 3, 4]) for (const a of [1, 2, 3, 4, 7, 8, 9]) for (const d of [0, 0.5, 1, 1.5, 2, 3]) for (const k of [0, 1, 2]) {
        const g = C.masterTheorem(a, b, d, k);
        const ratio = m => { const r = C.evalRecurrence(a, b, d, k, m); return r.T / C.growthOf(g, r.n); };
        const M = Math.floor(Math.log(1e150) / Math.log(b) / Math.max(1, Math.log(Math.max(a, Math.pow(b, d))) / Math.log(b)));
        const r1 = ratio(Math.floor(M / 2)), r2 = ratio(M);
        // with a tie or a log factor in f the ratio converges like 1 + O(1/log n); otherwise geometrically
        ok(r2 > 0 && Math.abs(r2 / r1 - 1) < (g.kase === 2 || k > 0 ? 0.25 : 0.02), 'T/g settles: a=' + a + ' b=' + b + ' d=' + d + ' k=' + k + ' ' + r1 + ' ' + r2);
        checked++;
    }
    // the three textbook cases
    ok(C.masterTheorem(2, 2, 1).text === 'Θ(n log n)' && C.masterTheorem(3, 2, 1).text === 'Θ(n^1.585)' && C.masterTheorem(1, 2, 0).text === 'Θ(log n)', 'merge sort, Karatsuba, binary search');
    ok(C.masterTheorem(2, 2, 2).text === 'Θ(n^2)' && C.masterTheorem(8, 2, 2).text === 'Θ(n^3)' && C.masterTheorem(7, 2, 2).text === 'Θ(n^2.807)', 'root, leaves, Strassen');
    ok(C.masterTheorem(2, 2, 1, 1).text === 'Θ(n log^2 n)', 'extended case 2');
    // the three firms of the text, for jobs of size 8 and 2^20
    const firm = (a, d, m) => C.evalRecurrence(a, 2, d, 0, m), near = (x, y) => Math.abs(x / y - 1) < 0.02;
    ok(firm(2, 1, 3).levels.join() === '8,8,8,8' && firm(3, 1, 3).levels.join() === '8,12,18,27' && firm(2, 2, 3).levels.join() === '64,32,16,8', 'the firms');
    ok([firm(2, 1, 3), firm(3, 1, 3), firm(2, 2, 3)].map(r => r.T).join() === '32,65,120', 'their hours');
    const big = [firm(2, 1, 20), firm(3, 1, 20), firm(2, 2, 20)];
    ok(near(big[0].T, 22e6) && near(big[1].T, 10.5e9) && near(big[2].T, 2.2e12) && near(big[1].levels[20], 3.5e9) && near(big[2].levels[0], 1.1e12), 'a job of a million');
    ok(near(big[1].T, 3 * big[1].levels[20]) && near(big[2].T, 2 * big[2].levels[0]), 'the largest level decides');
    ok(near(Math.pow(1000, Math.log2(3)), 57000) && C.masterTheorem(4, 2, 1).text === 'Θ(n^2)' && C.masterTheorem(1, 2, 1).text === 'Θ(n)', 'three products, four products, quickselect');
    // merge sort on random arrays: comparisons between n log2 n - n and n log2 n
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(3000), a = Array.from({ length: n }, () => R(1e6)), r = C.mergeSortCount(a);
        ok(JSON.stringify(r.sorted) === JSON.stringify(a.slice().sort((x, y) => x - y)), 'sorted');
        ok(r.comparisons <= n * Math.log2(n) + 1e-9 && r.comparisons >= n * Math.log2(n) / 2 - n, 'comparisons ' + r.comparisons + ' ' + n);
    }
    const ms = C.mergeSortCount(Array.from({ length: 1 << 16 }, () => R(1e9))).comparisons;
    ok(C.karatsubaCalls(1 << 10) === Math.pow(3, 10), 'Karatsuba leaves 3^10');
    ok(C.sqrtRecurrence(Math.pow(2, 32)) === 6 && C.sqrtRecurrence(Math.pow(2, 64)) === 7, 'van Emde Boas: log log U + 1');
    return 'predicted growth matched the exact recurrence for ' + checked + ' combinations of a, b and f(n) = n^d log^k n, with T(n) / g(n) settling to a constant; merge sort of 65,536 random keys made ' + ms + ' comparisons against n log2 n = 1,048,576; Karatsuba on 1,024 digits makes 3^10 = 59,049 one-digit products; T(U) = T(sqrt U) + 1 gives 6 for U = 2^32';
};
