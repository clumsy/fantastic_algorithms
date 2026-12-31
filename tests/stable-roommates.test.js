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
    {
    // the post's friends: six questions and done, then the ring, then all cases with four people
    const heard = []; ok(C.stableRoommates([[1, 2, 3], [2, 0, 3], [0, 3, 1], [2, 0, 1]], s => heard.push(s)).join() === '1,0,3,2' && heard.map(s => s.kind).join() === 'propose,propose,propose,propose,propose,propose,done', 'six questions');
    const round = []; ok(C.stableRoommates([[1, 2, 3], [2, 0, 3], [3, 0, 1], [0, 1, 2]], s => round.push(s)).join() === '1,0,3,2' && round[4].note === 'A ring: 1 turns to 0, 3 turns to 2', 'the ring: ' + round[4].note);
    const orders = a => a.length < 2 ? [a] : a.flatMap((x, i) => orders([...a.slice(0, i), ...a.slice(i + 1)]).map(r => [x, ...r])), lists = [0, 1, 2, 3].map(p => orders([0, 1, 2, 3].filter(x => x !== p)));
    let cases = 0, without = 0; for (const a of lists[0]) for (const b of lists[1]) for (const c of lists[2]) for (const d of lists[3]) { cases++; if (!C.stableRoommates([a, b, c, d])) without++; }
    ok(cases === 1296 && without === 48, 'no plan in ' + without + ' of ' + cases);
    }
    return 'Irving matches brute force over all perfect matchings on 1500 random instances of up to 10 people: ' + some + ' had a stable matching, ' + none + ' had none';
};
