'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) { const n = 1 + R(40), a = Array.from({ length: n }, () => R(6)), f = C.Fenwick.from(a);
      for (let q = 0; q < 10; q++) { const l = 1 + R(n), r = l + R(n - l + 1); let s = 0; for (let i = l; i <= r; i++) s += a[i - 1]; ok(f.range(l, r) === s, 'range'); }
      const tot = a.reduce((x, y) => x + y, 0), target = 1 + R(tot + 2); let pre = 0, want = n + 1; for (let i = 1; i <= n; i++) { pre += a[i - 1]; if (pre >= target) { want = i; break; } }
      ok(f.lowerBound(target) === want, 'lowerBound'); const i = 1 + R(n), d = R(5); a[i - 1] += d; f.add(i, d); ok(f.prefix(n) === tot + d, 'add');
      const fr = C.fenwickSteps(a, i, d), mid = fr.find(x => x.line === 2), last = fr[fr.length - 1];    // a and f already include d
      ok(mid.sum === f.prefix(i) && last.t.join() === C.Fenwick.from(a.map((v, k) => k === i - 1 ? v + d : v)).t.join(), 'steps'); }
    {
    // the post's sixteen days
    const days = [5, 2, 9, 1, 3, 6, 4, 8, 2, 7, 1, 5, 3, 9, 6, 2], F = C.Fenwick.from(days), went = f => { const v = []; f(j => v.push(j)); return v.join(); };
    ok(F.t.slice(1, 9).join() === '5,7,9,17,3,9,4,38' && F.prefix(7) === 30 && F.prefix(13) === 56, 'slips');
    ok(went(v => F.prefix(13, v)) === '13,12,8' && went(v => F.add(5, 0, v)) === '5,6,8,16', 'jumps');
    ok(went(v => ok(F.lowerBound(40, v) === 9, 'day 9')) === '16,8,12,10,9', 'when was it reached');
    }
};
