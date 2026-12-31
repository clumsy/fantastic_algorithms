'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    ok(C.piDigits(10) === '3141592653', 'first digits ' + C.piDigits(10));
    for (const n of [1, 2, 50, 200, 768, 1000]) {
        const s = C.piDigits(n), ref = C.piMachin(n);
        ok(s.length === n, 'length ' + n);
        ok(s === ref, 'digits ' + n + ' differ at ' + [...s].findIndex((d, i) => d !== ref[i]));
    }
    {
    // the post's first step with five places: the 3, and what stays on each place
    const five = [2, 2, 2, 2, 2], stays = []; let carry = 0; for (let i = 4; i > 0; i--) { const x = 10 * five[i] + carry, q = Math.floor(x / (2 * i + 1)); stays.push(x + ':' + x % (2 * i + 1) + ':' + q * i); carry = q * i; }
    ok(stays.join(' ') === '20:2:8 28:0:12 32:2:12 32:2:10' && 20 + carry === 30 && C.piDigits(772).slice(762, 768) === '999999' && C.piDigits(772)[768] !== '9', 'five places ' + stays);
    }
    return 'first 1000 digits match Machin, including the six 9s at digit 762';
};
