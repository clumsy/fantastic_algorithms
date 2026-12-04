'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1000; t++) {
        const n = 1 + R(40), w = Array.from({ length: n }, () => R(3) ? 1 + R(100) : R(3));
        const naive = C.mergeCostNaive(w), { cost, opt } = C.mergeCostKnuth(w);
        ok(cost === naive, 'merge cost ' + cost + ' vs ' + naive + ' ' + JSON.stringify(w));
        // replaying the plan gives the cost
        if (n > 1) { const plan = C.mergePlan(opt, 0, n), S = [0]; w.forEach(x => S.push(S[S.length - 1] + x)); ok(plan.length === n - 1 && plan.reduce((s, [i, , j]) => s + S[j] - S[i], 0) === cost, 'plan'); }
    }
    // the cost function satisfies the quadrangle inequality (with equality), and an arbitrary one may not
    const w = Array.from({ length: 12 }, () => 1 + R(20)), S = [0]; w.forEach(x => S.push(S[S.length - 1] + x));
    ok(C.quadrangle((i, j) => S[j] - S[i], 12), 'range sums satisfy it');
    ok(!C.quadrangle((i, j) => (j - i === 3 ? 100 : 0), 8), 'a bumpy cost does not');
    // work: about n^2 tries, against n^3 / 6
    const big = Array.from({ length: 800 }, () => 1 + R(1000)), a = {}, b = {};
    ok(C.mergeCostKnuth(big, a).cost === C.mergeCostNaive(big, b), 'big');
    return 'merge costs and plans match the O(n^3) DP on 1000 random rows; for 800 piles Knuth tried ' + (a.tries / 800 ** 2).toFixed(2) + ' n^2 splits, the plain DP ' + (b.tries / 800 ** 3).toFixed(3) + ' n^3';
};
