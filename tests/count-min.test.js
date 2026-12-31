'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const cm = new C.CountMin(272, 5), cu = new C.CountMin(272, 5, true), tr = new Map();
    for (let i = 0; i < 30000; i++) { const x = 'i' + Math.floor(Math.random() ** 3 * 3000); cm.add(x); cu.add(x); tr.set(x, (tr.get(x) || 0) + 1); }
    let over = 0; for (const [x, f] of tr) { ok(cm.estimate(x) >= f && cu.estimate(x) >= f && cu.estimate(x) <= cm.estimate(x), 'never under'); if (cm.estimate(x) - f > 0.01 * 30000) over++; }
    ok(over <= 0.01 * tr.size, 'epsilon bound');
    {
    // the post's fruit stall: three rows of eight boxes, with the box numbers of the figure
    const box = { apple: [3, 4, 3], kiwi: [2, 2, 5], fig: [5, 7, 1], plum: [4, 0, 4], lime: [4, 1, 3], pear: [3, 2, 4], date: [7, 7, 0] }, sold = { apple: 6, kiwi: 4, fig: 3, plum: 2, lime: 1, pear: 1, date: 1 };
    const sheet = [0, 1, 2].map(() => new Array(8).fill(0)); for (const f in sold) box[f].forEach((c, r) => sheet[r][c] += sold[f]);
    ok(Object.keys(sold).map(f => Math.min(...box[f].map((c, r) => sheet[r][c]))).join() === '6,4,3,2,1,3,1' && box.pear.map((c, r) => sheet[r][c]).join() === '7,5,3', 'fruit stall');
    }
};
