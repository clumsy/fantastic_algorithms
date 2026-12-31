'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 3000; t++) { const a = R(2147483647), b = R(2147483647); ok(C.mulModFast(a, b) === C.mulMod(a, b), 'mulMod ' + a + ' ' + b); }
    const word = (n, k) => Array.from({ length: n }, () => 'abcd'[R(k)]).join('');
    for (let t = 0; t < 500; t++) {
        const text = word(R(80), 1 + R(3)), pat = word(1 + R(5), 1 + R(3));
        const want = []; for (let s = 0; s + pat.length <= text.length; s++) if (text.startsWith(pat, s)) want.push(s);
        ok(C.rabinKarp(text, pat).join() === want.join(), 'search ' + pat + ' in ' + text);
        ok(C.rabinKarp(text, pat, 1).join() === want.join(), 'base 1 still exact');            // bad base: many collisions, still correct
        const L = 1 + R(6); let first = -1;
        for (let s = 0; s + L <= text.length && first < 0; s++) for (let p = 0; p < s; p++) if (text.substr(p, L) === text.substr(s, L)) { first = s; break; }
        const r = C.repeatedSubstring(text, L);
        ok((r === -1) === (first === -1), 'repeat exists ' + text + ' ' + L);
        if (r >= 0) ok(text.indexOf(text.substr(r, L), r + 1) >= 0, 'repeat really repeats');
    }
    const st = { checks: 0, collisions: 0 }, text = word(1e6, 4);
    C.rabinKarp(text, 'abcdabcdab', undefined, st);
    const sb = { checks: 0, collisions: 0 }; C.rabinKarp(text.slice(0, 20000), 'abcdabcdab', 1, sb);
    ok(st.collisions === 0, 'random base collisions ' + st.collisions);
    {
    // the post's digits: found once, and with the simple sum there is one false alarm
    const sum = { checks: 0, collisions: 0 }; ok(C.rabinKarp('1432718314', '314', 1, sum).join() === '7' && sum.checks === 2 && sum.collisions === 1, 'three one four');
    }
    return 'random base: ' + st.checks + ' candidate windows, ' + st.collisions + ' collisions in 1e6; base 1 (a sum of characters): ' + sb.collisions + ' collisions in 2e4';
};
