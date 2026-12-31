'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const P = C.NTT_P;
    // 3 has order p - 1, so g^((p-1)/2^k) has order 2^k
    ok(C.powMod(3, (P - 1) / 2) === P - 1, 'primitive root');
    const naive = (f, g, p = P) => { const h = new Array(f.length + g.length - 1).fill(0); f.forEach((a, i) => g.forEach((b, j) => { h[i + j] = (h[i + j] + C.mulMod(((a % p) + p) % p, ((b % p) + p) % p, p)) % p; })); return h; };
    for (let t = 0; t < 300; t++) {
        const f = Array.from({ length: 1 + R(60) }, () => R(P)), g = Array.from({ length: 1 + R(60) }, () => R(P));
        ok(C.polyMul(f, g).join() === naive(f, g).join(), 'product');
    }
    // forward then inverse is the identity, and the transform evaluates the polynomial at the powers of the root
    const a = Array.from({ length: 16 }, () => R(P)), A = C.ntt(a.slice()), w = C.powMod(3, (P - 1) / 16);
    for (let k = 0; k < 16; k++) { let s = 0, x = 1; const xk = C.powMod(w, k); for (const c of a) { s = (s + C.mulMod(c, x)) % P; x = C.mulMod(x, xk); } ok(A[k] === s, 'evaluation ' + k); }
    ok(C.ntt(A.slice(), true).join() === a.join(), 'inverse');
    // power-series inverse and division with remainder
    for (let t = 0; t < 100; t++) {
        const n = 1 + R(70), f = Array.from({ length: n }, (_, i) => i === 0 ? 1 + R(P - 1) : R(P)), g = C.polyInverse(f, n);
        ok(C.polyMul(f, g).slice(0, n).every((v, i) => v === (i === 0 ? 1 : 0)), 'inverse series');
        const F = Array.from({ length: 1 + R(80) }, () => R(P)), gl = 1 + R(30), G = Array.from({ length: gl }, (_, i) => i === gl - 1 ? 1 + R(P - 1) : R(P));
        const { q, r } = C.polyDivMod(F, G), back = C.polyMul(q, G).map((v, i) => (v + (r[i] || 0)) % P);
        ok(F.every((v, i) => v === (back[i] || 0)) && back.slice(F.length).every(v => v === 0) && r.length < G.length, 'division');
    }
    // three primes: exact products of integers with coefficients up to a million and length 2,000 (sums near 2^51)
    const f = Array.from({ length: 2000 }, () => R(2000001) - 1000000), g = Array.from({ length: 2000 }, () => R(2000001) - 1000000);
    const ex = C.polyMulExact(f, g);
    for (let t = 0; t < 40; t++) { const k = R(3999); let s = 0n; for (let i = Math.max(0, k - 1999); i <= Math.min(k, 1999); i++) s += BigInt(f[i]) * BigInt(g[k - i]); ok(ex[k] === s, 'exact ' + k); }
    // speed: two polynomials of 2^17 terms
    const big = Array.from({ length: 1 << 17 }, () => R(P)), t0 = Date.now(); C.polyMul(big, big); const ms = Date.now() - t0;
    {
    // the post's 21 times 13 on a clock with 17 hours: the values at 1, 4, 16, 13, their products, and the way back
    const ring = [1, 4, 16, 13], at = f => ring.map(x => (f[0] + f[1] * x) % 17), pr = at([1, 2]).map((v, i) => v * at([3, 1])[i] % 17);
    const back = [0, 1, 2, 3].map(k => pr.reduce((s, v, j) => s + v * ring[(16 - j * k) % 4], 0) * 13 % 17);
    ok(at([1, 2]).join() === '3,9,16,10' && at([3, 1]).join() === '4,7,2,16' && pr.join() === '12,12,15,7' && back.join() === '3,7,2,0' && C.polyMul([1, 2], [3, 1]).slice(0, 3).join() === '3,7,2', '21 times 13: ' + pr + ' ' + back);
    }
    return 'products modulo 998244353 matched the double loop on 300 random pairs; the transform evaluates at the powers of a root of order 16 and inverts exactly; power-series inverses and division with remainder checked on 100 cases each; three primes and the Chinese remainder theorem gave exact products of length-2,000 polynomials with coefficients up to a million; two polynomials of 131,072 terms multiplied in ' + ms + ' ms';
};
