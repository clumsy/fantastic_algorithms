// BEGIN core
// Inclusion-exclusion: the size of a union is the sum of the sizes, minus the pairwise intersections, plus the
// triple ones, and so on with alternating signs. More useful in reverse: to count things with none of k bad
// properties, add and subtract, over every set S of properties, the number of things that have at least those in S.
// Each thing with exactly j bad properties is counted sum_i (-1)^i C(j, i) = (1 - 1)^j times, which is 1 for j = 0
// and 0 otherwise.
function unionSize(sets) {                       // sets: arrays of distinct values; O(2^k) intersections
    const k = sets.length, S = sets.map(a => new Set(a)); let total = 0;
    const inter = [null];                        // inter[mask] built from the mask without its lowest bit
    for (let mask = 1; mask < 1 << k; mask++) {
        const low = 31 - Math.clz32(mask & -mask), rest = mask & (mask - 1);
        inter[mask] = rest ? [...inter[rest]].filter(x => S[low].has(x)) : [...S[low]];
        total += (popcount(mask) & 1 ? 1 : -1) * inter[mask].length;
    }
    return total;
}
function popcount(x) { let c = 0; while (x) { x &= x - 1; c++; } return c; }
function binomTable(n) {                         // C[i][j] as BigInt for i <= n
    const C = [[1n]];
    for (let i = 1; i <= n; i++) { C.push([1n]); for (let j = 1; j < i; j++) C[i].push(C[i - 1][j - 1] + C[i - 1][j]); C[i].push(1n); }
    return C;
}
// derangements: permutations of n with no fixed point. Properties "i stays put": at least the j chosen ones
// stay put in (n - j)! ways, so D(n) = sum_j (-1)^j C(n, j) (n - j)! = n! sum_j (-1)^j / j!, the nearest integer to n!/e.
function derangements(n) {
    let fact = 1n, D = 0n, term = 1n;            // term = n! / j!, from j = n down to 0
    for (let i = 1n; i <= BigInt(n); i++) fact *= i;
    for (let j = n; j >= 0; j--) { D += (j % 2 ? -1n : 1n) * term; term *= BigInt(j || 1); }
    return D;
}
// surjections: functions from n items onto k boxes with no box empty. Bad property "box i is empty":
// sum_j (-1)^j C(k, j) (k - j)^n. Divided by k! it is the Stirling number of the second kind.
function surjections(n, k) {
    const C = binomTable(k); let s = 0n;
    for (let j = 0; j <= k; j++) s += (j % 2 ? -1n : 1n) * C[k][j] * BigInt(k - j) ** BigInt(n);
    return s;
}
// stars and bars: x_1 + ... + x_k = n in integers 0 <= x_i <= u. Without the upper bound, C(n + k - 1, k - 1):
// n stars and k - 1 bars in a row. Bad property "x_i >= u + 1": take u + 1 from each of j chosen x_i first.
function boundedCompositions(n, k, u = Infinity) {
    const choose = (a, b) => { if (b < 0 || a < b) return 0n; let r = 1n; for (let i = 0; i < b; i++) r = r * BigInt(a - i) / BigInt(i + 1); return r; };
    if (k === 0) return n === 0 ? 1n : 0n;
    let s = 0n;
    for (let j = 0; j <= k; j++) {
        const left = j === 0 ? n : n - j * (u + 1);   // with no upper bound, 0 * (u + 1) would be NaN
        if (left < 0) break;
        s += (j % 2 ? -1n : 1n) * choose(k, j) * choose(left + k - 1, k - 1);
    }
    return s;
}
function distinctPrimes(n) { const p = []; for (let d = 2; d * d <= n; d++) if (n % d === 0) { p.push(d); while (n % d === 0) n /= d; } if (n > 1) p.push(n); return p; }
// how many of 1..N are coprime to m: properties "divisible by p" for each prime p of m; a set of primes is
// all present in floor(N / product) numbers. At most 2^9 terms for any m below 2^32.
function coprimeUpTo(N, m) {
    const ps = distinctPrimes(m); let total = 0;
    const go = (i, prod, sign) => { if (i === ps.length) { total += sign * Math.floor(N / prod); return; } go(i + 1, prod, sign); if (prod * ps[i] <= N) go(i + 1, prod * ps[i], -sign); };
    go(0, 1, 1);
    return total;
}
// the Mobius function from the linear sieve: mu(1) = 1, mu(n) = (-1)^k for a product of k distinct primes, 0 if a
// square divides n. It is exactly the inclusion-exclusion sign, so sums over divisors d weighted by mu(d) pick out
// the numbers with no common factor: pairs (a, b) <= N with gcd 1 number sum_d mu(d) floor(N / d)^2.
function mobiusSieve(n) {
    const mu = new Int8Array(n + 1), primes = [], comp = new Uint8Array(n + 1); mu[1] = 1;
    for (let i = 2; i <= n; i++) {
        if (!comp[i]) { primes.push(i); mu[i] = -1; }
        for (const p of primes) { if (p * i > n) break; comp[p * i] = 1; if (i % p === 0) { mu[p * i] = 0; break; } mu[p * i] = -mu[i]; }
    }
    return mu;
}
function coprimePairs(N) { const mu = mobiusSieve(N); let s = 0; for (let d = 1; d <= N; d++) if (mu[d]) s += mu[d] * Math.floor(N / d) ** 2; return s; }
// Bonferroni: stopping the alternating sum after an odd number of levels overestimates the union, after an even
// number underestimates it. Returns the partial sums after levels 1, 2, ..., k.
function bonferroni(sets) {
    const k = sets.length, S = sets.map(a => new Set(a)), level = new Array(k + 1).fill(0);
    for (let mask = 1; mask < 1 << k; mask++) {
        const idx = []; for (let i = 0; i < k; i++) if (mask >> i & 1) idx.push(i);
        const size = [...S[idx[0]]].filter(x => idx.every(i => S[i].has(x))).length;
        level[idx.length] += size;
    }
    const out = []; let s = 0; for (let j = 1; j <= k; j++) { s += (j % 2 ? 1 : -1) * level[j]; out.push(s); }
    return out;
}
// can a graph on n <= 20 vertices be coloured with k colours? (Bjorklund, Husfeldt, Koivisto) Count k-tuples of
// independent sets whose union is all of V by inclusion-exclusion over the vertices left out:
// sum over S of (-1)^(n - |S|) i(S)^k, where i(S) counts the independent subsets of S. i is the zeta transform
// (sum over subsets) of the indicator of independence. O(2^n n) instead of trying k^n colourings.
function colourable(n, edges, k) {
    const adj = new Int32Array(n); for (const [u, v] of edges) { adj[u] |= 1 << v; adj[v] |= 1 << u; }
    const N = 1 << n, ind = new Float64Array(N); ind[0] = 1;
    for (let m = 1; m < N; m++) { const v = 31 - Math.clz32(m), rest = m ^ (1 << v); ind[m] = ind[rest] && !(adj[v] & rest) ? 1 : 0; }
    for (let i = 0; i < n; i++) for (let m = 0; m < N; m++) if (m >> i & 1) ind[m] += ind[m ^ (1 << i)];
    // the counts are huge, so work modulo a large prime (a nonzero count could vanish mod p only by bad luck)
    const P = 1000000007n; let total = 0n;
    for (let m = 0; m < N; m++) { let t = 1n, b = BigInt(ind[m]) % P; for (let e = k; e > 0; e >>= 1) { if (e & 1) t = t * b % P; b = b * b % P; } total += ((n - popcount(m)) % 2 ? -t : t); }
    return ((total % P) + P) % P !== 0n;
}
function chromaticNumber(n, edges) { if (n === 0) return 0; for (let k = 1; k <= n; k++) if (colourable(n, edges, k)) return k; return n; }
// END core
