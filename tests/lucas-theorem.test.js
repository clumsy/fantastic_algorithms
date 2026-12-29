'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const N = 260, B = [[1n]];                // exact binomials by Pascal's rule
    for (let n = 1; n <= N; n++) { const row = [1n]; for (let k = 1; k < n; k++) row.push(B[n - 1][k - 1] + B[n - 1][k]); row.push(1n); B.push(row); }
    const val = (x, p) => { let v = 0; while (x % BigInt(p) === 0n && x > 0n) { x /= BigInt(p); v++; } return v; };
    let count = 0;
    const primes = [2, 3, 5, 7, 11, 13, 97, 101];
    for (let t = 0; t < 3000; t++) {
        const n = R(N + 1), k = R(n + 1), exact = B[n][k];
        const p = primes[R(primes.length)];
        ok(C.binomModPrime(n, k, p) === exact % BigInt(p), 'Lucas ' + n + ' ' + k + ' ' + p);
        ok(C.carries(n, k, p) === val(exact, p), 'Kummer ' + n + ' ' + k + ' ' + p);
        const e = 1 + R(3), pp = [2, 3, 5, 7][R(4)];
        ok(C.binomModPrimePower(n, k, pp, e) === exact % BigInt(pp) ** BigInt(e), 'prime power ' + n + ' ' + k + ' ' + pp + '^' + e);
        const m = 1 + R(5000);
        ok(C.binomMod(n, k, m) === exact % BigInt(m), 'any m ' + n + ' ' + k + ' ' + m);
        count++;
    }
    // the thirteen people of the text: choices that split a table of five come in fives, whole tables are left
    let split = 0, whole = 0;
    for (let s = 0; s < 1 << 13; s++) {
        if ([...s.toString(2)].filter(b => b === '1').length !== 6) continue;
        if ([s & 31, s >> 5 & 31].every(t => t === 0 || t === 31)) whole++; else split++;
    }
    ok(split === 1710 && whole === 6 && C.binomModPrime(13, 6, 5) === 1n, 'tables');
    ok(C.binomModPrime(13, 4, 5) === 0n && C.carries(13, 4, 5) === 1 && C.carries(25, 1, 5) === 2 && C.binomModPrimePower(13, 4, 5, 2) === 15n, 'four people');
    ok(B[63][31] === 916312070471295267n && C.binomModPrime(63, 31, 5) === 2n && C.binomMod(13, 6, 10) === 6n, 'larger tables and the last digit');
    for (let n = 0; n < 16; n++) for (let k = 0; k <= n; k++) ok(B[n][k] % 2n === B[n + 16][k] % 2n && B[n][k] % 2n === B[n + 16][k + 16] % 2n, 'the first rows twice');
    // k out of range; Pascal's triangle mod 2 is Sierpinski's: C(n, k) odd exactly when k's bits are inside n's
    ok(C.binomMod(5, 7, 10) === 0n && C.binomModPrime(5, -1, 3) === 0n, 'out of range');
    for (let n = 0; n < 128; n++) for (let k = 0; k <= n; k++) ok((C.binomModPrime(n, k, 2) === 1n) === ((k & ~n) === 0), 'Sierpinski');
    // huge n: C(10^18, 10^9) mod 1,000,003 by Lucas, against the prime-power route with e = 1
    const n18 = 10n ** 18n, k9 = 10n ** 9n;
    ok(C.binomModPrime(n18, k9, 1000003) === C.binomModPrimePower(n18, k9, 1000003, 1), 'huge n agrees');
    return 'Lucas, Kummer carries, prime powers and any modulus by CRT equal to exact binomials (n up to ' + N + ') on ' + count + ' random cases; the Sierpinski pattern mod 2; C(10^18, 10^9) mod 1,000,003 two ways';
};
