'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const tenth = Array(1e6).fill(0.1);
    const exact = C.exactSum(tenth);
    // a million copies of the double nearest 0.1 sum to 100000.0000000000055..., which rounds to 100000
    ok(exact === 100000, 'exact reference ' + exact);
    ok(Math.abs(C.naiveSum(tenth) - exact) > 1e-6, 'naive drifts ' + C.naiveSum(tenth));
    ok(C.kahanSum(tenth) === exact && C.neumaierSum(tenth) === exact, 'kahan exact');
    ok(C.kahanSum([1, 1e100, 1, -1e100]) === 0 && C.neumaierSum([1, 1e100, 1, -1e100]) === 2, 'neumaier handles a big term');
    ok(C.kahanSimplified(tenth) === C.naiveSum(tenth) && C.roundedAdditions(tenth) > 5e5 && C.roundedAdditions([1, 2, 3]) === 0, 'simplified, it is the naive loop: ' + C.roundedAdditions(tenth));
    let worstK = 0, worstN = 0;
    for (let t = 0; t < 200; t++) {
        // half the terms near 1e16, half near 1, then a final term that cancels most of the sum
        const xs = Array.from({ length: 2000 }, () => (Math.random() - 0.5) * (Math.random() < 0.5 ? 1e16 : 1));
        xs.push(-xs.reduce((a, b) => a + b, 0));
        ok(C.kahanSimplified(xs) === C.naiveSum(xs), 'simplified on mixed terms');
        const e = C.exactSum(xs), scale = xs.reduce((a, b) => a + Math.abs(b), 0);
        worstK = Math.max(worstK, Math.abs(C.kahanSum(xs) - e) / scale);
        worstN = Math.max(worstN, Math.abs(C.naiveSum(xs) - e) / scale);
    }
    ok(worstK <= 2 * Number.EPSILON && worstK < worstN / 4, 'kahan error bound ' + worstK + ' vs naive ' + worstN);
    return 'error relative to sum of |x|: naive ' + worstN.toExponential(1) + ', kahan ' + worstK.toExponential(1);
};
