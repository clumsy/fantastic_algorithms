'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 2000; t++) {
        const k = 1 + R(3), s = Array.from({ length: R(40) }, () => 'abc'[R(k)]).join('');
        const got = JSON.stringify(C.squares(s)), want = JSON.stringify(C.squaresNaive(s));
        ok(got === want, 'squares of ' + s + ': ' + got + ' vs ' + want);
    }
    // Thue-Morse is cube-free but has squares; the ternary square-free word has none
    let tm = '0'; while (tm.length < 256) tm += tm.split('').map(c => c === '0' ? '1' : '0').join('');
    ok(C.squares(tm).length === C.squaresNaive(tm).length, 'Thue-Morse');
    const sf = (() => { let w = ''; for (let i = 0; w.length < 200; i++) { const a = tm[i], b = tm[i + 1]; w += a === b ? '0' : a === '0' ? '1' : '2'; } return w; })();
    ok(C.squares(sf.slice(0, 200)).length === 0, 'a square-free ternary word has no squares');
    return 'every square occurrence of 2000 random strings matches brute force; a 200-letter ternary word derived from Thue-Morse has none';
};
