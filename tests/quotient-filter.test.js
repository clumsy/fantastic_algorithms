'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // against an exact set of fingerprints, with small remainders so collisions happen
    for (let t = 0; t < 60; t++) {
        const f = new C.QuotientFilter(6, 3), ref = new Map(), keys = [];
        for (let op = 0; op < 120; op++) {
            const k = 'k' + R(100), fp = f.fingerprint(k).join(',');
            if (Math.random() < 0.7 && f.count < 48) { const added = f.insert(k); ok(added === !ref.has(fp), 'insert'); ref.set(fp, true); }
            else { const del = f.delete(k); ok(del === ref.has(fp), 'delete'); ref.delete(fp); }
            for (let j = 0; j < 100; j++) { const y = 'k' + j; ok(f.has(y) === ref.has(f.fingerprint(y).join(',')), 'has ' + y); }
        }
    }
    const f = new C.QuotientFilter(14, 8), n = 12000;
    for (let i = 0; i < n; i++) f.insert('in' + i);
    for (let i = 0; i < n; i++) ok(f.has('in' + i), 'no false negatives');
    let fp = 0; for (let i = 0; i < 100000; i++) if (f.has('out' + i)) fp++;
    const load = n / f.m, expected = 1 - Math.exp(-load / 256);
    ok(Math.abs(fp / 1e5 - expected) < 0.0015, 'fp rate ' + fp / 1e5 + ' vs ' + expected);
    return 'load ' + load.toFixed(2) + ', fp ' + (fp / 1e3).toFixed(2) + '%';
};
