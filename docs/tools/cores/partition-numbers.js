// BEGIN core
// Partition numbers p(0..N): the number of ways to write n as a sum of positive integers, order ignored.
// Euler's pentagonal number theorem says the product (1 - x)(1 - x^2)(1 - x^3)... has coefficients 0 except
// (-1)^k at the generalised pentagonal numbers k(3k - 1)/2, k = 0, +-1, +-2, ... Since that product times the
// partition generating function is 1, p(n) = p(n-1) + p(n-2) - p(n-5) - p(n-7) + p(n-12) + p(n-15) - ...,
// a sum of about 2 sqrt(2n/3) terms: O(N sqrt N) for the whole table instead of O(N^2) for the coin-change DP.
function partitions(N) {                      // exact, BigInt
    const p = [1n];
    for (let n = 1; n <= N; n++) {
        let s = 0n;
        for (let k = 1; ; k++) {
            const g1 = k * (3 * k - 1) / 2, g2 = k * (3 * k + 1) / 2;
            if (g1 > n) break;
            const sign = k % 2 ? 1n : -1n;
            s += sign * p[n - g1];
            if (g2 <= n) s += sign * p[n - g2];
        }
        p.push(s);
    }
    return p;
}
const P = 998244353;
function partitionsMod(N, m = P) {            // the same table modulo m < 2^30: only sums, so no products to overflow
    const p = new Int32Array(N + 1);
    p[0] = 1 % m;
    for (let n = 1; n <= N; n++) {
        let s = 0;
        for (let k = 1; ; k++) {
            const g1 = k * (3 * k - 1) / 2, g2 = k * (3 * k + 1) / 2;
            if (g1 > n) break;
            const t = p[n - g1] + (g2 <= n ? p[n - g2] : 0);
            s = k % 2 ? (s + t) % m : (s - t % m + m) % m;
        }
        p[n] = s;
    }
    return p;
}
function partitionsDP(N) {                    // the O(N^2) coin-change count, for checking: parts 1, 2, ..., N
    const p = [1n, ...new Array(N).fill(0n)];
    for (let part = 1; part <= N; part++) for (let n = part; n <= N; n++) p[n] += p[n - part];
    return p;
}
function hardyRamanujan(n) {                  // the leading asymptotic: exp(pi sqrt(2n/3)) / (4 n sqrt 3)
    return Math.exp(Math.PI * Math.sqrt(2 * n / 3)) / (4 * n * Math.sqrt(3));
}
// END core
