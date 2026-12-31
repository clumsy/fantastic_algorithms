'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 600; t++) { const s = Array.from({ length: R(30) }, () => 'ab'[R(2)]).join(''), sa = C.suffixArray(s);
      const want = [...Array(s.length).keys()].sort((a, b) => (s.slice(a) < s.slice(b) ? -1 : 1)); ok(JSON.stringify(sa) === JSON.stringify(want), 'sa');
      const lcp = C.lcpArray(s, sa); for (let i = 1; i < sa.length; i++) { let h = 0; while (s[sa[i] + h] !== undefined && s[sa[i] + h] === s[sa[i-1] + h]) h++; ok(lcp[i] === h, 'lcp'); } }
    {
    // the post's banana
    const ba = C.suffixArray('banana'); ok(ba.join() === '5,3,1,0,4,2' && C.lcpArray('banana', ba).slice(1).join() === '1,3,0,0,2' && [...C.occurrences('banana', ba, 'nan')].join() === '2', 'banana ' + ba);
    }
};
