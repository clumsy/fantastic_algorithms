'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 3000; t++) {
        const s = Array.from({ length: R(25) }, () => 'abc'[R(3)]).join('');
        let best = s; for (let r = 1; r < s.length; r++) { const y = s.slice(r) + s.slice(0, r); if (y < best) best = y; }
        const k = C.boothRotation(s);
        ok(s.slice(k) + s.slice(0, k) === best, 'least rotation of ' + s + ' at ' + k);
    }
    {
    // the post's bracelet, read from two different beads
    const least = s => { const k = C.boothRotation(s); return k + s.slice(k) + s.slice(0, k); }; ok(least('BANANA') === '5ABANAN' && least('NANABA') === '3ABANAN', 'the bracelet');
    }
};
