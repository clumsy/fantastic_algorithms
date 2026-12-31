'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(200), a = Array.from({ length: n }, () => R(1 + R(30)));
        const S = new C.BlockSums(a), b = a.slice();
        for (let k = 0; k < 50; k++) {
            if (R(2)) { const i = R(n), x = R(100); S.set(i, x); b[i] = x; }
            const l = R(n), r = l + R(n - l);
            ok(S.sum(l, r) === b.slice(l, r + 1).reduce((s, x) => s + x, 0), 'block sum');
        }
        const Q = Array.from({ length: 1 + R(200) }, () => { const l = R(n); return [l, l + R(n - l)]; });
        const { ans } = C.distinctInRanges(a, Q);
        ok(ans.every((d, i) => d === new Set(a.slice(Q[i][0], Q[i][1] + 1)).size), 'distinct counts');
    }
    // the window's total movement is O((n + q) sqrt n): compare with n sqrt q + q n / sqrt q, and with the unsorted order
    const n = 20000, q = 20000, a = Array.from({ length: n }, () => R(500)), Q = Array.from({ length: q }, () => { const l = R(n); return [l, l + R(n - l)]; });
    const { moves } = C.distinctInRanges(a, Q);
    let naive = 0, L = 0, Rr = -1; for (const [l, r] of Q) { naive += Math.abs(l - L) + Math.abs(r - Rr); L = l; Rr = r; }
    ok(moves <= 3 * n * Math.sqrt(q), 'moves ' + moves);
    {
    // the post's nine cars: four questions, 33 steps in the given order and 17 in the good one; and the 16 numbers in blocks
    const cars = [...'rbrgbyggr'], asks = [[0, 4], [5, 8], [1, 3], [6, 8]], walk = ord => { let l = 0, r = -1, s = 0; for (const k of ord) { s += Math.abs(asks[k][0] - l) + Math.abs(asks[k][1] - r); [l, r] = asks[k]; } return s; };
    const got = C.distinctInRanges(cars, asks); ok(got.ans.join() === '3,3,3,2' && got.moves === 17 && walk([0, 1, 2, 3]) === 33 && C.moOrder(asks, 9).join() === '2,0,1,3', 'nine cars ' + JSON.stringify(got) + ' ' + walk([0, 1, 2, 3]));
    }
    return 'block sums and distinct counts match brute force; 20000 queries on 20000 elements: the window moved ' + (moves / 1e6).toFixed(1) + ' million steps in Mo order, ' + (naive / 1e6).toFixed(0) + ' million in the given order';
};
