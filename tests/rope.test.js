'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const word = () => Array.from({ length: R(12) }, () => 'abcdefgh'[R(8)]).join('');
    for (let t = 0; t < 100; t++) {
        let s = word() + word(), r = C.Rope.from(s);
        for (let op = 0; op < 100; op++) {
            if (Math.random() < 0.6) { const i = R(s.length + 1), w = word(); s = s.slice(0, i) + w + s.slice(i); r = r.insert(i, w); }
            else if (s.length) { const i = R(s.length), j = i + R(s.length - i + 1); s = s.slice(0, i) + s.slice(j); r = r.remove(i, j); }
            ok(r.toString() === s && r.length === s.length, 'content');
            if (s.length) { const i = R(s.length); ok(r.charAt(i) === s[i], 'charAt'); }
            ok(r.isBalanced(), 'balanced');
        }
    }
    let r = C.Rope.leaf(''); for (let i = 0; i < 4000; i++) r = r.insert(r.length, 'x');
    ok(r.depth <= 1.44 * Math.log2(r.length) + 3, 'depth ' + r.depth);
    {
    // the post's text: its 13th letter, and "full_" behind the 9th
    const simon = C.Rope.from('Hello_my_name_is_Simon'), full = simon.insert(9, 'full_');
    ok(simon.leaves().join('|') === 'Hello|_my_na|me_is|_Simon' && simon.weight === 11 && simon.charAt(12) === 'e' && full.leaves().join('|') === 'Hello|_my_|full_|na|me_is|_Simon' && simon.toString() === 'Hello_my_name_is_Simon', full.leaves().join('|'));
    }
    return 'appending 4000 times: depth ' + r.depth + ' for length ' + r.length;
};
