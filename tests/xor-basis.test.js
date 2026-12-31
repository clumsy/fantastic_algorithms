'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1500; t++) {
        const n = R(13), w = 1 + R(12), a = Array.from({ length: n }, () => R(1 << w)), B = new C.XorBasis(12);
        a.forEach(x => B.insert(x));
        const all = new Set(); for (let m = 0; m < 1 << n; m++) { let x = 0; for (let i = 0; i < n; i++) if (m >> i & 1) x ^= a[i]; all.add(x); }
        ok(all.size === B.count(), 'count ' + all.size + ' vs ' + B.count());
        ok(Math.max(...all) === B.maxXor(), 'max');
        const sorted = [...all].sort((x, y) => x - y);
        for (let k = 0; k < sorted.length; k++) ok(B.kth(k) === sorted[k], 'kth');
        for (let q = 0; q < 20; q++) { const x = R(1 << 12); ok(B.represents(x) === all.has(x), 'represents'); }
    }
    const E = new C.XorBasis(4); [5, 9, 12, 6].forEach(x => E.insert(x));
    ok(E.rank === 3 && E.count() === 8 && E.maxXor() === 15, 'the example');
    // Lights Out 5 x 5: rank 23, so a quarter of all patterns can be cleared
    let solvable = 0, checked = 0;
    for (let t = 0; t < 4000; t++) {
        const on = R(1 << 25), s = C.lightsOut(5, on);
        if (s) {
            solvable++; ok(s.rank === 23, 'rank 23');
            let state = on; for (let i = 0; i < 25; i++) if (s.x >> i & 1) { const r = Math.floor(i / 5), c = i % 5; for (const [dr, dc] of [[0, 0], [1, 0], [-1, 0], [0, 1], [0, -1]]) { const rr = r + dr, cc = c + dc; if (rr >= 0 && rr < 5 && cc >= 0 && cc < 5) state ^= 1 << (rr * 5 + cc); } }
            ok(state === 0, 'presses clear the board'); checked++;
        }
    }
    ok(Math.abs(solvable / 4000 - 0.25) < 0.03, 'a quarter solvable: ' + solvable);
    {
    // the post's four switches: 5 and 9 stay, 12 is useless, 6 stays as 3; all four lamps are possible, the first alone isn't
    const S4 = new C.XorBasis(4); ok([5, 9, 12, 6].map(x => S4.insert(x)).join() === 'true,true,false,true', 'which switches stay');
    ok(S4.b.join() === '0,3,5,9' && S4.count() === 8 && S4.maxXor() === 15 && S4.represents(15) && !S4.represents(8) && (9 ^ 6) === 15, 'four switches ' + S4.b);
    }
    return '1500 random sets: the number of distinct subset XORs, the maximum, every k-th smallest and membership match all 2^n subsets; Lights Out 5 x 5 has rank 23: ' + solvable + ' of 4000 random boards solvable, every solution checked by pressing';
};
