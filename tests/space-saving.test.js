'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) {
        const k = 2 + R(8), n = 1 + R(400), S = new C.SpaceSaving(k), f = new Map();
        for (let i = 0; i < n; i++) { const x = 'x' + Math.floor(Math.random() ** 2 * 30); S.add(x); f.set(x, (f.get(x) || 0) + 1); }
        let minC = Infinity; for (const [, c] of S.counts) minC = Math.min(minC, c);
        for (const [x, fx] of f) {
            const e = S.estimate(x);
            if (S.counts.has(x)) ok(e.low <= fx && fx <= e.count && e.count - fx <= n / k, 'bounds');
            else ok(fx <= minC, 'missing items are rare');
            if (fx > n / k) ok(S.counts.has(x), 'heavy hitter kept');
        }
        ok([...S.counts.values()].reduce((a, b) => a + b, 0) === n, 'counts sum to n');
    }
    {
    // the post's eleven calls with three lines
    const book = new C.SpaceSaving(3), pages = [...'ABACABDAEAB'].map(x => { book.add(x); return [...book.counts].map(([k, v]) => k + v + (book.errors.get(k) || '')).sort().join(' '); });
    ok(pages[5] === 'A3 B2 C1' && pages[6] === 'A3 B2 D21' && pages[8] === 'A4 D21 E32' && pages[10] === 'A5 B32 E32', 'three lines: ' + pages.join(', '));
    }
};
