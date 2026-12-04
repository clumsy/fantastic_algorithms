// BEGIN core
// Modular inverses: a^-1 mod m, the b with a b = 1 (mod m), which exists exactly when
// gcd(a, m) = 1. One at a time by extended Euclid (any m) or Fermat (m prime, a^(m-2));
// many at once by Montgomery's trick (one inversion and 3(n - 1) multiplications for n
// numbers), or all of 1..n modulo a prime by a linear recurrence. BigInt throughout, so
// counting multiplications and inversions is honest for any size of modulus.
function inverseEuclid(a, m) {                    // null when gcd(a, m) > 1
    let [r0, r1, s0, s1] = [((a % m) + m) % m, m, 1n, 0n];
    while (r1) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; }
    return r0 === 1n ? ((s0 % m) + m) % m : null;
}

function powMod(a, e, m) {
    let r = 1n % m, b = ((a % m) + m) % m;
    for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % m; b = b * b % m; }
    return r;
}
function inverseFermat(a, p) { return powMod(a, p - 2n, p); }   // p prime, a not divisible by p

// Montgomery's trick: prefix products c_i = a_1 ... a_i, invert c_n once, then walk back:
// a_i^-1 = c_(i-1) * c_i^-1 and c_(i-1)^-1 = c_i^-1 * a_i
function batchInverse(a, m, count = null) {
    const n = a.length, c = new Array(n), out = new Array(n);
    let muls = 0;
    for (let i = 0; i < n; i++) { c[i] = i ? c[i - 1] * a[i] % m : a[i] % m; if (i) muls++; }
    let inv = inverseEuclid(c[n - 1], m);
    if (inv === null) return null;                // some a_i shares a factor with m
    for (let i = n - 1; i > 0; i--) { out[i] = inv * c[i - 1] % m; inv = inv * a[i] % m; muls += 2; }
    out[0] = inv;
    if (count) { count.muls = muls; count.inversions = 1; }
    return out;
}

// every inverse 1..n modulo a prime p > n: p = q i + r with q = floor(p / i), r = p mod i,
// so 0 = q i + r (mod p) and i^-1 = -q * r^-1, with r < i already done
function inverseTable(n, p) {
    const inv = new Array(n + 1).fill(0n); inv[1] = 1n;
    for (let i = 2n; i <= BigInt(n); i++) inv[i] = (p - (p / i) * inv[p % i] % p) % p;
    return inv;
}

// inverse factorials, for binomial coefficients mod p: one inversion of n!, then back down
function factorialTables(n, p) {
    const f = [1n], fi = new Array(n + 1);
    for (let i = 1; i <= n; i++) f.push(f[i - 1] * BigInt(i) % p);
    fi[n] = inverseFermat(f[n], p);
    for (let i = n; i > 0; i--) fi[i - 1] = fi[i] * BigInt(i) % p;
    return { f, fi, choose: (a, b) => b < 0 || b > a ? 0n : f[a] * fi[b] % p * fi[a - b] % p };
}
// END core
