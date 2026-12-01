'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const keys = Array.from({ length: 20000 }, (_, i) => 'in' + i), f = C.XorFilter.build(keys);
    ok(keys.every(k => f.has(k)), 'no false negatives');
    let fp = 0; for (let i = 0; i < 100000; i++) if (f.has('out' + i)) fp++; ok(Math.abs(fp / 1e5 - 1 / 256) < 0.0012, 'fp rate ' + fp / 1e5);
};
