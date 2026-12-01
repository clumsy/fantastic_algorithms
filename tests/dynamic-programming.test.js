'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const ed = (a, b) => { const d = Array.from({ length: a.length + 1 }, (_, i) => [i]); for (let j = 1; j <= b.length; j++) d[0][j] = j;
      for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) d[i][j] = Math.min(d[i-1][j] + 1, d[i][j-1] + 1, d[i-1][j-1] + (a[i-1] === b[j-1] ? 0 : 1)); return d[a.length][b.length]; };
    for (let t = 0; t < 300; t++) { const a = Array.from({ length: R(8) }, () => 'abc'[R(3)]).join(''), b = Array.from({ length: R(8) }, () => 'abc'[R(3)]).join('');
      const E = C.editDistance(a, b); ok(E[a.length][b.length] === ed(a, b), 'edit');
      const p = C.traceback('edit', a, b, E); ok(p[p.length - 1][0] === 0 && p[p.length - 1][1] === 0, 'path'); }
    ok(C.countWays([1, 2, 5], 5, true)[5] === 4 && C.countWays([1, 2, 3], 4, false)[4] === 7, 'loop order');
    ok(C.lcs('abcde', 'ace')[5][3] === 3, 'lcs');
};
