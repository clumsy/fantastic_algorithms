'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const trial = n => { const out = []; for (let p = 2n; p * p <= n; p++) while (n % p === 0n) { out.push(p); n /= p; } if (n > 1n) out.push(n); return out; };
    for (let t = 0; t < 400; t++) {
        const n = BigInt(2 + R(1e6)) * BigInt(1 + R(1e5));
        ok(C.factor(n).join() === trial(n).join(), 'factors of ' + n);
    }
    for (let n = 1n; n < 3000n; n++) ok(C.isPrime(n) === (n > 1n && trial(n).length === 1), 'isPrime ' + n);
    ok(!C.isPrime(3215031751n) && !C.isPrime(3825123056546413051n), 'strong pseudoprimes to small bases');
    ok(C.isPrime(18446744073709551557n), 'largest 64-bit prime');
    // semiprimes of two ~31-bit primes: about sqrt(p) steps
    const st = { steps: 0 }, p = 2147483647n, q = 2147483629n, f = C.factor(p * q, st);
    ok(f.join() === [q, p].join(), 'semiprime');
    ok(C.factor(1n << 62n).length === 62 && C.factor(1n).length === 0, 'edge cases');
    ok(C.factor(10403n * 10403n).join() === '101,101,103,103', 'square of a semiprime');
    {
    // the post's hops for 437, and the three steps of tortoise and hare
    let x = 2n, y = 2n; const hop = v => (v * v + 1n) % 437n, seen = []; for (let i = 0; i < 3; i++) { x = hop(x); y = hop(hop(y)); const d = x > y ? x - y : y - x; seen.push([x, y, d, C.gcd(d, 437n)].join()); }
    const st = { steps: 0 }; ok(seen.join(' ') === '5,26,21,1 26,354,328,1 240,354,114,19' && 240 % 19 === 12 && 354 % 19 === 12 && C.factor(437n, st).join() === '19,23' && st.steps === 3, 'hops for 437: ' + seen.join(' ') + ' ' + st.steps);
    }
    return (2147483647 * 2147483629).toExponential(2) + ' factored in ' + st.steps + ' steps (sqrt(p) = ' + Math.round(Math.sqrt(2147483629)) + ')';
};
