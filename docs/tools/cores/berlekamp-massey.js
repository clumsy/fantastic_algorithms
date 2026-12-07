// BEGIN core
// Berlekamp-Massey: the shortest linear recurrence s[i] = c[0] s[i-1] + c[1] s[i-2] + ... + c[L-1] s[i-L]
// that generates a sequence, in O(N^2) for N terms, here over the integers modulo the prime P. It keeps the best
// recurrence C so far and, when C mispredicts a term by d (the discrepancy), subtracts a multiple of the
// recurrence B it had before its last length change, shifted so that the correction only touches this term.
// With 2L terms of a sequence that obeys some recurrence of length L, the answer is that recurrence.
const P = 998244353;
const mulMod = (a, b) => ((a * (b >>> 16)) % P * 65536 + a * (b & 65535)) % P;   // exact: no product passes 2^53
function powMod(a, e) { let r = 1; a %= P; while (e > 0) { if (e % 2) r = mulMod(r, a); a = mulMod(a, a); e = Math.floor(e / 2); } return r; }
const modP = x => ((x % P) + P) % P;

function berlekampMassey(s, steps) {          // s: terms (integers); returns c with s[i] = sum c[j] s[i-1-j] (mod P)
    s = s.map(modP);
    let C = [1], B = [1], L = 0, m = 1, b = 1;    // C, B as polynomials 1 - c1 x - c2 x^2 ...: C[0] = 1
    for (let i = 0; i < s.length; i++) {
        let d = 0;                                // discrepancy: how far C's prediction of s[i] is off
        for (let j = 0; j <= L; j++) d = (d + mulMod(C[j] || 0, s[i - j])) % P;
        if (d === 0) { m++; if (steps) steps.push({ i, d, L, C: C.slice() }); continue; }
        const coef = mulMod(d, powMod(b, P - 2)), T = C.slice();
        while (C.length < B.length + m) C.push(0);
        for (let j = 0; j < B.length; j++) C[j + m] = modP(C[j + m] - mulMod(coef, B[j]));
        if (2 * L <= i) { L = i + 1 - L; B = T; b = d; m = 1; } else m++;
        if (steps) steps.push({ i, d, L, C: C.slice(0, L + 1) });
    }
    return C.slice(1, L + 1).map(x => modP(-x));
}

// the n-th term (from 0) of a sequence with recurrence c and first terms s, in O(L^2 log n):
// x^n modulo the characteristic polynomial x^L - c[0] x^(L-1) - ... - c[L-1] gives the weights of s[0..L-1]
function nthTerm(c, s, n) {
    const L = c.length;
    if (L === 0) return 0;
    if (n < L) return modP(s[n]);
    const mulPoly = (a, b) => {                   // a * b mod the characteristic polynomial
        const r = new Array(2 * L - 1).fill(0);
        for (let i = 0; i < L; i++) if (a[i]) for (let j = 0; j < L; j++) r[i + j] = (r[i + j] + mulMod(a[i], b[j])) % P;
        for (let k = 2 * L - 2; k >= L; k--) if (r[k]) for (let j = 0; j < L; j++) r[k - 1 - j] = (r[k - 1 - j] + mulMod(r[k], c[j])) % P;
        return r.slice(0, L);
    };
    let res = new Array(L).fill(0), base = new Array(L).fill(0);
    res[0] = 1;
    if (L === 1) base[0] = c[0] % P; else base[1] = 1;
    for (let e = n; e > 0; e = Math.floor(e / 2)) { if (e % 2) res = mulPoly(res, base); base = mulPoly(base, base); }
    let t = 0;
    for (let i = 0; i < L; i++) t = (t + mulMod(res[i], modP(s[i]))) % P;
    return t;
}
// END core
