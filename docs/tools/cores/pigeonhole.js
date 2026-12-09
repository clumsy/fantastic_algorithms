// BEGIN core
// The pigeonhole principle and its probabilistic cousin, the birthday paradox, as algorithms that find the
// repeat they promise. n + 1 items in n boxes force two into one box; k random items in n boxes collide with
// probability about 1 - e^(-k^2 / 2n), so about sqrt(pi n / 2) draws until the first collision.
//
// 1. Among n integers, some non-empty run a[l..r) has a sum divisible by n: the n + 1 prefix sums mod n take at
//    most n values, so two are equal, and the run between them sums to 0 mod n. Found in O(n).
function divisibleRun(a) {
    const n = a.length, first = new Map([[0, 0]]);
    let p = 0;
    for (let i = 0; i < n; i++) {
        p = ((p + a[i]) % n + n) % n;
        if (first.has(p)) return [first.get(p), i + 1];
        first.set(p, i + 1);
    }
    return null;                                   // impossible for n >= 1
}
// 2. Iterating any function on a finite set of n values must repeat within n + 1 steps: the walk x, f(x),
//    f(f(x)), ... is a tail into a cycle, the rho shape. Returns the tail length and the cycle length.
function rhoShape(f, x0, limit = 1e7) {
    const seen = new Map(); let x = x0;
    for (let i = 0; i <= limit; i++) {
        if (seen.has(x)) return { tail: seen.get(x), cycle: i - seen.get(x), steps: i };
        seen.set(x, i); x = f(x);
    }
    return null;
}
// 3. Birthday collisions: draw from a hash with 2^bits outputs until two inputs give the same output.
function mix32(x) {                                // a fast 32-bit integer hash (the murmur3 finaliser) of a counter and a seed
    x = Math.imul(x ^ (x >>> 16), 0x85ebca6b); x = Math.imul(x ^ (x >>> 13), 0xc2b2ae35); return (x ^ (x >>> 16)) >>> 0;
}
// mix32 alone is a bijection on 32-bit values and never collides, so add two mixes with different keys: the sum
// is not one-to-one and behaves like a random function for this purpose
function hash32(i, seed) { return (mix32((i ^ Math.imul(seed, 0x9e3779b9)) >>> 0) + mix32((mix32(i) ^ Math.imul(seed + 1, 0x85ebca6b)) >>> 0)) >>> 0; }
function findCollision(bits, seed = 0) {
    const mask = bits >= 32 ? 0xffffffff : (1 << bits) - 1, seen = new Map();
    for (let i = 0; ; i++) {
        const h = (hash32(i, seed) & mask) >>> 0;
        if (seen.has(h)) return { a: seen.get(h), b: i, hash: h, draws: i + 1 };
        seen.set(h, i);
    }
}
function collisionProbability(k, n) {              // exact: 1 - prod (1 - i/n) for i < k
    let q = 1; for (let i = 1; i < k; i++) q *= 1 - i / n; return 1 - q;
}
function expectedFirstCollision(n) {             // E[draw that first repeats] = sum over k >= 0 of P(the first k are distinct)
    let e = 0, q = 1;
    for (let k = 0; k <= n; k++) { e += q; q *= 1 - k / n; }
    return e;
}
// the smallest group in which a shared birthday is more likely than not, for n days
function birthdayThreshold(n) { let k = 1; while (collisionProbability(k, n) <= 0.5) k++; return k; }
// END core
