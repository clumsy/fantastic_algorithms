// BEGIN core
// Pseudorandom number generators: a small state, a step that scrambles it, and an output function. The output
// only has to look random to the statistical tests you care about; everything is determined by the seed.
// All generators here produce unsigned 32-bit integers.
const rotl32 = (x, k) => ((x << k) | (x >>> (32 - k))) >>> 0;
// linear congruential: x <- a x + c mod 2^32 (Numerical Recipes constants). Bit k of the state has period 2^(k+1),
// so the low bits are poor; output the whole state, as many old libraries did, and one output reveals the next.
function lcg32(seed, a = 1664525, c = 1013904223) { let x = seed >>> 0; return () => (x = (Math.imul(a, x) + c) >>> 0); }
// RANDU, IBM's 1960s generator: x <- 65539 x mod 2^31. Since 65539 = 2^16 + 3, x_{k+2} = 6 x_{k+1} - 9 x_k mod 2^31,
// so every triple of outputs lies on one of 15 planes in the unit cube.
function randu(seed) { let x = (seed >>> 0) | 1; return () => { x = (Math.imul(65539, x) & 0x7fffffff) >>> 0; return (x << 1) >>> 0; }; }
// Marsaglia's xorshift32: three shifts and XORs, a linear map over GF(2) with period 2^32 - 1 (zero is a fixed point)
function xorshift32(seed) { let x = (seed >>> 0) || 1; return () => { x ^= x << 13; x >>>= 0; x ^= x >>> 17; x ^= x << 5; return (x >>>= 0); }; }
// splitmix32 (a 32-bit cousin of splitmix64): a counter pushed through a strong mixer, used to fill other
// generators' state from one seed so that nearby seeds give unrelated states
function splitmix32(seed) { let x = seed >>> 0; return () => { x = (x + 0x9e3779b9) >>> 0; let z = x; z = Math.imul(z ^ (z >>> 16), 0x85ebca6b); z = Math.imul(z ^ (z >>> 13), 0xc2b2ae35); return (z ^ (z >>> 16)) >>> 0; }; }
// xoshiro128** (Blackman and Vigna): 128 bits of state updated by a linear map over GF(2), period 2^128 - 1, and a
// nonlinear "scrambler" output rotl(s1 * 5, 7) * 9 that hides the linear structure from statistical tests
function xoshiro128ss(seed) {
    const sm = splitmix32(seed), s = new Uint32Array([sm(), sm(), sm(), sm()]);
    if (!(s[0] | s[1] | s[2] | s[3])) s[0] = 1;
    const next = () => {
        const r = Math.imul(rotl32(Math.imul(s[1], 5) >>> 0, 7), 9) >>> 0, t = (s[1] << 9) >>> 0;
        s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl32(s[3], 11);
        return r;
    };
    next.state = s;
    return next;
}
// PCG32 (O'Neill): a 64-bit LCG whose state never leaves the generator; the output is the high bits, xorshifted
// and rotated by an amount taken from the top 5 bits. BigInt keeps the 64-bit arithmetic exact.
function pcg32(seed, seq = 54n) {
    const M = (1n << 64n) - 1n, A = 6364136223846793005n, inc = ((BigInt(seq) << 1n) | 1n) & M;
    let st = 0n;
    const step = () => { st = (st * A + inc) & M; };
    step(); st = (st + BigInt(seed >>> 0)) & M; step();
    return () => {
        const old = st; step();
        const xs = Number(((old >> 18n) ^ old) >> 27n & 0xffffffffn), rot = Number(old >> 59n);
        return ((xs >>> rot) | (xs << ((32 - rot) & 31))) >>> 0;
    };
}
// jump an LCG ahead n steps in O(log n): composing x -> a x + c with itself is again affine, so square the map
// (a, c) -> (a^2, a c + c) and multiply in the steps for the set bits of n, as in binary exponentiation
function lcgJump(a, c, m, n) {
    a = BigInt(a); c = BigInt(c); m = BigInt(m); n = BigInt(n);
    let A = 1n, C = 0n;                           // the identity map
    while (n > 0n) { if (n & 1n) { A = A * a % m; C = (C * a + c) % m; } c = (a * c + c) % m; a = a * a % m; n >>= 1n; }
    return [A, C];                                 // x_n = A x_0 + C mod m
}
// the Hull-Dobell conditions for full period m = 2^k: c odd and a = 1 mod 4
function lcgFullPeriod(a, c, k) { if (k === 0) return true; if ((c & 1) === 0) return false; return k === 1 ? (a & 1) === 1 : a % 4 === 1; }
// a double in [0, 1) with all 53 bits random, from two 32-bit outputs
function toDouble(next) { return ((next() >>> 5) * 67108864 + (next() >>> 6)) / 9007199254740992; }
// the high 32 bits of the 64-bit product x * n, exactly, with doubles
function mulhi32(x, n) { const xh = x >>> 16, xl = x & 0xffff, mid = xh * n, lo = xl * n; return Math.floor(mid / 65536) + Math.floor(((mid % 65536) * 65536 + lo) / 4294967296); }
// a uniform integer in [0, n) for 1 <= n <= 2^32, without division in the common case (Lemire 2019): take the high
// half of x * n; reject the few x whose low half falls below 2^32 mod n, which would make some outcomes more likely
function boundedInt(next, n) {
    let x = next(), l = Math.imul(x, n) >>> 0;
    if (l < n) { const t = (4294967296 - n) % n; while (l < t) { x = next(); l = Math.imul(x, n) >>> 0; } }
    return mulhi32(x, n);
}
// how unfair x % n is for a uniform 32-bit x: the share of the most likely outcome over the least likely
function moduloBias(n) { const q = Math.floor(4294967296 / n), r = 4294967296 % n; return r === 0 ? 1 : (q + 1) / q; }
// recovering xoshiro128**'s state from four outputs: undo the scrambler (multiply by the inverses of 9 and 5 mod
// 2^32, rotate back) to get s1 at four steps; each bit of those is a fixed XOR of the 128 unknown state bits,
// so Gaussian elimination over GF(2) solves for the state, and every later output is then known
function xoshiroUnscramble(r) { const u = Math.imul(r, 0x38e38e39) >>> 0, v = ((u >>> 7) | (u << 25)) >>> 0; return Math.imul(v, 0xcccccccd) >>> 0; }
function xoshiroLinearStep(s) {                   // the state update alone, on a Uint32Array(4)
    const t = (s[1] << 9) >>> 0; s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]; s[2] ^= t; s[3] = rotl32(s[3], 11);
}
function xoshiroRecover(outputs) {               // outputs: the first 4 (or more) outputs; returns the initial state
    const k = outputs.length, rows = [];          // each row: 128 coefficient bits as 4 words, plus the right side
    const basis = Array.from({ length: 128 }, (_, j) => { const s = new Uint32Array(4); s[j >> 5] = (1 << (j & 31)) >>> 0; return s; });
    const s1At = basis.map(() => []);             // s1 at each step, for each basis state
    basis.forEach((s, j) => { for (let t = 0; t < k; t++) { s1At[j].push(s[1]); xoshiroLinearStep(s); } });
    for (let t = 0; t < k; t++) {
        const y = xoshiroUnscramble(outputs[t]);
        for (let b = 0; b < 32; b++) {
            const row = new Uint32Array(5);
            for (let j = 0; j < 128; j++) if (s1At[j][t] >>> b & 1) row[j >> 5] |= (1 << (j & 31)) >>> 0;
            row[4] = y >>> b & 1; rows.push(row);
        }
    }
    let r = 0; const pivotCol = [];
    for (let col = 0; col < 128 && r < rows.length; col++) {
        const w = col >> 5, bit = (1 << (col & 31)) >>> 0;
        let p = r; while (p < rows.length && !(rows[p][w] & bit)) p++;
        if (p === rows.length) continue;
        [rows[r], rows[p]] = [rows[p], rows[r]];
        for (let i = 0; i < rows.length; i++) if (i !== r && rows[i][w] & bit) for (let q = 0; q < 5; q++) rows[i][q] ^= rows[r][q];
        pivotCol.push(col); r++;
    }
    if (r < 128) return null;                     // not enough independent equations
    const s = new Uint32Array(4);
    pivotCol.forEach((col, i) => { if (rows[i][4]) s[col >> 5] |= (1 << (col & 31)) >>> 0; });
    return s;
}
// a generator that continues from a recovered state
function xoshiroFromState(state) {
    const s = Uint32Array.from(state);
    return () => { const r = Math.imul(rotl32(Math.imul(s[1], 5) >>> 0, 7), 9) >>> 0; xoshiroLinearStep(s); return r; };
}
// serial test: split the stream into tuples of d consecutive outputs, keep `bits` bits of each (from bit `shift`),
// and count the 2^(d bits) possible tuples. For independent uniform outputs the chi-square statistic is about the
// number of cells minus one, with standard deviation about sqrt(2 cells); short cycles and planes make it huge.
function serialChiSquare(next, tuples, d, bits, shift) {
    const cells = 2 ** (d * bits), c = new Float64Array(cells), mask = (1 << bits) - 1;
    for (let i = 0; i < tuples; i++) { let k = 0; for (let j = 0; j < d; j++) k = k * (mask + 1) + ((next() >>> shift) & mask); c[k]++; }
    const e = tuples / cells; let s = 0; for (const v of c) s += (v - e) * (v - e) / e;
    return { chi: s, cells, z: (s - (cells - 1)) / Math.sqrt(2 * (cells - 1)) };
}
// linear complexity over GF(2) (Berlekamp-Massey on bits): the length of the shortest linear feedback shift
// register that produces the bit sequence. About n/2 for random bits; at most the state size for a linear generator.
function linearComplexity(bits) {
    const n = bits.length; let c = new Uint8Array(n + 1), b = new Uint8Array(n + 1); c[0] = b[0] = 1;
    let L = 0, m = -1;
    for (let i = 0; i < n; i++) {
        let d = bits[i]; for (let j = 1; j <= L; j++) d ^= c[j] & bits[i - j];
        if (!d) continue;
        const t = c.slice(); for (let j = 0; j + i - m <= n; j++) c[j + i - m] ^= b[j];
        if (2 * L <= i) { L = i + 1 - L; m = i; b = t; }
    }
    return L;
}
function bitStream(next, bit, n) { const out = new Uint8Array(n); for (let i = 0; i < n; i++) out[i] = next() >>> bit & 1; return out; }
// END core
