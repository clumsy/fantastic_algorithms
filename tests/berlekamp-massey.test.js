'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const P = C.P, mul = C.mulMod, mod = C.modP;
    ok(mul(P - 1, P - 1) === 1 && mul(123456789, 987654321) === Number(123456789n * 987654321n % BigInt(P)), 'mulMod');
    // does some recurrence of length l fit all of s? Gaussian elimination mod P on the l unknowns
    const fits = (s, l) => {
        const rows = [];
        for (let i = l; i < s.length; i++) rows.push([...Array(l).keys()].map(j => s[i - 1 - j]).concat([s[i]]));
        let r = 0;
        for (let col = 0; col < l && r < rows.length; col++) {
            const p = rows.findIndex((row, k) => k >= r && row[col] !== 0);
            if (p < 0) continue;
            [rows[r], rows[p]] = [rows[p], rows[r]];
            const inv = C.powMod(rows[r][col], P - 2);
            rows[r] = rows[r].map(x => mul(x, inv));
            rows.forEach((row, k) => { if (k !== r && row[col]) { const f = row[col]; rows[k] = row.map((x, j) => mod(x - mul(f, rows[r][j]))); } });
            r++;
        }
        return rows.slice(r).every(row => row[l] === 0);    // no row reads 0 = nonzero
    };
    let count = 0;
    for (let t = 0; t < 600; t++) {
        const d = R(7), c = Array.from({ length: d }, () => R(3) === 0 ? 0 : R(P)), s = Array.from({ length: d }, () => R(P));
        const N = 2 * d + 6 + R(10);
        for (let i = d; i < N; i++) { let x = 0; for (let j = 0; j < d; j++) x = (x + mul(c[j], s[i - 1 - j])) % P; s.push(x); }
        const got = C.berlekampMassey(s), L = got.length;
        ok(L <= d, 'longer than the generating recurrence');
        for (let i = L; i < N; i++) { let x = 0; for (let j = 0; j < L; j++) x = (x + mul(got[j], s[i - 1 - j])) % P; ok(x === s[i], 'does not reproduce the terms'); }
        if (L > 0) ok(!fits(s, L - 1), 'not the shortest: length ' + (L - 1) + ' also fits');
        // n-th term: against direct iteration
        const far = [...s]; for (let i = N; i < 400; i++) { let x = 0; for (let j = 0; j < L; j++) x = (x + mul(got[j], far[i - 1 - j])) % P; far.push(x); }
        for (const n of [0, 1, L, N - 1, 150, 399]) ok(C.nthTerm(got, s, n) === far[n], 'n-th term ' + n);
        count++;
    }
    // Fibonacci; 3 x n domino tilings; a sequence that is not a low-order recurrence gets length about N/2
    ok(JSON.stringify(C.berlekampMassey([1, 1, 2, 3, 5, 8, 13])) === '[1,1]', 'Fibonacci');
    ok(C.nthTerm([1, 1], [0, 1], 90) === Number(2880067194370816120n % BigInt(P)), 'F(90)');
    const dom = C.berlekampMassey([1, 0, 3, 0, 11, 0, 41, 0, 153, 0]);
    ok(JSON.stringify(dom) === JSON.stringify([0, 4, 0, P - 1]), 'domino tilings ' + dom);
    const primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53];
    ok(C.berlekampMassey(primes).length === 8, 'primes');
    {
    // the post's dominoes and the rules on the way
    const dom = C.berlekampMassey([1, 3, 11, 41, 153, 571]).map(v => v > C.P / 2 ? v - C.P : v), upTo = k => C.berlekampMassey([1, 3, 11, 41].slice(0, k)).map(v => v > C.P / 2 ? v - C.P : v).join();
    ok(dom.join() === '4,-1' && upTo(2) === '3' && upTo(3) === '3,2' && upTo(4) === '4,-1', 'dominoes ' + dom);
    }
    return 'shortest recurrence on ' + count + ' random sequences of order up to 6 mod 998244353 (reproduces every term, and no shorter one fits by Gaussian elimination); n-th term equal to direct iteration; Fibonacci, F(90), 3 x n domino tilings';
};
