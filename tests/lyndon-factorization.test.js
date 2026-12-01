'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1500; t++) { const s = Array.from({ length: R(25) }, () => 'abc'[R(3)]).join(''), f = C.duval(s);
      ok(f.join('') === s && f.every(C.isLyndon), 'lyndon factors'); for (let i = 1; i < f.length; i++) ok(f[i - 1] >= f[i], 'non-increasing');
      if (s) { let best = s; for (let r = 1; r < s.length; r++) { const y = s.slice(r) + s.slice(0, r); if (y < best) best = y; } ok(C.leastRotation(s) === best, 'rotation'); } }
};
