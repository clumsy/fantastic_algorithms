'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const perms = a => a.length <= 1 ? [a] : a.flatMap((x, i) => perms([...a.slice(0, i), ...a.slice(i + 1)]).map(q => [x, ...q]));
    for (let n = 1; n <= 6; n++) {
        const all = perms([...Array(n).keys()]);           // generated in lexicographic order
        all.forEach((p, i) => { ok(C.rankPermutation(p) === BigInt(i), 'rank'); ok(C.unrankPermutation(n, i).join() === p.join(), 'unrank'); });
    }
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(60), p = [...Array(n).keys()]; for (let i = n - 1; i > 0; i--) { const j = R(i + 1); [p[i], p[j]] = [p[j], p[i]]; }
        ok(C.unrankPermutation(n, C.rankPermutation(p)).join() === p.join(), 'round trip n=' + n);
    }
    const f = C.factorials(52);
    ok(C.unrankPermutation(52, f[52] - 1n).join() === [...Array(52).keys()].reverse().join(), 'last of 52!');
    return '52! = ' + f[52].toString().length + '-digit number of deck orders';
};
