'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1000; t++) { const s = Array.from({ length: R(30) }, () => 'ab'[R(2)]).join(''), { d1, d2 } = C.manacher(s);
      for (let i = 0; i < s.length; i++) { let k = 0; while (i - k >= 0 && i + k < s.length && s[i - k] === s[i + k]) k++; ok(d1[i] === k, 'd1');
        let e = 0; while (i - e - 1 >= 0 && i + e < s.length && s[i - e - 1] === s[i + e]) e++; ok(d2[i] === e, 'd2'); }
      const lp = C.longestPalindrome(s); ok(lp === [...lp].reverse().join(''), 'palindrome'); ok(lp.length === Math.max(0, ...d1.map(v => 2 * v - 1), ...d2.map(v => 2 * v)), 'longest');
      const fr = C.manacherSteps(s); ok(fr[fr.length - 1].d1.join() === d1.join(), 'steps give the same radii'); }
};
