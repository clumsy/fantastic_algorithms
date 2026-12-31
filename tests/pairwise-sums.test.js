'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // brute force: every multiset of n values in [lo, hi], grouped by its multiset of pairwise sums
    function allSets(n, lo, hi, f) { const out = []; const rec = (start, cur) => { if (cur.length === n) { out.push(cur.slice()); return; } for (let x = start; x <= hi; x++) { cur.push(x); rec(x, cur); cur.pop(); } }; rec(lo, []); return out; }
    let groups = 0, ambiguous = 0;
    for (const n of [3, 4, 5, 6, 8]) {
        const by = new Map();
        for (const v of allSets(n, 0, n <= 4 ? 14 : n <= 6 ? 9 : 6)) { const k = C.pairSums(v).join(); if (!by.has(k)) by.set(k, []); by.get(k).push(v.join()); }
        for (const [k, sets] of by) {
            const got = C.fromPairSums(k.split(',').map(Number)).map(v => v.join()).sort(), want = sets.slice().sort();
            // the search returns every answer, including ones with values outside the brute-force range
            ok(want.every(w => got.includes(w)), 'pair sums ' + [n, k, got, want]);
            got.forEach(s => ok(C.pairSums(s.split(',').map(Number)).join() === k, 'reproduces'));
            groups++; if (want.length > 1) ambiguous++;
            if (want.length > 1) ok(n === 4 || n === 8, 'only powers of two are ambiguous: n = ' + n);
        }
    }
    // large random sets, with negative values and repeats
    for (let t = 0; t < 200; t++) {
        const n = 3 + R(40), v = Array.from({ length: n }, () => R(2001) - 1000).sort((a, b) => a - b);
        const got = C.fromPairSums(C.pairSums(v));
        ok(got.some(g => g.join() === v.join()), 'random recovered');
        if (n !== 4 && n !== 8 && n !== 16 && n !== 32) ok(got.length === 1, 'unique');
    }
    // turnpike: random point sets are recovered up to mirror image, and every answer reproduces the distances
    let tp = 0;
    for (let t = 0; t < 300; t++) {
        const n = 2 + R(14), p = [...new Set([0, ...Array.from({ length: n - 1 }, () => 1 + R(60))])].sort((a, b) => a - b);
        const D = C.distances(p), got = C.turnpike(D), w = p[p.length - 1], mir = p.map(x => w - x).reverse();
        ok(got.some(g => g.join() === p.join() || g.join() === mir.join()), 'turnpike recovered ' + p);
        got.forEach(g => ok(C.distances(g).join() === D.join(), 'turnpike reproduces'));
        tp++;
    }
    // homometric sets: different sets, same distances
    const h1 = [0, 1, 4, 10, 12, 17], h2 = [0, 1, 8, 11, 13, 17];
    ok(C.distances(h1).join() === C.distances(h2).join(), 'homometric example');
    const hs = C.turnpike(C.distances(h1)).map(g => g.join()), either = h => hs.includes(h.join()) || hs.includes(h.map(x => 17 - x).reverse().join());
    ok(either(h1) && either(h2), 'both found ' + hs);
    // two 4-sets with the same pairwise sums (found by search)
    const a = [0, 2, 3, 3], b = [1, 1, 2, 4];
    ok(C.pairSums(a).join() === C.pairSums(b).join() && C.fromPairSums(C.pairSums(a)).length === 2, 'ambiguous 4-set');
    {
    // the post's five parcels and four villages, and the slip with two answers
    ok(C.pairSums([3, 5, 8, 14, 20]).join() === '8,11,13,17,19,22,23,25,28,34' && JSON.stringify(C.fromPairSums(C.pairSums([3, 5, 8, 14, 20]))) === '[[3,5,8,14,20]]', 'five parcels');
    ok(C.turnpike([2, 3, 5, 7, 8, 10]).length === 1 && C.distances([0, 2, 7, 10]).join() === '2,3,5,7,8,10' && C.fromPairSums([2, 3, 3, 5, 5, 6]).length === 2, 'villages');
    }
    return 'pairwise sums of all ' + groups + ' small multisets were inverted exactly, ' + ambiguous + ' of them with two answers, all for n = 4 or 8; random sets of up to 42 values were recovered; turnpike recovered ' + tp + ' random point sets up to mirror image, and found both homometric sets 0,1,4,10,12,17 and 0,1,8,11,13,17';
};
