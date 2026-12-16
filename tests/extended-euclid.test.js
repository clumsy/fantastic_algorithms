'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const g = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
    for (let t = 0; t < 2000; t++) {
        const a = BigInt(R(2000) - 1000), b = BigInt(R(2000) - 1000), [d, x, y] = C.extendedGcd(a, b);
        ok(d === g(a, b) && a * x + b * y === d, 'Bezout ' + a + ' ' + b);
        const m = BigInt(2 + R(200)), v = BigInt(R(1000)), inv = C.modInverse(v, m);
        ok((inv === null) === (g(v, m) !== 1n) && (inv === null || (v * inv) % m === 1n), 'inverse');
    }
    // big numbers: consecutive Fibonacci numbers make the most steps
    let f0 = 0n, f1 = 1n; for (let i = 0; i < 300; i++) [f0, f1] = [f1, f0 + f1];
    const steps = []; const [d] = C.extendedGcd(f1, f0, steps);
    ok(d === 1n, 'Fibonacci gcd');
    return 'F(301) and F(300), ' + f1.toString().length + ' digits: ' + (steps.length - 2) + ' division steps, the worst case (Lamé)';
};
