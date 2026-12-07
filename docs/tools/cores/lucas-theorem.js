// BEGIN core
// Binomial coefficients C(n, k) modulo m for huge n. Lucas' theorem: for a prime p, C(n, k) mod p is the
// product of C(n_i, k_i) mod p over the base-p digits n_i, k_i of n and k, so a table of factorials below p is
// enough. Kummer: the power of p dividing C(n, k) is the number of carries when adding k and n - k in base p.
// For a prime power p^e, write n! = p^(v) * (the product of the factors not divisible by p, mod p^e), computed
// recursively (Granville); for any m, combine the prime powers by the Chinese remainder theorem.
// n, k are BigInt (or numbers); results are BigInt.
const big = x => BigInt(x);
function powBig(a, e, m) { let r = 1n; a %= m; for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * a % m; a = a * a % m; } return r; }
function invBig(a, m) {                      // inverse of a modulo m (gcd 1), by the extended Euclidean algorithm
    let [r0, r1, s0, s1] = [((a % m) + m) % m, m, 1n, 0n];
    while (r1) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; }
    return ((s0 % m) + m) % m;
}
const factCache = new Map();
function factTable(p) {                       // 0!, 1!, ..., (p-1)! mod p
    if (!factCache.has(p)) { const f = [1n]; for (let i = 1n; i < p; i++) f.push(f[f.length - 1] * i % p); factCache.set(p, f); }
    return factCache.get(p);
}
function binomModPrime(n, k, p) {             // Lucas
    n = big(n); k = big(k); p = big(p);
    if (k < 0n || k > n) return 0n;
    const f = factTable(p);
    let r = 1n;
    for (; n > 0n || k > 0n; n /= p, k /= p) {
        const a = n % p, b = k % p;
        if (b > a) return 0n;                 // a digit of k exceeds n's: C(a, b) = 0
        r = r * f[Number(a)] % p * invBig(f[Number(b)] * f[Number(a - b)] % p, p) % p;
    }
    return r;
}
function carries(n, k, p) {                   // Kummer: carries when adding k and n - k in base p
    n = big(n); k = big(k); p = big(p);
    let a = k, b = n - k, c = 0n, count = 0;
    while (a > 0n || b > 0n || c > 0n) { const s = a % p + b % p + c; c = s >= p ? 1n : 0n; if (c) count++; a /= p; b /= p; }
    return count;
}
const ppCache = new Map();
function binomModPrimePower(n, k, p, e) {     // C(n, k) mod p^e
    n = big(n); k = big(k); p = big(p); e = big(e);
    if (k < 0n || k > n) return 0n;
    const q = p ** e, key = q.toString();
    if (!ppCache.has(key)) {                  // products of 1..i skipping multiples of p, mod q, for i < q
        const t = [1n]; for (let i = 1n; i < q; i++) t.push(i % p ? t[t.length - 1] * i % q : t[t.length - 1]); ppCache.set(key, t);
    }
    const t = ppCache.get(key);
    const unit = x => {                       // x! with all factors of p removed, mod q
        let r = 1n;
        for (; x > 0n; x /= p) r = r * powBig(t[Number(q - 1n)], x / q, q) % q * t[Number(x % q)] % q;
        return r;
    };
    const v = big(carries(n, k, p));          // the power of p in C(n, k)
    if (v >= e) return 0n;
    return unit(n) * invBig(unit(k) * unit(n - k) % q, q) % q * p ** v % q;
}
function factorise(m) { const f = []; for (let p = 2; p * p <= m; p++) if (m % p === 0) { let e = 0; while (m % p === 0) { m /= p; e++; } f.push([p, e]); } if (m > 1) f.push([m, 1]); return f; }
function binomMod(n, k, m) {                  // any modulus m >= 1 (a number), by CRT over its prime powers
    let r = 0n, M = 1n;
    for (const [p, e] of factorise(m)) {
        const q = big(p) ** big(e), x = e === 1 ? binomModPrime(n, k, p) : binomModPrimePower(n, k, p, e);
        // r <- the number mod M q that is r mod M and x mod q
        const t = (((x - r) % q + q) % q) * invBig(M % q, q) % q;
        r = r + M * t;
        M *= q; r %= M;
    }
    return m === 1 ? 0n : r;
}
// END core
