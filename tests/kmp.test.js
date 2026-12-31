'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 2000; t++) {
        const s = Array.from({ length: R(40) }, () => 'ab'[R(2)]).join(''), p = Array.from({ length: 1 + R(5) }, () => 'ab'[R(2)]).join('');
        const pi = C.prefixFunction(s);
        for (let i = 0; i < s.length; i++) { let b = 0; for (let L = i; L > 0; L--) if (s.slice(0, L) === s.slice(i - L + 1, i + 1)) { b = L; break; } ok(pi[i] === b, 'pi'); }
        const want = []; for (let i = 0; i + p.length <= s.length; i++) if (s.substr(i, p.length) === p) want.push(i);
        const st = { comparisons: 0 };
        ok(JSON.stringify(C.kmpSearch(s, p, st)) === JSON.stringify(want), 'search');
        ok(st.comparisons <= 2 * s.length, 'at most 2n comparisons');
        const d = C.kmpAutomaton(p, 'ab'); let state = 0; const viaDfa = [];
        for (let i = 0; i < s.length; i++) { state = d[state][s[i]]; if (state === p.length) viaDfa.push(i - p.length + 1); }
        ok(JSON.stringify(viaDfa) === JSON.stringify(want), 'automaton');
        if (t < 300) {                              // the recorded steps find the same matches, in at most 3n + 1 frames
            const st = C.kmpSteps(s, p);
            ok(st.hits.join() === want.join(), 'steps: matches');
            ok(st.frames.length <= 3 * s.length + 1 && st.frames.every(f => f.k >= 0 && f.k <= p.length), 'steps: frames');
        }
    }
    {
    // the post's word and its note, and the melody that repeats after three
    ok(C.prefixFunction('ananas').join() === '0,0,1,2,3,0' && C.kmpSearch('anananas', 'ananas').join() === '2' && C.prefixFunction('abcabcab')[7] === 5 && C.prefixFunction('abcabd').join() === '0,0,0,1,2,0', 'ananas');
    }
};
