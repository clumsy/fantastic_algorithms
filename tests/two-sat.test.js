'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const holds = (v, l) => (l & 1) ? !v[l >> 1] : v[l >> 1];
    let sat = 0;
    for (let t = 0; t < 1000; t++) {
        const n = 1 + R(7), F = Array.from({ length: R(3 * n) }, () => [R(2 * n), R(2 * n)]);
        const v = C.twoSat(n, F);
        let any = false;
        for (let m = 0; m < 1 << n && !any; m++) { const a = Array.from({ length: n }, (_, i) => !!(m >> i & 1)); if (F.every(([x, y]) => holds(a, x) || holds(a, y))) any = true; }
        ok((v !== null) === any, 'satisfiable?');
        if (v) { sat++; ok(F.every(([x, y]) => holds(v, x) || holds(v, y)), 'assignment satisfies'); }
    }
    ok(C.lit(3) === 6 && C.neg(3) === 7, 'literal encoding');
    return sat + ' of 1000 random formulas satisfiable, all agreeing with brute force';
};
