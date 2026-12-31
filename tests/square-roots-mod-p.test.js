'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const isPrime = n => { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; };
    const primes = []; for (let n = 3; n < 1500; n++) if (isPrime(n)) primes.push(n);
    // every residue modulo every odd prime below 1500, against squaring all of them
    let cases = 0;
    for (const p of primes) {
        const P = BigInt(p), sq = new Map();
        for (let x = 0; x < p; x++) { const y = x * x % p; if (!sq.has(y)) sq.set(y, []); sq.get(y).push(x); }
        let squares = 0;
        for (let a = 0; a < p; a++) {
            const want = sq.get(a) || null, A = BigInt(a);
            const leg = C.legendre(A, P);
            ok(leg === (a === 0 ? 0 : want ? 1 : -1), 'Euler criterion ' + a + ' mod ' + p);
            ok(C.jacobi(A, P) === leg, 'Jacobi = Legendre ' + a + ' mod ' + p);
            const got = C.sqrtMod(A, P);
            ok(JSON.stringify(got && got.map(Number)) === JSON.stringify(want), 'roots of ' + a + ' mod ' + p);
            for (const f of [C.sqrtTonelli, C.sqrtCipolla]) {
                const x = f(A, P);
                ok(want ? x !== null && x * x % P === A : x === null, 'root of ' + a + ' mod ' + p);
            }
            if (a && want) squares++;
            cases++;
        }
        ok(squares === (p - 1) / 2, 'half the nonzero residues are squares mod ' + p);
    }
    // the Jacobi symbol modulo odd composites is the product of the Legendre symbols of the prime factors
    for (let n = 3; n < 600; n += 2) {
        const f = []; let m = n; for (let d = 3; d * d <= m; d += 2) while (m % d === 0) { f.push(d); m /= d; } if (m > 1) f.push(m);
        for (let a = -5; a < 2 * n; a += 1 + R(3)) {
            const want = f.reduce((s, q) => s * C.legendre(BigInt(a), BigInt(q)), 1);
            ok(C.jacobi(BigInt(a), BigInt(n)) === want, 'Jacobi (' + a + ' | ' + n + ')');
        }
    }
    // large primes: 3 and 1 mod 4, and 998244353 = 119 * 2^23 + 1 with a long power-of-two tower
    const big = [(1n << 127n) - 1n, (1n << 255n) - 19n, 998244353n, 1000000007n, (1n << 61n) - 1n];
    const rnd = p => { let x = 0n; for (let k = 0; k < 9; k++) x = (x << 32n) | BigInt(R(2 ** 32)); return x % p; };
    let maxSteps = 0;
    for (const p of big) for (let t = 0; t < 60; t++) {
        const x0 = rnd(p), a = x0 * x0 % p, roots = C.sqrtMod(a, p);
        ok(roots && roots.includes(x0) && roots.every(x => x * x % p === a), 'roots mod a big prime');
        const st = [], x1 = C.sqrtTonelli(a, p, st), x2 = C.sqrtCipolla(a, p);
        ok(x1 * x1 % p === a && x2 * x2 % p === a, 'Tonelli and Cipolla mod a big prime');
        ok(st.length - 1 <= st[0].s, 'at most s rounds');
        if (p === 998244353n) maxSteps = Math.max(maxSteps, st.length - 1);
        const z = rnd(p); if (C.legendre(z, p) === -1) ok(C.sqrtMod(z, p) === null && C.sqrtCipolla(z, p) === null, 'a non-square has no root');
    }
    return cases + ' residues modulo the odd primes below 1500 match brute force, as do Jacobi symbols for odd n below 600; roots modulo 2^127 - 1, 2^255 - 19, 998244353, 10^9 + 7 and 2^61 - 1 square back, with up to ' + maxSteps + ' Tonelli-Shanks rounds for 998244353';
    {
    // the post's clocks with 13, 23 and 41 hours
    const sq13 = [...Array(12)].map((_, i) => (i + 1) ** 2 % 13); ok(sq13.join() === '1,4,9,3,12,10,10,12,3,9,4,1' && C.powMod(13n, 6n, 23n) === 6n && 36 % 23 === 13, 'squares');
    ok(125 % 41 === 2 && 5 * 9 % 41 === 4 && 2 * 38 % 41 === 35 && 35 * 35 % 41 === 36 && 5 * 40 % 41 === 36 && 35 * 9 % 41 === 28 && 28 * 28 % 41 === 5 && 3 ** 5 % 41 === 38 && C.sqrtMod(5n, 41n).map(String).sort().join() === '13,28', 'the repair');
    }
};
