// BEGIN core
// Gauss-Legendre quadrature: n well-chosen points and weights integrate every
// polynomial of degree up to 2n - 1 exactly on [-1, 1]. The points are the roots of
// the Legendre polynomial P_n, found by Newton's method from Chebyshev guesses.
function legendre(n, x) {                         // [P_n(x), P_n'(x)] by the three-term recurrence
    let p0 = 1, p1 = x;
    if (n === 0) return [1, 0];
    for (let k = 2; k <= n; k++) [p0, p1] = [p1, ((2 * k - 1) * x * p1 - (k - 1) * p0) / k];
    return [p1, n * (x * p1 - p0) / (x * x - 1)];
}

const nodeCache = new Map();
function gaussNodes(n) {                          // { x: points, w: weights } on [-1, 1]
    if (nodeCache.has(n)) return nodeCache.get(n);
    const x = new Array(n), w = new Array(n);
    for (let i = 0; i < Math.ceil(n / 2); i++) {
        let z = Math.cos(Math.PI * (i + 0.75) / (n + 0.5)), dp = 0;
        for (let it = 0; it < 100; it++) {
            const [p, d] = legendre(n, z), dz = p / d;
            z -= dz; dp = d;
            if (Math.abs(dz) < 1e-15) { dp = legendre(n, z)[1]; break; }
        }
        x[i] = -z; x[n - 1 - i] = z;
        w[i] = w[n - 1 - i] = 2 / ((1 - z * z) * dp * dp);
    }
    const r = { x, w }; nodeCache.set(n, r); return r;
}

function gaussLegendre(f, a, b, n) {
    const { x, w } = gaussNodes(n), h = (b - a) / 2, m = (a + b) / 2;
    let s = 0;
    for (let i = 0; i < n; i++) s += w[i] * f(m + h * x[i]);
    return h * s;
}

function trapezoid(f, a, b, n) {                  // n + 1 evaluations
    const h = (b - a) / n; let s = (f(a) + f(b)) / 2;
    for (let i = 1; i < n; i++) s += f(a + i * h);
    return s * h;
}

function simpson(f, a, b, n) {                    // n even, n + 1 evaluations
    const h = (b - a) / n; let s = f(a) + f(b);
    for (let i = 1; i < n; i++) s += (i % 2 ? 4 : 2) * f(a + i * h);
    return s * h / 3;
}
// END core
