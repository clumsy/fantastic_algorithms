// BEGIN core
// The number-theoretic transform: the FFT with the complex roots of unity replaced by roots of unity modulo a prime
// p = c 2^k + 1. There is an element of order 2^k modulo such a p, so transforms of every length up to 2^k exist, and
// every value is an exact integer: polynomial products modulo p come out exact, without rounding.
// p = 998244353 = 119 * 2^23 + 1, with primitive root 3. Products modulo p are split so that no product passes 2^53.
const NTT_P = 998244353, NTT_G = 3;
function mulMod(a, b, p = NTT_P) { return ((a * (b >>> 16)) % p * 65536 + a * (b & 65535)) % p; }
function powMod(b, e, p = NTT_P) { let r = 1; b %= p; for (; e > 0; e = Math.floor(e / 2), b = mulMod(b, b, p)) if (e % 2) r = mulMod(r, b, p); return r; }
// in place, length a power of two; invert = true for the inverse transform (which also divides by the length)
function ntt(a, invert = false, p = NTT_P, g = NTT_G) {
    const n = a.length;
    for (let i = 1, j = 0; i < n; i++) {                  // bit-reversal permutation
        let bit = n >> 1; for (; j & bit; bit >>= 1) j ^= bit; j ^= bit;
        if (i < j) [a[i], a[j]] = [a[j], a[i]];
    }
    for (let len = 2; len <= n; len <<= 1) {
        let w = powMod(g, (p - 1) / len, p); if (invert) w = powMod(w, p - 2, p);
        const half = len >> 1, ws = new Array(half); ws[0] = 1; for (let k = 1; k < half; k++) ws[k] = mulMod(ws[k - 1], w, p);
        for (let i = 0; i < n; i += len) for (let k = 0; k < half; k++) {
            const u = a[i + k], v = mulMod(a[i + k + half], ws[k], p);
            a[i + k] = u + v >= p ? u + v - p : u + v; a[i + k + half] = u - v < 0 ? u - v + p : u - v;
        }
    }
    if (invert) { const ni = powMod(n, p - 2, p); for (let i = 0; i < n; i++) a[i] = mulMod(a[i], ni, p); }
    return a;
}
// the product of two polynomials modulo p, as coefficient arrays: transform, multiply pointwise, transform back
function polyMul(f, g, p = NTT_P, root = NTT_G) {
    if (!f.length || !g.length) return [];
    let n = 1; while (n < f.length + g.length - 1) n <<= 1;
    const A = f.map(x => ((x % p) + p) % p).concat(new Array(n - f.length).fill(0)), B = g.map(x => ((x % p) + p) % p).concat(new Array(n - g.length).fill(0));
    ntt(A, false, p, root); ntt(B, false, p, root);
    for (let i = 0; i < n; i++) A[i] = mulMod(A[i], B[i], p);
    return ntt(A, true, p, root).slice(0, f.length + g.length - 1);
}
// the inverse of a power series, 1 / f mod x^n, by Newton's iteration: g <- g (2 - f g), doubling the correct terms
function polyInverse(f, n) {
    let g = [powMod(f[0], NTT_P - 2)];
    for (let m = 1; m < n; m *= 2) {
        const fg = polyMul(f.slice(0, 2 * m), g).slice(0, 2 * m);
        const t = fg.map((x, i) => (i === 0 ? 2 - x + NTT_P : NTT_P - x) % NTT_P);
        g = polyMul(g, t).slice(0, 2 * m);
    }
    return g.slice(0, n);
}
// division with remainder: f = q g + r with deg r < deg g, from reversed polynomials and one inverse series
function polyDivMod(f, g) {
    const n = f.length, m = g.length;
    if (n < m) return { q: [0], r: f.slice() };
    const rev = a => a.slice().reverse(), k = n - m + 1;
    const q = rev(polyMul(rev(f).slice(0, k), polyInverse(rev(g), k)).slice(0, k));
    const qg = polyMul(q, g), r = f.slice(0, m - 1).map((x, i) => ((x - qg[i]) % NTT_P + NTT_P) % NTT_P);
    return { q, r };
}
// exact products of integer polynomials whose coefficients do not fit below one prime: three NTT primes and the
// Chinese remainder theorem (Garner's formula) rebuild coefficients up to about 2^88, here returned as BigInt
const THREE = [[998244353, 3], [167772161, 3], [469762049, 3]];
function polyMulExact(f, g) {
    const r = THREE.map(([p, root]) => polyMul(f, g, p, root)), [p1, p2, p3] = THREE.map(([p]) => p);
    const i12 = powMod(p1 % p2, p2 - 2, p2), i123 = powMod(mulMod(p1 % p3, p2 % p3, p3), p3 - 2, p3);
    return r[0].map((a1, i) => {
        const a2 = r[1][i], a3 = r[2][i];
        const x1 = a1, x2 = mulMod(((a2 - x1) % p2 + p2) % p2, i12, p2);
        const x3 = mulMod(((a3 - x1 - mulMod(x2, p1 % p3, p3)) % p3 + 2 * p3) % p3, i123, p3);
        let v = BigInt(x1) + BigInt(x2) * BigInt(p1) + BigInt(x3) * BigInt(p1) * BigInt(p2);
        const M = BigInt(p1) * BigInt(p2) * BigInt(p3);
        if (v > M / 2n) v -= M;                          // negative coefficients
        return v;
    });
}
// END core
