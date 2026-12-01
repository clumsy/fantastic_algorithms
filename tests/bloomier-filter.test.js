'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 8; t++) {
        const map = new Map(); for (let i = 0; i < 1 + R(5000); i++) map.set('k' + t + '-' + i, R(1 << 24));
        const f = C.Bloomier.build(map);
        for (const [k, v] of map) ok(f.get(k) === v, 'value for ' + k);
    }
    const map = new Map(); for (let i = 0; i < 20000; i++) map.set('in' + i, i);
    const f = C.Bloomier.build(map);
    let wrong = 0; for (let i = 0; i < 100000; i++) if (f.get('out' + i) !== null) wrong++;
    ok(Math.abs(wrong / 1e5 - 1 / 256) < 0.0012, 'non-members ' + wrong / 1e5);
    return (32 * f.cells.length / map.size).toFixed(1) + ' bits per key for 24-bit values plus an 8-bit check; ' + (wrong / 1e3).toFixed(2) + '% of non-members get a value';
};
