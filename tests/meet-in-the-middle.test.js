'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const n = R(14), xs = Array.from({ length: n }, () => R(50) - 10), target = R(120) - 20;
        let exists = false, best = -Infinity;
        for (let m = 0; m < 1 << n; m++) { let s = 0; for (let i = 0; i < n; i++) if (m >> i & 1) s += xs[i]; if (s === target) exists = true; if (s <= target) best = Math.max(best, s); }
        const r = C.subsetSumMITM(xs, target);
        ok((r !== null) === exists, 'exists');
        if (r) ok(r.reduce((s, i) => s + xs[i], 0) === target && new Set(r).size === r.length, 'subset sums to target');
        if (xs.every(x => x >= 0)) ok(C.closestSubsetSum(xs, target) === best, 'closest ' + C.closestSubsetSum(xs, target) + ' vs ' + best);
    }
    const xs = Array.from({ length: 40 }, () => 1 + R(1e9)), pick = [...Array(40).keys()].filter(() => R(2)), target = pick.reduce((s, i) => s + xs[i], 0), st = { listed: 0 };
    const r = C.subsetSumMITM(xs, target, st);
    ok(r && r.reduce((s, i) => s + xs[i], 0) === target, '40 numbers');
    {
    // the post's receipts: 59 euros can be made in exactly one way
    const rec = [14, 9, 21, 6, 17, 30], st6 = { listed: 0 }; let ways = 0;
    for (let m = 0; m < 64; m++) if (rec.reduce((s, x, i) => s + (m >> i & 1 ? x : 0), 0) === 59) ways++;
    ok(ways === 1 && C.subsetSumMITM(rec, 59, st6).map(i => rec[i]).join() === '14,9,6,30' && st6.listed === 16, 'receipts ' + ways + ' ' + st6.listed);
    }
    return '40 numbers up to 1e9: ' + st.listed.toLocaleString() + ' sums listed instead of 2^40 = ' + (2 ** 40).toLocaleString();
};
