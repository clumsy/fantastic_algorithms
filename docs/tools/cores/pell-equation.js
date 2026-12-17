// BEGIN core
// Pell's equation x^2 - n y^2 = 1 for a non-square n. The continued fraction of sqrt(n) is periodic: a0, then a
// period that ends with 2 a0. Its convergents p/q have p^2 - n q^2 small, and the one just before the end of the
// period, or of the second period when the period is odd, gives exactly 1: the smallest solution. All others are
// its powers, x + y sqrt(n) = (x1 + y1 sqrt(n))^k.
function convergents(a) {                         // [[p0, q0], [p1, q1], ...] as BigInt
    let [p2, p1, q2, q1] = [0n, 1n, 1n, 0n];
    return a.map(t => { t = BigInt(t); const p = t * p1 + p2, q = t * q1 + q2; [p2, p1, q2, q1] = [p1, p, q1, q]; return [p, q]; });
}
function sqrtCF(n) {                              // sqrt(n) = [a0; period...], exactly, with integers m, d, a
    const a0 = Math.floor(Math.sqrt(n)); if (a0 * a0 === n) return { a0, period: [] };
    const period = []; let m = 0, d = 1, a = a0;
    do { m = d * a - m; d = (n - m * m) / d; a = Math.floor((a0 + m) / d); period.push(a); } while (a !== 2 * a0);
    return { a0, period };
}
function pell(n) {                                // the smallest x, y > 0 with x^2 - n y^2 = 1 (n not a square)
    const { a0, period } = sqrtCF(n);
    const len = period.length, terms = [a0];
    for (let i = 0; i < (len % 2 ? 2 * len : len) - 1; i++) terms.push(period[i % len]);   // one period, or two if it is odd
    const [x, y] = convergents(terms)[terms.length - 1];
    return [x, y];
}
function pellPower(n, [x1, y1], k) {             // the k-th solution, from (x1 + y1 sqrt n)^k
    let x = 1n, y = 0n; const N = BigInt(n);
    for (let i = 0; i < k; i++) [x, y] = [x * x1 + N * y * y1, x * y1 + y * x1];
    return [x, y];
}
function negativePell(n) {                        // x^2 - n y^2 = -1, solvable exactly when the period is odd
    const { a0, period } = sqrtCF(n);
    if (!period.length || period.length % 2 === 0) return null;
    const [x, y] = convergents([a0, ...period.slice(0, -1)]).pop();
    return [x, y];
}
// END core
