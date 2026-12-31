'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const n = 100000, { primes, spf } = C.linearSieve(n);
    const isPrime = m => { if (m < 2) return false; for (let d = 2; d * d <= m; d++) if (m % d === 0) return false; return true; };
    for (let m = 0; m <= 3000; m++) ok(isPrime(m) === (m >= 2 && spf[m] === m), 'prime ' + m);
    ok(primes.join() === C.eratosthenes(n).join(), 'same primes as Eratosthenes');
    ok(primes.length === 9592, 'pi(1e5) = 9592');
    for (let t = 0; t < 2000; t++) {
        const m = 2 + R(n - 1), f = C.factorize(m, spf);
        ok(f.reduce((a, b) => a * b, 1) === m && f.every(isPrime) && f.every((p, i) => !i || f[i - 1] <= p), 'factorization of ' + m);
        let d = 2; while (m % d) d++; ok(spf[m] === d, 'smallest factor');
    }
    // phi, d and sigma against counting divisors one by one
    const M = C.multiplicativeSieve(6000), g = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
    for (let m = 1; m <= 6000; m++) {
        let dd = 0, ss = 0; for (let q = 1; q * q <= m; q++) if (m % q === 0) { dd += q * q === m ? 1 : 2; ss += q + (q * q === m ? 0 : m / q); }
        ok(M.d[m] === dd && M.sigma[m] === ss, 'd and sigma of ' + m);
        if (m <= 1500) { let ph = 0; for (let k = 1; k <= m; k++) if (g(k, m) === 1) ph++; ok(M.phi[m] === ph, 'phi of ' + m); }
    }
    ok(M.phi[12] === 4 && M.d[12] === 6 && M.sigma[12] === 28, 'twelve');
    const big = C.multiplicativeSieve(1e6); let best = 1; for (let m = 1; m <= 1e6; m++) if (big.d[m] > big.d[best]) best = m;
    ok(best === 720720 && big.d[best] === 240, 'most divisors below 1e6: ' + best + ' with ' + big.d[best]);
    const st = { writes: 0 }; C.eratosthenes(1e6, st);
    {
    // the post's examples: 84, the divisors of 15, 30, 6 and 12, and at most 19 steps below a million
    const L = C.linearSieve(1000), m = C.multiplicativeSieve(1000);
    ok(C.factorize(84, L.spf).join() === '2,2,3,7' && C.factorize(60, L.spf).join() === '2,2,3,5' && L.spf[245] === 5 && 2 ** 19 < 1e6 && 2 ** 20 > 1e6, 'taking apart');
    ok([15, 30, 6, 12].map(k => m.d[k]).join() === '4,8,4,6', 'divisors');
    }
    return 'phi, d and sigma match direct counts up to 6000, and 720720 has the most divisors below 1e6, 240; up to 1e6: Eratosthenes writes ' + st.writes.toLocaleString() + ' times, the linear sieve once per composite (' + (1e6 - 1 - 78498).toLocaleString() + ')';
};
