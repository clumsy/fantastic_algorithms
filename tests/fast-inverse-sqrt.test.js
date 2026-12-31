'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const e0 = C.maxRelativeError(0x5f3759df, 0), e1 = C.maxRelativeError(0x5f3759df, 1), e2 = C.maxRelativeError(0x5f3759df, 2);
    ok(e0 < 0.035, 'raw guess ' + e0); ok(e1 < 0.00176, 'one Newton step ' + e1); ok(e2 < 5e-6, 'two steps ' + e2);
    for (const x of [1e-30, 1e-10, 0.5, 2, 3, 1e10, 1e30]) ok(Math.abs(C.fastInvSqrt(x) * Math.sqrt(x) - 1) < 0.00176, 'range ' + x);
    ok(C.maxRelativeError(0x5f375a86, 1) < e1, 'Lomont constant is better after one step');
    {
    // the post's three: guess without and with the smaller number, and after one step
    ok([C.fastInvSqrt(3, 0x5f400000, 0), C.fastInvSqrt(3, 0x5f3759df, 0), C.fastInvSqrt(3)].map(v => v.toFixed(4)).join() === '0.6250,0.5912,0.5768' && C.fastInvSqrt(4, 0x5f400000, 0) === 0.5, 'one over the root of three');
    }
    return 'max relative error: guess ' + e0.toFixed(4) + ', 1 step ' + e1.toExponential(2) + ', 2 steps ' + e2.toExponential(1);
};
