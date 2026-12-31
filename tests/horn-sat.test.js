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
    {
    // the post's rules: 0 rained, 1 freezing, 2 wet road, 3 ice, 4 no bus, 5 car broken, 6 walk
    const bus = [[[], 0], [[], 1], [[0], 2], [[2, 1], 3], [[3], 4], [[4, 5], 6]], on = v => v && [...v].map(Number).join('');
    ok(on(C.hornSat(7, bus)) === '1111100' && on(C.hornSat(7, [...bus, [[], 5]])) === '1111111' && C.hornSat(7, [...bus, [[3], -1]]) === null, 'the bus on an icy morning');
    }
};
