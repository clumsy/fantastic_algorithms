// BEGIN core
// The extended Euclidean algorithm: gcd(a, b) together with x, y such that
// a x + b y = gcd(a, b), and from it modular inverses. BigInt throughout, so the
// numbers can be as large as you like.
const babs = x => (x < 0n ? -x : x);
const bmod = (a, m) => ((a % m) + m) % m;

function extendedGcd(a, b, steps = null) {       // returns [g, x, y] with a x + b y = g >= 0
    let [r0, r1, x0, x1, y0, y1] = [a, b, 1n, 0n, 0n, 1n];
    if (steps) steps.push({ r: r0, q: null, x: x0, y: y0 }, { r: r1, q: null, x: x1, y: y1 });
    while (r1 !== 0n) {
        const q = r0 / r1;                       // BigInt division truncates
        [r0, r1] = [r1, r0 - q * r1];
        [x0, x1] = [x1, x0 - q * x1];
        [y0, y1] = [y1, y0 - q * y1];
        if (steps) { steps[steps.length - 1].q = q; steps.push({ r: r1, q: null, x: x1, y: y1 }); }
    }
    return r0 < 0n ? [-r0, -x0, -y0] : [r0, x0, y0];
}

function modInverse(a, m) {                      // a^-1 mod m, or null when gcd(a, m) > 1
    const [g, x] = extendedGcd(bmod(a, m), m);
    return g === 1n ? bmod(x, m) : null;
}

// a x + b y = c in integers: solvable exactly when g = gcd(a, b) divides c. Scaling the Bezout coefficients by
// c / g gives one solution; every solution is (x + k * dx, y + k * dy) with dx = b / g, dy = -a / g.
function diophantine(a, b, c) {                  // null, or { x, y, dx, dy }
    if (a === 0n && b === 0n) return c === 0n ? { x: 0n, y: 0n, dx: 1n, dy: 0n } : null;   // 0 = c: any x, y
    const [g, x0, y0] = extendedGcd(a, b);
    if (c % g !== 0n) return null;
    return { x: x0 * (c / g), y: y0 * (c / g), dx: b / g, dy: -a / g };
}
// END core
