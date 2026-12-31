'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1500; t++) { const s = Array.from({ length: R(40) }, () => 'ab'[Math.random() < 0.7 ? 0 : 1]).join(''), st = { comparisons: 0 }, z = C.zArray(s, st);
      for (let i = 1; i < s.length; i++) { let k = 0; while (i + k < s.length && s[k] === s[i + k]) k++; ok(z[i] === k, 'z value'); }
      ok(st.comparisons <= 2 * s.length, 'linear');
      const p = Array.from({ length: 1 + R(3) }, () => 'ab'[R(2)]).join(''), want = []; for (let i = 0; i + p.length <= s.length; i++) if (s.substr(i, p.length) === p) want.push(i);
      ok(JSON.stringify(C.zSearch(s, p)) === JSON.stringify(want), 'search');
      const fr = C.zSteps(s), last = fr[fr.length - 1];        // the step-through agrees with zArray
      ok(last.line === 4 && last.Z.join() === z.join() && last.comparisons === st.comparisons, 'steps'); }
    {
    // the post's nine letters, the word in front, and the melody
    ok(C.zArray('abcabcabd').join() === '0,0,0,5,0,0,2,0,0' && C.zArray('abc$xabcab')[5] === 3 && C.zSearch('xabcab', 'abc').join() === '1' && C.zArray('abcabcab')[3] === 5, 'nine letters');
    }
};
