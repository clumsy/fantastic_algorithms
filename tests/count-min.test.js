'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const cm = new C.CountMin(272, 5), cu = new C.CountMin(272, 5, true), tr = new Map();
    for (let i = 0; i < 30000; i++) { const x = 'i' + Math.floor(Math.random() ** 3 * 3000); cm.add(x); cu.add(x); tr.set(x, (tr.get(x) || 0) + 1); }
    let over = 0; for (const [x, f] of tr) { ok(cm.estimate(x) >= f && cu.estimate(x) >= f && cu.estimate(x) <= cm.estimate(x), 'never under'); if (cm.estimate(x) - f > 0.01 * 30000) over++; }
    ok(over <= 0.01 * tr.size, 'epsilon bound');
};
