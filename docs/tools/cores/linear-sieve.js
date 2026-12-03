// BEGIN core
// Linear sieve (Gries and Misra): all primes up to n, and the smallest prime
// factor of every number, in O(n). Each composite m is crossed out exactly once,
// as m = p * i with p its smallest prime factor.
function linearSieve(n) {
    const spf = new Int32Array(n + 1), primes = [];
    for (let i = 2; i <= n; i++) {
        if (spf[i] === 0) { spf[i] = i; primes.push(i); }
        for (const p of primes) {
            if (p > spf[i] || p * i > n) break;    // p must not exceed i's smallest prime factor
            spf[p * i] = p;
        }
    }
    return { primes, spf };
}

function factorize(m, spf) {                       // prime factors from the smallest-factor table, O(log m)
    const out = [];
    while (m > 1) { out.push(spf[m]); m /= spf[m]; }
    return out;
}

function eratosthenes(n, stats = null) {           // the classic sieve, for comparison: some numbers crossed out many times
    const comp = new Uint8Array(n + 1), primes = [];
    for (let i = 2; i <= n; i++) {
        if (comp[i]) continue;
        primes.push(i);
        for (let j = i * i; j <= n; j += i) { comp[j] = 1; if (stats) stats.writes++; }
    }
    return primes;
}
// END core
