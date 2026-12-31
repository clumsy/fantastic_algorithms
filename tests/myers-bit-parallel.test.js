'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 5000; t++) { const p = Array.from({ length: R(31) }, () => 'acgt'[R(4)]).join(''), x = Array.from({ length: R(40) }, () => 'acgt'[R(4)]).join('');
      ok(C.myers(p, x) === C.editDistance(p, x), 'distance ' + p + ' ' + x); }
    {
    // the post's column and its carry
    const seen = []; ok(C.myers('kitten', 'sitting', seen) === 3 && seen.length === 7 && C.myers('kiten', 'kitten') === 1 && (((1 & 7) + 7) ^ 7) === 15, 'kitten and sitting ' + seen);
    }
};
