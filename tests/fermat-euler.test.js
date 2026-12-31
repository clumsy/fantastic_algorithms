'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const primes = []; for (let n = 2n; n < 3000n; n++) if (C.isPrimeSmall(n)) primes.push(n);
    let checks = 0;
    // Fermat and Euler on random bases
    for (let t = 0; t < 2000; t++) {
        const p = primes[R(primes.length)], a = 1n + BigInt(R(Number(p) - 1));
        ok(C.powMod(a, p - 1n, p) === 1n && C.fermatInverse(a, p) * a % p === 1n, 'Fermat ' + a + ' ' + p);
        const n = 2n + BigInt(R(5000)), b = 1n + BigInt(R(5000));
        if (C.gcd(b, n) === 1n) { ok(C.powMod(b, C.phi(n), n) === 1n, 'Euler ' + b + ' ' + n); const o = C.order(b, n); ok(C.phi(n) % o === 0n && C.powMod(b, o, n) === 1n, 'order divides phi'); checks++; }
        const e = BigInt(R(1e9)) * BigInt(R(1e9));
        ok(C.reducedPow(a, e, p) === C.powMod(a, e, p), 'reduce exponents mod p - 1');
    }
    // phi against counting coprime residues
    for (let n = 1n; n <= 300n; n++) { let c = 0n; for (let k = 1n; k <= n; k++) if (C.gcd(k, n) === 1n) c++; ok(C.phi(n) === c, 'phi ' + n); }
    // primitive roots: p - 1 has phi(p - 1) of them, and the least one has order p - 1
    for (const p of primes.slice(0, 120)) {
        if (p === 2n) continue;
        const g = C.primitiveRoot(p); ok(C.order(g, p) === p - 1n, 'primitive root');
        let cnt = 0n; for (let a = 1n; a < p; a++) if (C.order(a, p) === p - 1n) cnt++;
        ok(cnt === C.phi(p - 1n), 'phi(p - 1) primitive roots of ' + p);
    }
    // Carmichael numbers below 10,000 by Korselt, and they fool Fermat for every coprime base
    const carm = []; for (let n = 3n; n < 10000n; n += 2n) if (C.isCarmichael(n)) carm.push(n);
    ok(carm.join() === '561,1105,1729,2465,2821,6601,8911', 'Carmichael ' + carm);
    for (const n of carm) for (let a = 2n; a < 60n; a++) if (C.gcd(a, n) === 1n) ok(C.fermatTest(n, a), 'fooled');
    // and Fermat catches other composites quickly with base 2: pseudoprimes to base 2 below 10,000
    const psp2 = []; for (let n = 3n; n < 10000n; n += 2n) if (!C.isPrimeSmall(n) && C.fermatTest(n, 2n)) psp2.push(n);
    ok(psp2.slice(0, 4).join() === '341,561,645,1105', 'base-2 pseudoprimes ' + psp2.slice(0, 4));
    // the post's numbers: the weekday, the table for 7, shortened powers, dividing by 3, 91, the last digit and halfway
    const row = a => [1, 2, 3, 4, 5, 6].map(k => C.powMod(BigInt(a), BigInt(k), 7n)).join('');
    ok([1, 2, 3, 4, 5, 6].map(row).join() === '111111,241241,326451,421421,546231,616161', 'the table');
    ok(C.powMod(2n, 100n, 7n) === 2n && String(2n ** 100n).length === 31 && C.reducedPow(5n, 2026n, 7n) === 2n && 2026 === 6 * 337 + 4 && C.fermatInverse(3n, 7n) === 5n, 'weekday, 5^2026 and a third');
    ok(C.powMod(2n, 90n, 91n) === 64n && C.powMod(7n, 222n, 10n) === 9n && C.phi(10n) === 4n && C.order(7n, 10n) === 4n, '91 and the last digit');
    ok([1, 2, 3, 4, 5, 6].every(a => (C.powMod(BigInt(a), 3n, 7n) === 1n) === [1, 2, 4].includes(a)), 'squares');
    // toy RSA round trips
    const k = C.rsaToy(61n, 53n, 17n);
    ok(k.n === 3233n && k.d === 2753n, 'textbook key');
    for (let m = 0n; m < 3233n; m += 37n) ok(C.powMod(C.powMod(m, k.e, k.n), k.d, k.n) === m, 'RSA round trip ' + m);
    return "a^(p-1) = 1 and a^(p-2) = 1/a for 2,000 random primes and bases; a^phi(n) = 1 with the order dividing phi(n) for " + checks + ' coprime pairs; phi matched counting for n up to 300; every prime up to 659 had phi(p - 1) primitive roots; the Carmichael numbers below 10,000 are ' + carm.join(', ') + ', and they pass the Fermat test for every coprime base; ' + psp2.length + ' composites below 10,000 fool base 2; RSA with p = 61, q = 53, e = 17 gives d = 2,753 and round-trips every message tried';
};
