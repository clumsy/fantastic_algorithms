// BEGIN core
// The Walsh-Hadamard transform of a vector of length 2^n: entry S of the result is the sum of f(T) times
// (-1)^popcount(S & T). It is the Fourier transform on bit vectors, where adding is XOR, so it turns the XOR
// convolution h(S) = sum over A ^ B = S of f(A) g(B) into a pointwise product. One butterfly per bit:
// (a, b) -> (a + b, a - b), n 2^n additions in all. Applying it twice multiplies by 2^n.
function fwht(f) {                            // in place; exact for integers while the sums stay below 2^53
    const N = f.length;
    for (let len = 1; len < N; len <<= 1)
        for (let i = 0; i < N; i += len << 1)
            for (let j = i; j < i + len; j++) { const a = f[j], b = f[j + len]; f[j] = a + b; f[j + len] = a - b; }
    return f;
}
function ifwht(F) { fwht(F); const N = F.length; for (let i = 0; i < N; i++) F[i] /= N; return F; }
function xorConvolution(f, g) {               // h(S) = sum over A ^ B = S of f(A) g(B)
    const F = fwht(f.slice()), G = fwht(g.slice());
    return ifwht(F.map((x, i) => x * G[i]));
}
// the same butterfly with other 2 x 2 matrices: (a, b) -> (a, a + b) is the zeta transform over subsets, which turns
// the OR convolution into a pointwise product; (a, b) -> (a + b, b) sums over supersets, for the AND convolution
function andConvolution(f, g) {
    const sup = (h, s) => { const N = h.length; for (let len = 1; len < N; len <<= 1) for (let i = 0; i < N; i += len << 1) for (let j = i; j < i + len; j++) h[j] += s * h[j + len]; return h; };
    const F = sup(f.slice(), 1), G = sup(g.slice(), 1);
    return sup(F.map((x, i) => x * G[i]), -1);
}

// modulo the prime 998244353, for counts too large for doubles: the same butterfly, and 1/N at the end
const P = 998244353;
const mulMod = (a, b) => ((a * (b >>> 16)) % P * 65536 + a * (b & 65535)) % P;
function powMod(b, e) { let r = 1; b %= P; for (; e > 0; e = Math.floor(e / 2), b = mulMod(b, b)) if (e % 2) r = mulMod(r, b); return r; }
function fwhtMod(f) {
    const N = f.length;
    for (let len = 1; len < N; len <<= 1)
        for (let i = 0; i < N; i += len << 1)
            for (let j = i; j < i + len; j++) { const a = f[j], b = f[j + len]; f[j] = (a + b) % P; f[j + len] = (a - b + P) % P; }
    return f;
}
// the number of sequences of k values, each chosen from the multiset given by counts c, whose XOR is S, for every S:
// transform once, raise each entry to the k-th power, transform back. O(N log N + N log k) instead of k convolutions
function xorPower(c, k) {
    const N = c.length, F = fwhtMod(c.map(x => ((x % P) + P) % P)).map(x => powMod(x, k)), inv = powMod(N, P - 2);
    return fwhtMod(F).map(x => mulMod(x, inv));
}

// the Walsh spectrum of a Boolean function f on n bits: W(a) = sum over x of (-1)^(f(x) + a.x). W(a) / 2^n is the
// correlation of f with the linear function a.x; linear cryptanalysis looks for S-box outputs with large |W|.
function walshSpectrum(f, n) { return fwht(Array.from({ length: 1 << n }, (_, x) => f(x) ? -1 : 1)); }
// nonlinearity: the distance from f to the nearest affine function, 2^(n-1) - max |W| / 2
function nonlinearity(f, n) { const W = walshSpectrum(f, n); return (1 << (n - 1)) - Math.max(...W.map(Math.abs)) / 2; }
// END core
