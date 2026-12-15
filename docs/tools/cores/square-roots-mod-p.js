// BEGIN core
// Square roots modulo an odd prime p: the x with x^2 = a (mod p). Euler's criterion says whether
// one exists, a^((p-1)/2) = 1; then x = a^((p+1)/4) when p = 3 (mod 4), and in general
// Tonelli-Shanks, which fixes the power-of-two part of the order step by step, or Cipolla, which
// works with numbers u + v w where w is a root of a non-square. BigInt throughout.
function powMod(a, e, m) {
    let r = 1n % m, b = ((a % m) + m) % m;
    for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % m; b = b * b % m; }
    return r;
}

// Euler's criterion: 1 for a nonzero square, -1 for a non-square, 0 for a multiple of p
function legendre(a, p) {
    const t = powMod(a, (p - 1n) / 2n, p);
    return t === p - 1n ? -1 : Number(t);
}

// the Jacobi symbol (a | n) for odd n > 0, by quadratic reciprocity and no factoring;
// it equals the Legendre symbol when n is prime, at the cost of a gcd
function jacobi(a, n) {
    a = ((a % n) + n) % n;
    let s = 1;
    while (a !== 0n) {
        while ((a & 1n) === 0n) {                 // (2 | n) = -1 exactly when n = 3 or 5 (mod 8)
            a >>= 1n;
            const r = n & 7n;
            if (r === 3n || r === 5n) s = -s;
        }
        [a, n] = [n, a];                          // reciprocity: flip the sign when both are 3 (mod 4)
        if ((a & 3n) === 3n && (n & 3n) === 3n) s = -s;
        a %= n;
    }
    return n === 1n ? s : 0;
}

// Tonelli-Shanks. Write p - 1 = q * 2^s with q odd and pick a non-square z. Start with
// x = a^((q+1)/2), so x^2 = a * t with t = a^q, whose order is a power of two. While t != 1,
// find the least i with t^(2^i) = 1 and multiply x by a power of c = z^q that lowers that order.
function sqrtTonelli(a, p, steps = null) {
    a = ((a % p) + p) % p;
    if (a === 0n) return 0n;
    if (legendre(a, p) !== 1) return null;
    let q = p - 1n, s = 0;
    while ((q & 1n) === 0n) { q >>= 1n; s++; }
    let z = 2n;
    while (legendre(z, p) !== -1) z++;
    let m = s, c = powMod(z, q, p), t = powMod(a, q, p), x = powMod(a, (q + 1n) / 2n, p);
    if (steps) steps.push({ m, t, x, z, q, s });
    while (t !== 1n) {
        let i = 0, u = t;
        while (u !== 1n) { u = u * u % p; i++; }      // the order of t is 2^i, with i < m
        let b = c;
        for (let k = 0; k < m - i - 1; k++) b = b * b % p;
        x = x * b % p; c = b * b % p; t = t * c % p; m = i;
        if (steps) steps.push({ m, t, x, i, b });
    }
    return x;
}

// Cipolla. Find r with r^2 - a a non-square, call w a root of it, and compute (r + w)^((p+1)/2) in
// the numbers u + v w: since (r + w)^p = r - w, the power p + 1 is r^2 - w^2 = a.
function sqrtCipolla(a, p, info = null) {
    a = ((a % p) + p) % p;
    if (a === 0n) return 0n;
    if (legendre(a, p) !== 1) return null;
    let r = 0n;
    while (legendre(r * r - a, p) !== -1) r++;
    const w2 = ((r * r - a) % p + p) % p;
    const mul = ([u1, v1], [u2, v2]) => [(u1 * u2 + v1 * v2 % p * w2) % p, (u1 * v2 + v1 * u2) % p];
    let res = [1n, 0n], base = [r, 1n];
    for (let e = (p + 1n) / 2n; e > 0n; e >>= 1n) { if (e & 1n) res = mul(res, base); base = mul(base, base); }
    if (info) { info.r = r; info.w2 = w2; info.v = res[1]; }
    return res[0];                                // the w part is always 0
}

// the usual entry point: both roots, smallest first, or null when there are none
function sqrtMod(a, p) {
    a = ((a % p) + p) % p;
    if (p === 2n || a === 0n) return [a];
    if (legendre(a, p) !== 1) return null;
    const x = (p & 3n) === 3n ? powMod(a, (p + 1n) / 4n, p) : sqrtTonelli(a, p);   // p = 3 (mod 4) is easy
    const y = p - x;
    return x < y ? [x, y] : [y, x];
}
// END core
