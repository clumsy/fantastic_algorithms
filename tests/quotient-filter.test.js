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
    {
    // the post's shelf: numbers with two digits, the place first
    class Shelf extends C.QuotientFilter { fingerprint(k) { return [Math.floor(k / 10), k % 10]; } }
    const shelf = new Shelf(4, 4); [12, 17, 31, 14, 45].forEach(k => shelf.insert(k)); const row = a => [...a].slice(0, 7).join('');
    ok(row(shelf.rem).slice(1, 6) === '24715' && row(shelf.occupied.map(Number)) === '0101100' && row(shelf.continuation.map(Number)) === '0011000' && row(shelf.shifted.map(Number)) === '0011110', 'marks ' + row(shelf.rem));
    ok([12, 14, 17, 31, 45].every(k => shelf.has(k)) && !shelf.has(41) && !shelf.has(21) && shelf.delete(14) && !shelf.has(14) && shelf.has(45), 'looking up');
    }
    return 'load ' + load.toFixed(2) + ', fp ' + (fp / 1e3).toFixed(2) + '%';
};
