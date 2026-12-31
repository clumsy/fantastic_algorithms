'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1500; t++) { const s = Array.from({ length: R(25) }, () => 'abc'[R(3)]).join(''), f = C.duval(s);
      ok(f.join('') === s && f.every(C.isLyndon), 'lyndon factors'); for (let i = 1; i < f.length; i++) ok(f[i - 1] >= f[i], 'non-increasing');
      if (s) { let best = s; for (let r = 1; r < s.length; r++) { const y = s.slice(r) + s.slice(0, r); if (y < best) best = y; } ok(C.leastRotation(s) === best, 'rotation'); } }
    {
    // the post's banana: the cuts lie where an ending comes before all earlier ones, for random words too
    ok(C.duval('banana').join() === 'b,an,an,a' && C.duval('cocoa').join() === 'co,co,a' && C.duval('ananz').length === 1 && C.leastRotation('banana') === 'abanan', 'banana');
    for (let t = 0; t < 2000; t++) { const w = Array.from({ length: 1 + R(12) }, () => 'abc'[R(3)]).join(''), at = []; let best = null, p = 0; for (let k = 0; k < w.length; k++) if (best === null || w.slice(k) < best) { best = w.slice(k); at.push(k); }
      ok(C.duval(w).map(x => (p += x.length) - x.length).join() === at.join(), 'records are cuts: ' + w); }
    }
};
