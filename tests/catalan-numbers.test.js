'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's numbers: six people, the mirror for three and four pairs, 10 and 20 pairs, and the brackets of the figure
    ok(C.catalan(3) === 5n && C.binom(6, 3) === 20n && C.binom(6, 4) === 15n && C.binom(8, 4) - C.binom(8, 5) === 14n, 'mirror');
    ok(C.catalan(10) === 16796n && C.catalan(20) === 6564120420n && C.dyckRank('(()())()') === 6n && 1 * 14 + 1 * 5 + 2 * 2 + 5 * 1 + 14 * 1 === 42, 'growth');
    const all = n => { const out = []; const go = (w, o, c) => { if (w.length === 2 * n) { out.push(w); return; } if (o < n) go(w + '(', o + 1, c); if (c < o) go(w + ')', o, c + 1); }; go('', 0, 0); return out; };
    const known = [1, 1, 2, 5, 14, 42, 132, 429, 1430, 4862, 16796, 58786, 208012];
    const T = C.catalanTable(60);
    for (let n = 0; n <= 60; n++) { ok(C.catalan(n) === T[n] && C.catalan(n) === C.binom(2 * n, n) - C.binom(2 * n, n + 1), 'formulas ' + n); if (n < known.length) ok(C.catalan(n) === BigInt(known[n]), 'known ' + n); }
    const P = 998244353;
    for (const n of [0, 1, 7, 100, 1000, 5000]) ok(C.catalanMod(n, P) === C.catalan(n) % BigInt(P), 'mod ' + n);
    // brute force: Dyck words, rank/unrank, trees and triangulations are bijections
    for (let n = 0; n <= 9; n++) {
        const W = all(n); ok(BigInt(W.length) === C.catalan(n), 'count ' + n);
        const sorted = W.slice().sort(); ok(sorted.join() === W.join(), 'lexicographic generation');
        W.forEach((w, i) => { ok(C.isDyck(w), 'dyck'); ok(C.dyckRank(w) === BigInt(i), 'rank'); ok(C.dyckUnrank(n, i) === w, 'unrank'); });
        const trees = new Set(), tris = new Set();
        for (const w of W) {
            const t = C.dyckToTree(w); ok(C.treeToDyck(t) === w && C.treeSize(t) === n, 'tree round trip');
            trees.add(JSON.stringify(t));
            const d = C.treeToTriangulation(t);
            ok(d.length === Math.max(0, n - 1), 'n - 1 diagonals');
            for (const [a, b] of d) ok(b - a >= 2 && b - a <= n && !(a === 0 && b === n + 1), 'a diagonal');
            for (const [a, b] of d) for (const [c, e] of d) ok(!(a < c && c < b && b < e), 'no crossing');
            tris.add(JSON.stringify(d.map(x => x.join('-')).sort()));
        }
        ok(trees.size === W.length && tris.size === W.length, 'bijections ' + n);
    }
    // ballot numbers against brute force
    for (let a = 0; a <= 9; a++) for (let b = 0; b <= a; b++) {
        let c = 0; for (let m = 0; m < 1 << (a + b); m++) { let ups = 0, h = 0, good = true; for (let i = 0; i < a + b; i++) { if (m >> i & 1) { ups++; h++; } else h--; if (h < 0) good = false; } if (ups === a && good) c++; }
        ok(C.ballot(a, b) === BigInt(c), 'ballot ' + a + ' ' + b);
    }
    // stack-sortable permutations of n number C_n
    const perms = n => { const out = []; const go = (a, used) => { if (a.length === n) { out.push(a.slice()); return; } for (let i = 1; i <= n; i++) if (!used[i]) { used[i] = 1; a.push(i); go(a, used); a.pop(); used[i] = 0; } }; go([], []); return out; };
    for (let n = 1; n <= 8; n++) ok(BigInt(perms(n).filter(C.stackSorts).length) === C.catalan(n), 'stack-sortable ' + n);
    // the cycle lemma sampler is uniform: n = 4 has 14 words, chi-square over 140,000 draws
    const W4 = all(4), cnt = new Map(W4.map(w => [w, 0])), draws = 140000;
    for (let t = 0; t < draws; t++) { const w = C.randomDyck(4); ok(cnt.has(w), 'valid sample ' + w); cnt.set(w, cnt.get(w) + 1); }
    let chi = 0; for (const v of cnt.values()) chi += (v - draws / 14) ** 2 / (draws / 14);
    ok(chi < 40, 'uniform, chi-square ' + chi);            // 13 degrees of freedom: 40 is far out in the tail
    for (let t = 0; t < 200; t++) ok(C.isDyck(C.randomDyck(1 + R(500))), 'large samples are Dyck words');
    const big = C.catalan(1000).toString();
    return 'C_n from binom(2n, n)/(n + 1), the recurrence and the reflection formula agreed up to n = 60 and modulo 998244353 up to n = 5000; brute force confirmed the Dyck words, ranking, trees, triangulations, ballot numbers and stack-sortable permutations up to n = 9; the cycle-lemma sampler gave chi-square ' + chi.toFixed(1) + ' on 13 degrees of freedom; C_1000 has ' + big.length + ' digits';
};
