// BEGIN core
// Sums over subsets of an n-element set, for functions f on its 2^n subsets (bitmasks), modulo the prime P.
// The zeta transform F(S) = sum of f(T) over T inside S, done one element at a time in O(n 2^n) instead of
// O(3^n); the Moebius transform undoes it (inclusion-exclusion). Fast subset convolution (Bjorklund, Husfeldt,
// Kaski and Koivisto, 2007): h(S) = sum over T inside S of f(T) g(S \ T), in O(n^2 2^n), by splitting f and g
// by set size so that sizes add up only for disjoint pieces.
const P = 998244353;
const mulMod = (a, b) => ((a * (b >>> 16)) % P * 65536 + a * (b & 65535)) % P;   // exact: no product passes 2^53

function zeta(f, n) {                         // in place: f(S) <- sum over T inside S of f(T)
    for (let i = 0; i < n; i++) for (let S = 0; S < 1 << n; S++) if (S >> i & 1) f[S] = (f[S] + f[S ^ (1 << i)]) % P;
    return f;
}
function mobius(f, n) {                       // in place: the inverse of zeta
    for (let i = 0; i < n; i++) for (let S = 0; S < 1 << n; S++) if (S >> i & 1) f[S] = (f[S] - f[S ^ (1 << i)] + P) % P;
    return f;
}
function orConvolution(f, g, n) {             // h(S) = sum over A, B with A | B = S of f(A) g(B)
    const F = zeta(f.slice(), n), G = zeta(g.slice(), n);
    return mobius(F.map((x, S) => mulMod(x, G[S])), n);
}
const popcount = S => { let c = 0; for (; S; S &= S - 1) c++; return c; };
function subsetConvolution(f, g, n) {         // h(S) = sum over T inside S of f(T) g(S \ T)
    const N = 1 << n, pc = Array.from({ length: N }, (_, S) => popcount(S));
    const rank = h => Array.from({ length: n + 1 }, (_, k) => zeta(h.map((x, S) => pc[S] === k ? x : 0), n));
    const F = rank(f), G = rank(g), h = new Array(N).fill(0);
    for (let k = 0; k <= n; k++) {
        const H = new Array(N).fill(0);
        for (let i = 0; i <= k; i++) for (let S = 0; S < N; S++) H[S] = (H[S] + mulMod(F[i][S], G[k - i][S])) % P;
        mobius(H, n);                         // sizes i + (k - i) = k = |S| only for disjoint pairs
        for (let S = 0; S < N; S++) if (pc[S] === k) h[S] = H[S];
    }
    return h;
}

// an application: the number of ways to split a graph's vertices into j independent sets, for every j,
// as the j-fold subset convolution power of the indicator of nonempty independent sets, divided by j!
function independentPartitions(n, edges) {
    const N = 1 << n, adj = new Array(n).fill(0);
    edges.forEach(([u, v]) => { adj[u] |= 1 << v; adj[v] |= 1 << u; });
    const ind = new Array(N).fill(0);
    for (let S = 1; S < N; S++) { const v = 31 - Math.clz32(S & -S), R = S ^ (1 << v); ind[S] = ind[R] !== 0 || R === 0 ? ((adj[v] & R) === 0 ? 1 : 0) : 0; }
    // ind[S] = 1 when S is a nonempty independent set: its lowest vertex has no neighbour in the rest, and the rest is independent
    const counts = [n === 0 ? 1 : 0];
    let pow = ind.slice(), fact = 1;
    for (let j = 1; j <= n; j++) {
        fact = mulMod(fact, j);
        let inv = 1; for (let e = P - 2, b = fact; e > 0; e = Math.floor(e / 2), b = mulMod(b, b)) if (e % 2) inv = mulMod(inv, b);
        counts.push(mulMod(pow[N - 1], inv));
        if (j < n) pow = subsetConvolution(pow, ind, n);
    }
    return counts;                            // counts[j]: partitions of all n vertices into j independent sets (mod P)
}
// END core
