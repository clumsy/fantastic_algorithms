'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 600; t++) {
        const s = Array.from({ length: R(40) }, () => 'abcd'[R(1 + R(4))]).join(''), u = s + C.SENTINEL;
        const rot = Array.from({ length: u.length }, (_, i) => u.slice(i) + u.slice(0, i)).sort();
        ok(C.bwt(s) === rot.map(r => r[r.length - 1]).join(''), 'matches sorted rotations: ' + s);
        ok(C.inverseBwt(C.bwt(s)) === s, 'inverts');
    }
    const text = 'it was the best of times it was the worst of times it was the age of wisdom it was the age of foolishness '.repeat(40);
    const L = C.bwt(text), m = C.moveToFront(L);
    ok(C.inverseBwt(L) === text, 'long text inverts');
    const zeros = m.filter(x => x === 0).length / m.length;
    {
    // the post's word
    const an = C.bwt('ananas'); ok(an.replace(C.SENTINEL, '$') === 's$nnaaa' && C.inverseBwt(an) === 'ananas', 'ananas');
    }
    return 'Dickens x 40: ' + C.runs(text).toLocaleString() + ' runs before, ' + C.runs(L).toLocaleString() + ' after; ' + (100 * zeros).toFixed(0) + '% zeros after move-to-front';
};
