'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's eleven words: a search for cat within 1 compares four of them, and all four are answers
    const eleven = new C.BKTree(C.levenshtein); 'bat cat bath boat books mat bats brother cart bo boot'.split(' ').forEach(w => eleven.insert(w));
    let compared = []; const old = eleven.dist; eleven.dist = (a, b) => { compared.push(a === 'cat' && b !== 'cat' ? b : a === 'cat' ? 'cat' : a); return old(a, b); };
    const near = eleven.within('cat', 1); eleven.dist = old;
    ok(compared.length === 4 && JSON.stringify(near).match(/bat|cat|mat|cart/g).sort().join() === 'bat,cart,cat,mat', 'cat: ' + compared + ' ' + JSON.stringify(near));
    // edit distance against the full table on random strings
    const full = (a, b) => { const D = Array.from({ length: a.length + 1 }, (_, i) => Array.from({ length: b.length + 1 }, (_, j) => i === 0 ? j : j === 0 ? i : 0)); for (let i = 1; i <= a.length; i++) for (let j = 1; j <= b.length; j++) D[i][j] = Math.min(D[i - 1][j] + 1, D[i][j - 1] + 1, D[i - 1][j - 1] + (a[i - 1] === b[j - 1] ? 0 : 1)); return D[a.length][b.length]; };
    const word = (n, al = 'abcdefgh') => Array.from({ length: n }, () => al[R(al.length)]).join('');
    for (let t = 0; t < 3000; t++) { const a = word(R(9)), b = word(R(9), 'abc'); ok(C.levenshtein(a, b) === full(a, b), 'levenshtein'); }
    // a dictionary of random words that mutate from a few roots, so there are clusters of near neighbours
    const roots = Array.from({ length: 300 }, () => word(4 + R(6))), words = new Set();
    while (words.size < 10000) { let w = roots[R(roots.length)].split(''); for (let e = R(4); e > 0; e--) { const i = R(w.length + 1), op = R(3); if (op === 0) w.splice(i, 0, 'abcdefgh'[R(8)]); else if (op === 1 && w.length > 1) w.splice(Math.min(i, w.length - 1), 1); else w[Math.min(i, w.length - 1)] = 'abcdefgh'[R(8)]; } words.add(w.join('')); }
    const W = [...words], T = new C.BKTree(C.levenshtein);
    W.forEach(w => ok(T.insert(w), 'insert'));
    ok(!T.insert(W[0]) && T.size === W.length, 'duplicates are refused');
    // range queries against a scan of every word, for radius 0 to 3, counting distance computations
    const frac = [0, 0, 0, 0];
    for (let t = 0; t < 50; t++) {
        const q = t % 2 ? W[R(W.length)] : word(4 + R(6));
        for (let k = 0; k <= 3; k++) {
            const st = { dist: 0 }, got = T.within(q, k, st), want = W.map(w => [w, C.levenshtein(q, w)]).filter(([, d]) => d <= k).sort((x, y) => x[1] - y[1] || (x[0] < y[0] ? -1 : 1));
            ok(got.length === want.length && got.every(([w, d], i) => w === want[i][0] && d === want[i][1]), 'within ' + [q, k]);
            frac[k] += st.dist / W.length / 50;
        }
        const st = { dist: 0 }, nb = T.nearest(q, st), bd = Math.min(...W.map(w => C.levenshtein(q, w)));
        ok(nb[1] === bd && C.levenshtein(q, nb[0]) === bd, 'nearest');
    }
    // Hamming distance on 20-bit numbers is a metric too
    const H = new C.BKTree(C.hamming), nums = Array.from({ length: 5000 }, () => R(1 << 20));
    nums.forEach(x => H.insert(x));
    const uniq = [...new Set(nums)];
    for (let t = 0; t < 100; t++) { const q = R(1 << 20), k = R(5); const got = H.within(q, k).map(([w]) => w).sort((a, b) => a - b), want = uniq.filter(w => C.hamming(q, w) <= k).sort((a, b) => a - b); ok(got.join() === want.join(), 'hamming'); }
    return 'edit distance matched the full table; range queries on ' + W.length.toLocaleString('en-US') + ' words matched a full scan, computing ' + frac.map((f, k) => (100 * f).toFixed(2) + '% (k = ' + k + ')').join(', ') + ' of the distances; nearest neighbours matched; Hamming-distance queries on 20-bit numbers matched too; tree depth ' + T.depth();
};
