'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let sat = 0;
    for (let t = 0; t < 1000; t++) {
        const n = 1 + R(7), F = Array.from({ length: R(2 * n) + 1 }, () => [Array.from({ length: R(3) }, () => R(n)), R(n + 2) - 2 < 0 ? -1 : R(n)]);
        const v = C.hornSat(n, F), models = [];
        for (let m = 0; m < 1 << n; m++) { const a = Array.from({ length: n }, (_, i) => !!(m >> i & 1)); if (F.every(([b, h]) => !b.every(x => a[x]) || (h >= 0 && a[h]))) models.push(a); }
        ok((v !== null) === (models.length > 0), 'satisfiable?');
        if (v) {
            sat++;
            ok(models.some(a => a.join() === v.join()), 'is a model');
            ok(models.every(a => v.every((x, i) => !x || a[i])), 'smallest model: true only where every model is true');
        }
    }
    return sat + ' of 1000 random Horn formulas satisfiable; each answer is the least model';
};
