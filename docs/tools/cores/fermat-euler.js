// BEGIN core
// Fermat's little theorem and Euler's theorem. For a prime p and a not divisible by p, a^(p-1) = 1 (mod p). More
// generally, for gcd(a, n) = 1, a^phi(n) = 1 (mod n), where phi(n) counts the residues coprime to n. Both follow
// from Lagrange's theorem: the powers of a form a subgroup of the phi(n) units, so the order of a divides phi(n).
// BigInt throughout, so the same code handles 64-bit and RSA-sized numbers.
function powMod(a, e, m) {                       // square and multiply
    a = ((a % m) + m) % m; let r = 1n;
    while (e > 0n) { if (e & 1n) r = r * a % m; a = a * a % m; e >>= 1n; }
    return r;
}
function gcd(a, b) { while (b) [a, b] = [b, a % b]; return a < 0n ? -a : a; }
function factor(n) {                             // trial division, for the small numbers of the demo and tests
    const f = new Map(); let d = 2n;
    while (d * d <= n) { while (n % d === 0n) { f.set(d, (f.get(d) || 0) + 1); n /= d; } d += d === 2n ? 1n : 2n; }
    if (n > 1n) f.set(n, (f.get(n) || 0) + 1);
    return f;
}
function phi(n) { let r = n; for (const p of factor(n).keys()) r = r / p * (p - 1n); return r; }
// the multiplicative order of a mod n: the least k with a^k = 1; it divides phi(n), so test only its divisors
function order(a, n) {
    if (gcd(a, n) !== 1n) return 0n;
    let k = phi(n);
    for (const p of factor(k).keys()) while (k % p === 0n && powMod(a, k / p, n) === 1n) k /= p;
    return k;
}
// a primitive root generates all the units: order phi(n). Exists for n = 1, 2, 4, p^k and 2 p^k
function primitiveRoot(p) {
    const f = [...factor(p - 1n).keys()];
    for (let g = 2n; g < p; g++) if (f.every(q => powMod(g, (p - 1n) / q, p) !== 1n)) return g;
    return null;
}
// inverse by Fermat: a^(p-2) for a prime p; by Euler: a^(phi(n)-1) for any n coprime to a
const fermatInverse = (a, p) => powMod(a, p - 2n, p);
// reduce huge exponents: a^e mod p = a^(e mod (p-1)) mod p when p does not divide a
const reducedPow = (a, e, p) => powMod(a, e % (p - 1n), p);
// the Fermat primality test, fooled by Carmichael numbers: composites with a^(n-1) = 1 for every a coprime to n
const fermatTest = (n, a) => powMod(a, n - 1n, n) === 1n;
function isPrimeSmall(n) { if (n < 2n) return false; for (let d = 2n; d * d <= n; d++) if (n % d === 0n) return false; return true; }
function isCarmichael(n) {                       // Korselt: squarefree, composite, and p - 1 | n - 1 for every prime p | n
    if (n < 3n || isPrimeSmall(n)) return false;
    const f = factor(n);
    return [...f.values()].every(e => e === 1) && f.size >= 2 && [...f.keys()].every(p => (n - 1n) % (p - 1n) === 0n);
}
// RSA in miniature: e d = 1 mod phi(n), so (m^e)^d = m^(1 + k phi(n)) = m
function rsaToy(p, q, e) {
    const n = p * q, ph = (p - 1n) * (q - 1n);
    let [r0, r1, s0, s1] = [ph, e, 0n, 1n];
    while (r1) { const t = r0 / r1; [r0, r1] = [r1, r0 - t * r1]; [s0, s1] = [s1, s0 - t * s1]; }
    if (r0 !== 1n) return null;
    return { n, phi: ph, e, d: ((s0 % ph) + ph) % ph };
}
// END core
