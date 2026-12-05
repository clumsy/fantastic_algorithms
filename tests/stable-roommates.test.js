'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const matchings = n => { const out = [], m = new Array(n).fill(-1); const go = () => { const a = m.indexOf(-1); if (a < 0) { out.push(m.slice()); return; } for (let b = a + 1; b < n; b++) if (m[b] < 0) { m[a] = b; m[b] = a; go(); m[a] = m[b] = -1; } }; go(); return out; };
    let none = 0, some = 0;
    for (let t = 0; t < 1500; t++) {
        const n = 2 * (1 + R(5)), pref = C.randomPreferences(n);
        const stable = matchings(n).filter(m => C.blockingPairs(pref, m).length === 0), got = C.stableRoommates(pref);
        if (stable.length) { some++; ok(got && C.blockingPairs(pref, got).length === 0 && got.every((q, p) => got[q] === p), 'Irving finds a stable matching for ' + JSON.stringify(pref)); }
        else { none++; ok(got === null, 'Irving reports none for ' + JSON.stringify(pref)); }
    }
    // the classic instance with no stable matching: three who all rank someone above the others, and a fourth everyone ranks last
    ok(C.stableRoommates([[1, 2, 3], [2, 0, 3], [0, 1, 3], [0, 1, 2]]) === null, 'no stable matching');
    return 'Irving matches brute force over all perfect matchings on 1500 random instances of up to 10 people: ' + some + ' had a stable matching, ' + none + ' had none';
};
