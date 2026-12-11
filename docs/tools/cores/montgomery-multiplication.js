// BEGIN core
// Montgomery multiplication: for an odd modulus n and R = 2^k > n, keep every number a as aR mod n ("Montgomery
// form"). The product of two such numbers, (aR)(bR) = abR^2, is brought back to abR by REDC, which divides by R
// instead of reducing mod n: add the multiple of n that clears the low k bits, then shift right by k.
// No division by n anywhere: only multiplications, masks and shifts.
function bitLength(x) { return x === 0n ? 0 : x.toString(2).length; }
// -n^-1 mod 2^k by Newton's iteration on integers (Hensel lifting): if x n = 1 mod 2^j, then x (2 - n x) makes it
// hold mod 2^(2j). n x = 1 mod 8 already for x = n when n is odd, so 3, 6, 12, 24, ... bits: about log2(k) steps.
function negInvPow2(n, k) {
    const mask = (1n << BigInt(k)) - 1n; let x = n & mask, steps = 0;
    for (let bits = 3; bits < k; bits *= 2, steps++) x = (x * (2n - n * x)) & mask;
    return { nPrime: (-x) & mask, steps };
}
function montgomery(n) {
    if (n <= 1n || (n & 1n) === 0n) throw new Error('the modulus must be odd and greater than 1');
    const k = bitLength(n), K = BigInt(k), R = 1n << K, mask = R - 1n, { nPrime } = negInvPow2(n, k);
    const R2 = (R * R) % n;                       // computed once, with one ordinary division
    const redc = t => {                           // t < n R; returns t R^-1 mod n
        const m = ((t & mask) * nPrime) & mask;   // m n = -t mod R, so t + m n is a multiple of R
        const u = (t + m * n) >> K;               // u < 2n
        return u >= n ? u - n : u;
    };
    const ctx = {
        n, k, R, nPrime, redc,
        to: a => redc((a % n) * R2),              // a R mod n
        from: a => redc(a),                       // a
        mul: (a, b) => redc(a * b),               // (aR)(bR) -> abR
        one: null,
    };
    ctx.one = ctx.to(1n);
    ctx.pow = (a, e) => {                         // a^e mod n, square-and-multiply in Montgomery form
        let r = ctx.one, x = ctx.to(a);
        for (let i = bitLength(e) - 1; i >= 0; i--) { r = ctx.mul(r, r); if ((e >> BigInt(i)) & 1n) r = ctx.mul(r, x); }
        return ctx.from(r);
    };
    return ctx;
}
function powModPlain(a, e, n) {                  // the same exponentiation with % after every product
    let r = 1n, x = a % n;
    for (let i = bitLength(e) - 1; i >= 0; i--) { r = r * r % n; if ((e >> BigInt(i)) & 1n) r = r * x % n; }
    return r;
}
// the word-by-word form that hardware and bignum libraries use (CIOS): process the multiplier one w-bit word at a
// time, clearing the lowest word of the running sum with a multiple of n after each, so the sum never exceeds
// about two words more than n. Here with 16-bit words held in ordinary numbers, every product exact in a double.
function toWords(x, s) { const w = new Array(s).fill(0); for (let i = 0; i < s; i++) { w[i] = Number(x & 0xffffn); x >>= 16n; } return w; }
function fromWords(w) { let x = 0n; for (let i = w.length - 1; i >= 0; i--) x = (x << 16n) | BigInt(w[i]); return x; }
function montMulWords(a, b, n, n0, s) {          // a, b < n as s words; n0 = -n^-1 mod 2^16; returns a b 2^(-16 s) mod n
    const t = new Array(s + 2).fill(0);
    for (let i = 0; i < s; i++) {
        let c = 0;                                // t += a * b[i]
        for (let j = 0; j < s; j++) { const v = t[j] + a[j] * b[i] + c; t[j] = v % 65536; c = Math.floor(v / 65536); }
        let v = t[s] + c; t[s] = v % 65536; t[s + 1] = Math.floor(v / 65536);
        const m = (t[0] * n0) % 65536;            // makes the lowest word of t + m n zero
        v = t[0] + m * n[0]; c = Math.floor(v / 65536);
        for (let j = 1; j < s; j++) { v = t[j] + m * n[j] + c; t[j - 1] = v % 65536; c = Math.floor(v / 65536); }
        v = t[s] + c; t[s - 1] = v % 65536; t[s] = t[s + 1] + Math.floor(v / 65536); t[s + 1] = 0;   // shift down a word
    }
    let ge = t[s] > 0;                            // t < 2n: subtract n once if needed
    if (!ge) { ge = true; for (let j = s - 1; j >= 0; j--) if (t[j] !== n[j]) { ge = t[j] > n[j]; break; } }
    const out = t.slice(0, s);
    if (ge) { let br = 0; for (let j = 0; j < s; j++) { let v = out[j] - n[j] - br; br = v < 0 ? 1 : 0; out[j] = v + br * 65536; } }
    return out;
}
// Barrett reduction, the other division-free method: precompute mu = floor(4^k / n) and estimate the quotient of
// t by n as ((t >> (k - 1)) mu) >> (k + 1); it is at most two too small, so at most two subtractions fix it
function barrett(n) {
    const k = BigInt(bitLength(n)), mu = (1n << (2n * k)) / n;
    return { reduce: t => { let r = t - (((t >> (k - 1n)) * mu) >> (k + 1n)) * n, fixes = 0; while (r >= n) { r -= n; fixes++; } return { r, fixes }; } };
}
// Miller-Rabin with every multiplication in Montgomery form
function isProbablePrimeMont(n, bases = [2n, 3n, 5n, 7n, 11n, 13n, 17n, 19n, 23n, 29n, 31n, 37n]) {
    if (n < 2n) return false;
    for (const p of bases) { if (n === p) return true; if (n % p === 0n) return false; }
    const M = montgomery(n), minus1 = M.to(n - 1n);
    let d = n - 1n, s = 0; while ((d & 1n) === 0n) { d >>= 1n; s++; }
    outer: for (const a of bases) {
        let x = M.to(M.pow(a, d));
        if (x === M.one || x === minus1) continue;
        for (let r = 1; r < s; r++) { x = M.mul(x, x); if (x === minus1) continue outer; if (x === M.one) return false; }
        return false;
    }
    return true;
}
// END core
