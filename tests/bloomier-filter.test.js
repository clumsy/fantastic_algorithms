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
    {
    // the post's four rooms with the last digit of a sum, and one name in the real thing
    const box = [0, 2, 3, 4, 4, 0, 0, 0, 0, 0], room = (...b) => b.reduce((s, x) => s + box[x], 0) % 10;
    ok([room(1, 4, 7), room(1, 5, 8), room(2, 4, 8), room(3, 5, 7)].join() === '6,2,7,4' && C.Bloomier.build(new Map([['ann', 6], ['cy', 7]])).get('cy') === 7, 'four rooms');
    }
    return (32 * f.cells.length / map.size).toFixed(1) + ' bits per key for 24-bit values plus an 8-bit check; ' + (wrong / 1e3).toFixed(2) + '% of non-members get a value';
};
