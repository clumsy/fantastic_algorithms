'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    ok(C.piDigits(10) === '3141592653', 'first digits ' + C.piDigits(10));
    for (const n of [1, 2, 50, 200, 768, 1000]) {
        const s = C.piDigits(n), ref = C.piMachin(n);
        ok(s.length === n, 'length ' + n);
        ok(s === ref, 'digits ' + n + ' differ at ' + [...s].findIndex((d, i) => d !== ref[i]));
    }
    return 'first 1000 digits match Machin, including the six 9s at digit 762';
};
