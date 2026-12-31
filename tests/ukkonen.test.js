'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 600; t++) {
        const k = 1 + R(4), s = Array.from({ length: 1 + R(40) }, () => 'abcd'[R(k)]).join(''), T = C.suffixTree(s);
        // every substring is found with the right count, and nothing else is
        const subs = new Map(); for (let i = 0; i < s.length; i++) for (let j = i + 1; j <= s.length; j++) { const x = s.slice(i, j); subs.set(x, (subs.get(x) || 0) + 1); }
        for (const [x, c] of subs) ok(C.contains(T, x) && C.countOccurrences(T, x) === c, 'substring ' + x + ' of ' + s);
        for (let q = 0; q < 20; q++) { const x = Array.from({ length: 1 + R(6) }, () => 'abcde'[R(k + 1)]).join(''); ok(C.contains(T, x) === subs.has(x), 'non-substring ' + x); }
        ok(C.distinctSubstrings(T) === subs.size, 'distinct substrings ' + C.distinctSubstrings(T) + ' vs ' + subs.size + ' for ' + s);
        const lr = C.longestRepeat(T), want = Math.max(0, ...[...subs].filter(([, c]) => c >= 2).map(([x]) => x.length));
        ok(lr.length === want && (lr === '' || subs.get(lr) >= 2), 'longest repeat of ' + s);
        ok(T.start.length <= 2 * (s.length + 1), 'at most 2n nodes');
    }
    // linear size and time on a long text
    const s = Array.from({ length: 200000 }, () => 'acgt'[R(4)]).join(''), t0 = Date.now(), T = C.suffixTree(s);
    ok(T.start.length <= 2 * s.length + 2, 'nodes');
    {
    // the post's word: forks, questions, and how many endings wait after each letter
    const cocoa = C.suffixTree('cocoa'); ok(C.longestRepeat(cocoa) === 'co' && C.distinctSubstrings(cocoa) === 12 && C.countOccurrences(cocoa, 'o') === 2 && C.contains(cocoa, 'oc') && !C.contains(cocoa, 'ca'), 'questions about cocoa');
    const waits = []; C.suffixTree('cocoa', s => waits.push(s.remaining)); ok(waits.slice(0, 5).join() === '0,0,1,2,0', 'waiting: ' + waits);
    }
    return 'substring tests, occurrence counts, distinct substrings and longest repeats match brute force on 600 random strings; 200000 random DNA letters: ' + T.start.length + ' nodes in ' + (Date.now() - t0) + ' ms';
};
