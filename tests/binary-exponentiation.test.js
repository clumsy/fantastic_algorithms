'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // modular powers against repeated multiplication
    for (let t = 0; t < 2000; t++) {
        const a = R(2000) - 1000, n = R(300), m = 1 + R(1000);
        let want = 1n % BigInt(m); for (let i = 0; i < n; i++) want = want * BigInt(((a % m) + m) % m) % BigInt(m);
        ok(C.powMod(a, n, m) === want, 'powMod ' + [a, n, m]);
    }
    // the multiplication count: floor(log2 n) squarings plus popcount(n) - 1 multiplications
    for (let n = 1; n <= 5000; n++) {
        const r = C.power(1n, n, (x, y) => x * y, 1n), bits = n.toString(2);
        ok(r.muls === bits.length - 2 + [...bits].filter(b => b === '1').length, 'muls for ' + n);
    }
    // Fermat: a^(p-1) = 1 mod p, with a large prime
    const p = (1n << 127n) - 1n;
    ok(C.powMod(3n, p - 1n, p) === 1n && C.powMod(2n, 1n << 200n, 7n) === C.powMod(2n, (1n << 200n) % 6n, 7n), 'large exponents');
    // Fibonacci against the recurrence
    let f = [0n, 1n]; for (let i = 2; i <= 300; i++) f.push(f[i - 1] + f[i - 2]);
    for (let n = 0; n <= 300; n++) ok(C.fibonacci(n) === f[n], 'F(' + n + ')');
    ok(C.fibonacci(10n ** 18n, 1000000007n) === 209783453n, 'F(10^18) mod 1e9+7');
    ok(C.power(2n, 10n ** 18n, (x, y) => x * y % 1000n, 1n).muls === 82 && C.power(5n, 13, (x, y) => x * y, 1n).muls === 5, '82 multiplications for 10^18, 5 for 13');
    ok(C.power(7n, 0, (x, y) => x * y, 1n).value === 1n, 'x^0');
    // walks against the step-by-step DP
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(6), adj = Array.from({ length: n }, () => Array.from({ length: n }, () => +(R(3) === 0)));
        const steps = R(25), u = R(n), v = R(n);
        let cur = new Array(n).fill(0n); cur[u] = 1n;
        for (let s = 0; s < steps; s++) { const nx = new Array(n).fill(0n); for (let w = 0; w < n; w++) if (cur[w]) for (let x = 0; x < n; x++) if (adj[w][x]) nx[x] += cur[w]; cur = nx; }
        ok(C.countWalks(adj, u, v, steps) === cur[v], 'walks');
    }
    // works for any associative operation: composing permutations
    const perm = [1, 2, 0, 4, 3], comp = (a, b) => a.map(i => b[i]), id = [0, 1, 2, 3, 4];
    ok(JSON.stringify(C.power(perm, 6, comp, id).value) === JSON.stringify(id) && JSON.stringify(C.power(perm, 7, comp, id).value) === JSON.stringify(comp(id, perm)), 'permutation powers');
    return 'modular powers, multiplication counts, Fibonacci and walk counts match direct computation; F(10^18) mod 1e9+7 = 209783453';
};
