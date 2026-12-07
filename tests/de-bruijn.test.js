'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const isDeBruijn = (s, k, n) => {
        if (s.length !== k ** n || s.some(x => x < 0 || x >= k)) return false;
        const seen = new Set();
        for (let i = 0; i < s.length; i++) { let w = 0; for (let j = 0; j < n; j++) w = w * k + s[(i + j) % s.length]; if (seen.has(w)) return false; seen.add(w); }
        return seen.size === k ** n;
    };
    let count = 0;
    for (let k = 1; k <= 5; k++) for (let n = 1; k ** n <= 4000 && n <= 12; n++) {
        const a = C.deBruijn(k, n), b = C.deBruijnEuler(k, n);
        ok(isDeBruijn(a, k, n), 'FKM k=' + k + ' n=' + n);
        ok(isDeBruijn(b, k, n), 'Euler k=' + k + ' n=' + n);
        count++;
    }
    // FKM gives the lexicographically smallest de Bruijn sequence: check against all binary ones of order 3 and 4
    for (const n of [3, 4]) {
        const L = 2 ** n, best = C.deBruijn(2, n).join('');
        for (let x = 0; x < 2 ** L; x++) {
            const s = [...Array(L).keys()].map(i => x >> (L - 1 - i) & 1);
            if (isDeBruijn(s, 2, n)) ok(s.join('') >= best, 'smaller sequence ' + s.join(''));
        }
    }
    ok(C.deBruijn(2, 3).join('') === '00010111', 'B(2, 3)');
    ok(isDeBruijn(C.DB32.toString(2).padStart(32, '0').split('').map(Number), 2, 5), '0x077CB531 is a de Bruijn sequence');
    for (let i = 0; i < 32; i++) ok(C.lowestBit(2 ** i | 0) === i, 'bit ' + i);
    for (let t = 0; t < 20000; t++) { const x = R(2 ** 32) | 0; ok(C.lowestBit(x) === (x === 0 ? -1 : 31 - Math.clz32(x & -x)), 'lowestBit ' + x); }
    return 'FKM and the Euler-tour construction give de Bruijn sequences for ' + count + ' alphabets and orders (every window once); FKM is the smallest of all binary ones of order 3 and 4; lowest set bit by 0x077CB531 on all 32 powers of two and 20,000 random words';
};
