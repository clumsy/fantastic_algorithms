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

// multiplicative functions in the same loop: Euler's phi, the number of divisors d and their sum sigma. For
// m = p * i with p the smallest prime of m: if p does not divide i, f(m) = f(p) f(i); if it does, only the power
// of p changes, so keep its exponent e and 1 + p + ... + p^e for the smallest prime of every number.
function multiplicativeSieve(n) {
    const phi = new Float64Array(n + 1), d = new Float64Array(n + 1), sigma = new Float64Array(n + 1);
    const e = new Int32Array(n + 1), pp = new Float64Array(n + 1), spf = new Int32Array(n + 1), primes = [];
    if (n >= 1) { phi[1] = 1; d[1] = 1; sigma[1] = 1; }
    for (let i = 2; i <= n; i++) {
        if (spf[i] === 0) { spf[i] = i; primes.push(i); phi[i] = i - 1; d[i] = 2; sigma[i] = i + 1; e[i] = 1; pp[i] = i + 1; }
        for (const p of primes) {
            if (p > spf[i] || p * i > n) break;
            const m = p * i; spf[m] = p;
            if (p < spf[i]) {                          // p does not divide i
                phi[m] = phi[p] * phi[i]; d[m] = 2 * d[i]; sigma[m] = (p + 1) * sigma[i]; e[m] = 1; pp[m] = p + 1;
            } else {                                   // p divides i: the power of p grows by one
                phi[m] = p * phi[i]; e[m] = e[i] + 1; d[m] = d[i] / (e[i] + 1) * (e[i] + 2);
                pp[m] = pp[i] * p + 1; sigma[m] = sigma[i] / pp[i] * pp[m];
            }
        }
    }
    return { phi, d, sigma };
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
