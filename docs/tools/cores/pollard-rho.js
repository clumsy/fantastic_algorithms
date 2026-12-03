// BEGIN core
// Pollard's rho: factor n by walking x -> x^2 + c (mod n) and watching, with
// Floyd's tortoise and hare, for two values that agree modulo a hidden factor p.
// BigInt throughout; Miller-Rabin with fixed bases is exact below 3.3e24.
function gcd(a, b) { while (b) [a, b] = [b, a % b]; return a; }

function powMod(b, e, m) {
    let r = 1n; b %= m;
    for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % m; b = b * b % m; }
    return r;
}

function isPrime(n) {
    if (n < 2n) return false;
    const bases = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n, 41n];
    for (const p of bases) { if (n === p) return true; if (n % p === 0n) return false; }
    let d = n - 1n, s = 0;
    while (!(d & 1n)) { d >>= 1n; s++; }
    for (const a of bases) {                     // a must witness that n is composite, or n is prime
        let x = powMod(a, d, n);
        if (x === 1n || x === n - 1n) continue;
        let composite = true;
        for (let i = 1; i < s && composite; i++) { x = x * x % n; if (x === n - 1n) composite = false; }
        if (composite) return false;
    }
    return true;
}

// one non-trivial factor of a composite n
function rho(n, stats = null) {
    if (n % 2n === 0n) return 2n;
    for (let c = 1n; ; c++) {                    // a failed walk (d === n) retries with a new constant
        const f = x => (x * x + c) % n;
        let x = 2n, y = 2n, d = 1n;
        while (d === 1n) {
            x = f(x); y = f(f(y));               // tortoise one step, hare two
            d = gcd(x > y ? x - y : y - x, n);
            if (stats) stats.steps++;
        }
        if (d !== n) return d;
    }
}

function factor(n, stats = null) {               // prime factors, sorted
    n = BigInt(n);
    const out = [];
    const go = m => {
        if (m === 1n) return;
        if (isPrime(m)) { out.push(m); return; }
        for (const p of [2n, 3n, 5n, 7n]) if (m % p === 0n) { out.push(p); go(m / p); return; }
        const d = rho(m, stats);
        go(d); go(m / d);
    };
    go(n);
    return out.sort((a, b) => (a < b ? -1 : a > b ? 1 : 0));
}
// END core
