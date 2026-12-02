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
    const st = { writes: 0 }; C.eratosthenes(1e6, st);
    return 'up to 1e6: Eratosthenes writes ' + st.writes.toLocaleString() + ' times, the linear sieve once per composite (' + (1e6 - 1 - 78498).toLocaleString() + ')';
};
