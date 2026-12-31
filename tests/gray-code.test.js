'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const pop = x => { let c = 0; while (x) { c += x & 1; x >>>= 1; } return c; };
    for (let n = 1; n <= 16; n++) {
        const seen = new Set();
        for (let i = 0; i < 2 ** n; i++) {
            const g = C.gray(i); seen.add(g);
            ok(C.grayInverse(g) === i, 'inverse');
            if (i) { ok(pop(g ^ C.gray(i - 1)) === 1 && (g ^ C.gray(i - 1)) === 1 << C.flipAt(i), 'one bit changes, at flipAt'); }
        }
        ok(seen.size === 2 ** n && [...seen].every(g => g < 2 ** n), 'all codes once');
        ok(pop(C.gray(2 ** n - 1) ^ C.gray(0)) === 1, 'cyclic');
    }
    // Hanoi: legal moves only, all discs end on one peg, 2^n - 1 moves (optimal)
    for (let n = 1; n <= 12; n++) {
        const { moves, pegs } = C.hanoi(n), st = [Array.from({ length: n }, (_, k) => n - 1 - k), [], []];
        for (const [d, f, t] of moves) { ok(st[f][st[f].length - 1] === d && (!st[t].length || st[t][st[t].length - 1] > d), 'legal move'); st[t].push(st[f].pop()); }
        ok(moves.length === 2 ** n - 1 && (st[2].length === n || st[1].length === n) && st[0].length === 0, 'solved in 2^n - 1 for n = ' + n);
        ok(st[2].length === n, 'everything on the last peg for n = ' + n);
    }
    // subsets: every mask once, with the right running sum
    const v = Array.from({ length: 12 }, () => R(100) - 30), masks = new Set();
    C.subsetsByGray(v, (m, s) => { masks.add(m); ok(s === v.reduce((a, x, i) => a + (m & (1 << i) ? x : 0), 0), 'running sum'); });
    ok(masks.size === 4096, 'all subsets');
    {
    // the post's three lamps and three discs
    ok([0, 1, 2, 3, 4, 5, 6, 7].map(i => C.gray(i).toString(2).padStart(3, '0')).join() === '000,001,011,010,110,111,101,100' && C.hanoi(3).moves.map(m => m[0] + 1).join('') === '1213121', 'three lamps');
    }
    return 'codes up to 16 bits are cyclic, change one bit per step and invert; the Gray-code Hanoi solves 1 to 12 discs in 2^n - 1 legal moves; 4096 subsets with running sums';
};
