'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const pop = x => { let c = 0; for (; x; x &= x - 1) c++; return c; };
    // the transform against its definition, and twice is 2^n times the identity
    for (let n = 0; n <= 8; n++) {
        const N = 1 << n, f = Array.from({ length: N }, () => R(201) - 100), F = C.fwht(f.slice());
        for (let S = 0; S < N; S++) { let s = 0; for (let T = 0; T < N; T++) s += (pop(S & T) & 1 ? -1 : 1) * f[T]; ok(F[S] === s, 'definition ' + [n, S]); }
        ok(C.fwht(F.slice()).every((v, i) => v === N * f[i]), 'involution');
        ok(C.ifwht(F.slice()).every((v, i) => v === f[i]), 'inverse');
        // Parseval: the sum of squares grows by exactly N
        ok(F.reduce((a, v) => a + v * v, 0) === N * f.reduce((a, v) => a + v * v, 0), 'Parseval');
    }
    // XOR, AND and OR-free convolutions against the O(N^2) double loop
    let convs = 0;
    for (let t = 0; t < 300; t++) {
        const n = R(9), N = 1 << n, f = Array.from({ length: N }, () => R(21) - 10), g = Array.from({ length: N }, () => R(21) - 10);
        const hx = new Array(N).fill(0), ha = new Array(N).fill(0);
        for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) { hx[a ^ b] += f[a] * g[b]; ha[a & b] += f[a] * g[b]; }
        ok(C.xorConvolution(f, g).every((v, i) => v === hx[i]), 'xor convolution');
        ok(C.andConvolution(f, g).every((v, i) => v === ha[i]), 'and convolution');
        convs++;
    }
    // xorPower against k repeated convolutions modulo P, and the Nim count: first-player losses are XOR 0
    for (let t = 0; t < 100; t++) {
        const n = 1 + R(5), N = 1 << n, c = Array.from({ length: N }, () => R(4)), k = R(7);
        let h = new Array(N).fill(0); h[0] = 1;
        for (let r = 0; r < k; r++) { const g = new Array(N).fill(0); for (let a = 0; a < N; a++) for (let b = 0; b < N; b++) g[a ^ b] = (g[a ^ b] + h[a] * c[b]) % C.P; h = g; }
        ok(C.xorPower(c, k).every((v, i) => v === h[i]), 'xorPower ' + [n, k]);
    }
    // a big power: 10^18 piles, each of size 0..1023 — just check the counts sum to 1024^k mod P
    const big = C.xorPower(new Array(1024).fill(1), 1e18), tot = big.reduce((a, v) => (a + v) % C.P, 0);
    ok(tot === C.powMod(1024, 1e18), 'counts add up');
    // Walsh spectrum: linear functions have one spike, bent functions are flat; nonlinearity against brute force
    for (let a = 0; a < 16; a++) { const W = C.walshSpectrum(x => pop(x & a) & 1, 4); ok(W.every((v, b) => v === (b === a ? 16 : 0)), 'linear spike'); }
    const bent = x => ((x & 1) & (x >> 1 & 1)) ^ ((x >> 2 & 1) & (x >> 3 & 1));
    ok(C.walshSpectrum(bent, 4).every(v => Math.abs(v) === 4), 'bent function is flat');
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(5), N = 1 << n, tab = Array.from({ length: N }, () => R(2)), f = x => tab[x];
        let best = N;
        for (let a = 0; a < N; a++) for (const c of [0, 1]) { let d = 0; for (let x = 0; x < N; x++) if (tab[x] !== ((pop(a & x) & 1) ^ c)) d++; best = Math.min(best, d); }
        ok(C.nonlinearity(f, n) === best, 'nonlinearity ' + [n, C.nonlinearity(f, n), best]);
    }
    // the AES S-box component functions have nonlinearity 112, the best known for 8 bits
    const sbox = []; { let p = 1, q = 1; do { p = p ^ ((p << 1) & 0xff) ^ (p & 0x80 ? 0x1b : 0); q ^= q << 1; q ^= q << 2; q ^= q << 4; q &= 0xff; if (q & 0x80) q ^= 0x09; const x = q ^ ((q << 1) | (q >> 7)) & 0xff ^ ((q << 2) | (q >> 6)) & 0xff ^ ((q << 3) | (q >> 5)) & 0xff ^ ((q << 4) | (q >> 4)) & 0xff; sbox[p] = (x ^ 0x63) & 0xff; } while (p !== 1); sbox[0] = 0x63; }
    ok(sbox[0x53] === 0xed && sbox[0x00] === 0x63 && sbox[0xff] === 0x16, 'AES S-box');
    const nls = Array.from({ length: 255 }, (_, m) => C.nonlinearity(x => pop(sbox[x] & (m + 1)) & 1, 8));
    ok(nls.every(v => v === 112), 'AES nonlinearity ' + nls);
    // speed: n = 20
    const N20 = 1 << 20, f20 = Array.from({ length: N20 }, () => R(3)), t0 = Date.now(); C.fwht(f20); const ms = Date.now() - t0;
    {
    // the post's lamps: one lamp with 7 and 3 cards, two lamps with 4, 3, 2, 1, and the best guess for the cipher
    ok(C.xorConvolution([7, 3], [7, 3]).join() === '58,42' && C.xorPower([7, 3], 3).join() === '532,468', 'one lamp');
    ok(C.fwht([4, 3, 2, 1]).join() === '10,2,4,0' && C.xorConvolution([4, 3, 2, 1], [4, 3, 2, 1]).join() === '30,28,22,20' && C.xorConvolution([6, 4], [6, 4]).join() === '52,48', 'two lamps');
    }
    return 'the butterfly matched the definition for n up to 8, is its own inverse up to 2^n and keeps Parseval exactly; XOR and AND convolutions matched the double loop on ' + convs + ' random pairs; XOR powers matched repeated convolution; linear functions have one spectral spike and a bent function a flat spectrum; nonlinearity matched brute force, and all 255 XORs of AES S-box output bits have nonlinearity 112; 2^20 entries took ' + ms + ' ms';
};
