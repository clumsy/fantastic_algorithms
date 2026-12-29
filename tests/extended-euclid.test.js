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
    // a x + b y = c: a solution exactly when brute force finds one, and the family covers every small solution
    let solvable = 0;
    for (let t = 0; t < 3000; t++) {
        const a = BigInt(R(41) - 20), b = BigInt(R(41) - 20), c = BigInt(R(81) - 40), D = C.diophantine(a, b, c);
        const brute = [];
        for (let x = -60n; x <= 60n; x++) for (let y = -60n; y <= 60n; y++) if (a * x + b * y === c) brute.push([x, y]);
        if (a === 0n && b === 0n) { ok((D !== null) === (c === 0n), 'zero equation'); continue; }
        ok((D !== null) === (brute.length > 0), 'solvable ' + [a, b, c]);
        if (!D) continue;
        solvable++;
        ok(a * D.x + b * D.y === c && a * D.dx + b * D.dy === 0n, 'solution and step');
        for (const [x, y] of brute) {
            const k = D.dx !== 0n ? (x - D.x) / D.dx : (y - D.y) / D.dy;
            ok(D.x + k * D.dx === x && D.y + k * D.dy === y, 'every solution in the family ' + [a, b, c, x, y]);
        }
    }
    const E = C.diophantine(6n, 10n, 14n);
    ok(E.x === 14n && E.y === -7n && E.dx === 5n && E.dy === -3n, '6x + 10y = 14: ' + JSON.stringify(E, (k, v) => typeof v === 'bigint' ? String(v) : v));
    // the post's tables: coins of 8 and 5, then of 240 and 46; the clocks with 8 and 10 hours
    const table = (a, b) => { const t = []; C.extendedGcd(a, b, t); return t.map(s => [s.r, s.q, s.x, s.y].join(' ')).join(', '); };
    ok(table(8n, 5n) === '8  1 0, 5 1 0 1, 3 1 1 -1, 2 1 -1 2, 1 2 2 -3, 0  -5 8', table(8n, 5n));
    ok(table(240n, 46n) === '240  1 0, 46 5 0 1, 10 4 1 -5, 6 1 -4 21, 4 1 5 -26, 2 2 -9 47, 0  23 -120', table(240n, 46n));
    ok(C.modInverse(5n, 8n) === 5n && C.modInverse(6n, 10n) === null, 'inverses on a clock');
    // big numbers: consecutive Fibonacci numbers make the most steps
    let f0 = 0n, f1 = 1n; for (let i = 0; i < 300; i++) [f0, f1] = [f1, f0 + f1];
    const steps = []; const [d] = C.extendedGcd(f1, f0, steps);
    ok(d === 1n && steps.length - 2 === 299 && f1.toString().length === 63, 'Fibonacci gcd');
    return solvable + ' solvable equations a x + b y = c match brute force, every small solution in the family; F(301) and F(300), ' + f1.toString().length + ' digits: ' + (steps.length - 2) + ' division steps, the worst case (Lamé)';
};
