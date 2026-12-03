// BEGIN core
// The Miller-Rabin primality test. Write n - 1 = 2^s d with d odd. For a base a,
// a prime n must give a^d = 1, or a^(2^r d) = -1 for some r < s (mod n); a base
// for which neither holds is a witness that n is composite. Each random base
// catches a composite with probability at least 3/4. BigInt throughout.
function powMod(b, e, m) {
    let r = 1n; b %= m;
    while (e > 0n) { if (e & 1n) r = r * b % m; b = b * b % m; e >>= 1n; }
    return r;
}

// does base a prove n composite? (n odd, n > 2, 1 < a < n - 1)
function isWitness(a, n, trace = null) {
    let d = n - 1n, s = 0;
    while ((d & 1n) === 0n) { d >>= 1n; s++; }
    let x = powMod(a, d, n);
    if (trace) trace.push(x);
    if (x === 1n || x === n - 1n) return false;
    for (let r = 1; r < s; r++) {
        x = x * x % n;
        if (trace) trace.push(x);
        if (x === n - 1n) return false;
        if (x === 1n) return true;                // a square root of 1 other than ±1
    }
    return true;
}

// deterministic for n < 3.3 * 10^24 with the first 13 primes as bases
// (Sorenson and Webster, 2016); probabilistic with `rounds` extra random bases beyond
const SMALL_PRIMES = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n];
function isProbablePrime(n, rounds = 0, rand = Math.random) {
    if (n < 2n) return false;
    for (const p of SMALL_PRIMES) { if (n === p) return true; if (n % p === 0n) return false; }
    for (const a of SMALL_PRIMES) if (isWitness(a, n)) return false;
    for (let i = 0; i < rounds; i++) {
        const a = 2n + BigInt(Math.floor(rand() * 2 ** 52)) % (n - 3n);
        if (isWitness(a, n)) return false;
    }
    return true;
}

// the fraction of bases in 2..n-2 that are NOT witnesses (the "liars"), for small odd n
function liarFraction(n) {
    let liars = 0, total = 0;
    for (let a = 2n; a < n - 1n; a++) { total++; if (!isWitness(a, n)) liars++; }
    return total ? liars / total : 0;
}
// END core
