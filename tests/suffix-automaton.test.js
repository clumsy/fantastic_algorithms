'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 400; t++) {
        const n = R(30), s = Array.from({ length: n }, () => 'abc'[R(t % 2 ? 2 : 3)]).join(''), A = C.suffixAutomaton(s);
        const subs = new Set(); for (let i = 0; i < n; i++) for (let j = i + 1; j <= n; j++) subs.add(s.slice(i, j));
        ok(C.distinctSubstrings(A) === subs.size, 'distinct substrings ' + s);
        if (n >= 2) ok(A.len.length <= 2 * n - 1, 'states <= 2n - 1');
        if (n >= 3) ok(C.transitionCount(A) <= 3 * n - 4, 'transitions <= 3n - 4');
        for (let q = 0; q < 10; q++) {
            const p = Array.from({ length: 1 + R(4) }, () => 'abc'[R(3)]).join('');
            let c = 0; for (let i = 0; i + p.length <= n; i++) if (s.startsWith(p, i)) c++;
            ok(C.occurrences(A, p) === c, 'occurrences of ' + p + ' in ' + s);
        }
        const u = Array.from({ length: R(20) }, () => 'abc'[R(3)]).join('');
        let best = 0; for (let i = 0; i < u.length; i++) for (let j = i + 1; j <= u.length; j++) if (j - i > best && s.includes(u.slice(i, j))) best = j - i;
        const lcs = C.longestCommonSubstring(A, u); ok(lcs.length === best && s.includes(lcs) && u.includes(lcs), 'lcs');
    }
    const n = 1e6, s = Array.from({ length: n }, () => 'acgt'[R(4)]).join(''), A = C.suffixAutomaton(s);
    return 'a million random DNA letters: ' + A.len.length.toLocaleString() + ' states (' + (A.len.length / n).toFixed(2) + ' n), ' + C.transitionCount(A).toLocaleString() + ' transitions, ' + C.distinctSubstrings(A).toExponential(3) + ' distinct substrings';
};
