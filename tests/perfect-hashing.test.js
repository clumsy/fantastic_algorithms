'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 10; t++) { const keys = Array.from({ length: 1 + R(5000) }, (_, i) => t + '-' + i), h = new C.BBHash(keys, 2);
      const seen = new Set(keys.map(k => h.lookup(k))); ok(seen.size === keys.length && Math.min(...seen) === 0 && Math.max(...seen) === keys.length - 1, 'minimal perfect'); }
    {
    // the post's eight people: three rooms, and their numbers
    const hall = [], H8 = new C.BBHash('Ann Bob Cleo Dan Eve Finn Hal Kim'.split(' '), 1.5, 32, hall);
    ok(hall.map(t => t.size + ':' + t.settled).join() === '12:4,6:2,3:2' && 'Cleo Bob Hal Dan Ann Finn Kim Eve'.split(' ').every((n, i) => H8.lookup(n) === i) && H8.bits() === 21, 'eight people');
    }
};
