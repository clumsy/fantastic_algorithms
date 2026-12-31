'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const N = 200000, sieve = new Uint8Array(N + 1).fill(1); sieve[0] = sieve[1] = 0;
    for (let i = 2; i * i <= N; i++) if (sieve[i]) for (let j = i * i; j <= N; j += i) sieve[j] = 0;
    for (let n = 0; n <= N; n++) if (C.isProbablePrime(BigInt(n)) !== (sieve[n] === 1)) throw new Error('wrong for ' + n);
    // Carmichael numbers fool Fermat's test but not Miller-Rabin
    for (const c of [561n, 1105n, 1729n, 2465n, 2821n, 6601n, 8911n, 41041n, 825265n, 321197185n]) ok(!C.isProbablePrime(c), 'Carmichael ' + c);
    // the liars of a composite are at most a quarter of the bases
    let worst = 0, worstN = 0;
    for (let n = 9; n < 3000; n += 2) if (!sieve[n]) { const f = C.liarFraction(BigInt(n)); if (f > worst) { worst = f; worstN = n; } }
    ok(worst <= 0.25 + 1e-12, 'liars ' + worst);
    // big primes and composites
    const p1 = 2n ** 127n - 1n, p2 = 2n ** 89n - 1n;
    ok(C.isProbablePrime(p1) && C.isProbablePrime(p2) && !C.isProbablePrime(p1 * p2) && !C.isProbablePrime(2n ** 128n + 1n), 'big numbers');
    // the smallest composite that all 13 fixed bases miss: where the deterministic range ends
    const psp = 3317044064679887385961981n;
    ok(C.isProbablePrime(psp) === true && !C.isProbablePrime(psp, 20), 'the 13 bases miss it, random extra bases catch it');
    {
    // the post's first question for small numbers, and the way of 561
    ok([5, 7, 9, 11, 13, 15].map(n => Number(C.powMod(2n, BigInt(n - 1), BigInt(n)))).join() === '1,1,4,1,1,4', 'the first question');
    const way = []; ok(C.isWitness(2n, 561n, way) && way.slice(0, 4).join() === '263,166,67,1', '561 ' + way);
    }
    return 'all n < 200,000 agree with a sieve; the largest share of liars below 3,000 is ' + worst.toFixed(3) + ' (n = ' + worstN + ')';
};
