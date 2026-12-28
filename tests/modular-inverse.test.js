'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const gcd = (a, b) => b ? gcd(b, a % b) : a;
    // single inverses against brute force search
    for (let m = 2; m <= 300; m++) for (let a = 0; a < m; a++) {
        let want = null; for (let b = 1; b < m; b++) if (a * b % m === 1) { want = b; break; }
        if (m === 2 && a === 1) want = 1;
        const got = C.inverseEuclid(BigInt(a), BigInt(m));
        ok((got === null ? null : Number(got)) === want, 'inverse of ' + a + ' mod ' + m);
    }
    const P = (1n << 127n) - 1n;                  // a Mersenne prime
    for (let t = 0; t < 200; t++) {
        const a = BigInt(1 + R(1e9)) * BigInt(1 + R(1e9)) * BigInt(1 + R(1e9));
        ok(C.inverseFermat(a, P) === C.inverseEuclid(a, P) && a * C.inverseEuclid(a, P) % P === 1n, 'Fermat = Euclid mod 2^127 - 1');
    }
    // Montgomery's trick: same answers, one inversion, 3(n - 1) multiplications
    for (let t = 0; t < 300; t++) {
        const m = R(2) ? P : BigInt(2 + R(1000)), n = 1 + R(40);
        const a = Array.from({ length: n }, () => BigInt(1 + R(1e9)) % m || 1n);
        const cnt = {}, b = C.batchInverse(a, m, cnt);
        if (a.some(x => C.inverseEuclid(x, m) === null)) { ok(b === null, 'a non-invertible element is reported'); continue; }
        ok(b.every((x, i) => x === C.inverseEuclid(a[i], m)), 'batch = one by one');
        ok(cnt.inversions === 1 && cnt.muls === 3 * (n - 1), 'cost ' + cnt.muls + ' for n = ' + n);
    }
    // the clock with 11 hours of the text
    const small = C.inverseTable(10, 11n), cost = {};
    ok(small.slice(1).join() === '1,6,4,3,9,2,8,7,5,10' && C.inverseEuclid(3n, 11n) === 4n && C.inverseFermat(3n, 11n) === 4n && C.inverseEuclid(3n, 12n) === null, 'the clock');
    ok(C.batchInverse([3n, 5n], 11n).join() === '4,9' && C.batchInverse([3n, 5n, 7n], 11n, cost).join() === '4,9,8' && cost.muls === 6, 'two numbers and three');
    ok(C.factorialTables(6, 11n).choose(6, 3) === 9n, 'three of six people');
    // the linear table and the factorial tables
    const p = 1000000007n, T = C.inverseTable(100000, p);
    for (let i = 1; i <= 100000; i += 97) ok(BigInt(i) * T[i] % p === 1n, 'table ' + i);
    const F = C.factorialTables(1000, p);
    let row = [1n]; for (let n = 1; n <= 60; n++) { const nx = [1n]; for (let k = 1; k < n; k++) nx.push((row[k - 1] + row[k]) % p); nx.push(1n); row = nx; }
    ok(row.every((v, k) => F.choose(60, k) === v), 'binomials against Pascal');
    ok(F.choose(1000, 500) === 159835829n, 'C(1000, 500) mod 1e9+7');
    return 'inverses match brute force for every a below m <= 300; Montgomery batches use 1 inversion and 3(n - 1) products; the linear table and C(1000, 500) mod 1e9+7 = 159835829 check out';
};
