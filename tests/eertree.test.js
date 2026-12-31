'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1000; t++) {
        const s = Array.from({ length: R(30) }, () => 'ab'[R(2)]).join(''), occ = new Map();
        for (let i = 0; i < s.length; i++) for (let j = i + 1; j <= s.length; j++) { const w = s.slice(i, j); if (w === [...w].reverse().join('')) occ.set(w, (occ.get(w) || 0) + 1); }
        const T = C.Eertree.build(s), names = T.palindromes(), counts = T.occurrences();
        ok(T.distinct() === occ.size, 'distinct count');
        for (let v = 2; v < names.length; v++) { ok(names[v].length === T.len[v] && occ.get(names[v]) === counts[v], 'occurrences of ' + names[v]); }
        ok(T.len.length - 2 <= s.length, 'at most n distinct palindromes');
    }
    const T = C.Eertree.build('a'.repeat(100000));
    ok(T.distinct() === 100000, 'linear on aaaa');
    {
    // the post's word: seven palindromes, and how often e and ee occur
    const e7 = C.Eertree.build('eertree'), nm = e7.palindromes(), oc = e7.occurrences(), n = w => oc[nm.indexOf(w)]; ok(e7.distinct() === 7 && n('e') === 4 && n('ee') === 2 && nm[e7.link[nm.indexOf('eertree')]] === 'ee' && C.Eertree.build('TOMATO').distinct() === 4, 'eertree');
    }
};
