'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(40), a = Array.from({ length: n }, () => R(21) - 10), T = new C.LazySegTree(a);
        for (let q = 0; q < 60; q++) {
            const l = R(n), r = l + R(n - l);
            if (R(2)) { const v = R(11) - 5; for (let i = l; i <= r; i++) a[i] += v; T.add(l, r, v); }
            else { const s = T.query(l, r), sl = a.slice(l, r + 1); ok(s.sum === sl.reduce((x, y) => x + y, 0) && s.min === Math.min(...sl), 'query'); }
        }
    }
    // a query visits at most 4 nodes per level, and splits into at most 2 full nodes per level
    const n = 1 << 16, T = new C.LazySegTree(new Array(n).fill(0));
    let worst = 0, full = 0;
    for (let q = 0; q < 2000; q++) { const l = R(n), r = l + R(n - l); let v = 0, f = 0; T.query(l, r, (k, lo, hi, whole) => { v++; if (whole) f++; }); worst = Math.max(worst, v); full = Math.max(full, f); }
    ok(worst <= 4 * 17 && full <= 2 * 16, 'visits ' + worst + ', full nodes ' + full);
    {
    // the post's eight people: 2 to 6 earn 20, the smallest 1; after 3 more for each 35 and 4, and person 3 has 10
    const pay = new C.LazySegTree([5, 2, 7, 1, 4, 6, 3, 8]), q1 = pay.query(1, 5); pay.add(1, 5, 3); const q2 = pay.query(1, 5), q3 = pay.query(2, 2);
    ok(q1.sum === 20 && q1.min === 1 && q2.sum === 35 && q2.min === 4 && q3.sum === 10 && pay.query(0, 7).sum === 51, 'eight people');
    }
    return 'n = 65,536: at most ' + worst + ' nodes visited and ' + full + ' whole blocks used per query';
};
