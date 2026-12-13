// BEGIN core
// Fully homomorphic encryption by Gentry, Sahai and Waters (2013): a ciphertext of a bit mu is a matrix C with
// C v = mu G v + e for the secret vector v = (1, -s), where G is the "gadget" matrix of powers of two and e is small.
// Adding ciphertexts adds bits; multiplying them is G^-1(C1) C2, where G^-1 writes every entry of C1 in binary.
// Since G^-1(C1) has entries 0 and 1, it multiplies the error by at most N, and NAND gates, which compute anything,
// follow. Toy parameters (n = 24) for learning only: real ones need n near 1,000.
const mod = (x, q) => ((x % q) + q) % q;
function seeded(seed) { let x = seed >>> 0; return () => { x = (x + 0x6D2B79F5) >>> 0; let t = x; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
function gaussianInt(rnd, sigma) { let u = 0; while (u === 0) u = rnd(); return Math.round(sigma * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rnd())); }
// n: LWE dimension; q = 2^l with l <= 30, so that N * q stays far below 2^53 and every sum is exact
function gswParams(n = 24, l = 30, sigma = 3.2) { const q = 2 ** l, N = (n + 1) * l; return { n, l, q, N, m: N, sigma }; }

// keys: secret s; public key A, an m x (n + 1) matrix whose rows (b, a) satisfy b = <a, s> + e, so that A v = e
function gswKeygen(P, rnd) {
    const s = Array.from({ length: P.n }, () => gaussianInt(rnd, P.sigma)), v = [1, ...s.map(x => -x)];      // small and signed: every product stays exact
    const A = Array.from({ length: P.m }, () => {
        const a = Array.from({ length: P.n }, () => Math.floor(rnd() * P.q));
        let b = gaussianInt(rnd, P.sigma); for (let i = 0; i < P.n; i++) b += a[i] * s[i];
        return [mod(b, P.q), ...a];
    });
    return { v, A };
}
// encryption: C = R A + mu G, with R a random 0/1 matrix of size N x m. Row k of G is 2^(k mod l) in column floor(k / l)
function gswEncrypt(P, A, mu, rnd) {
    const C = Array.from({ length: P.N }, () => new Array(P.n + 1).fill(0));
    for (let k = 0; k < P.N; k++) {
        const row = C[k];
        for (let j = 0; j < P.m; j++) if (rnd() < 0.5) { const Aj = A[j]; for (let c = 0; c <= P.n; c++) row[c] += Aj[c]; }
        for (let c = 0; c <= P.n; c++) row[c] = mod(row[c], P.q);
        if (mu) row[Math.floor(k / P.l)] = mod(row[Math.floor(k / P.l)] + mu * 2 ** (k % P.l), P.q);
    }
    return C;
}
// C v, the "phase" of every row: mu 2^(k mod l) v_col + error
function gswPhase(P, C, v) { return C.map(row => { let x = 0; for (let c = 0; c <= P.n; c++) x += row[c] * v[c]; return mod(x, P.q); }); }
// decryption reads row l - 2 (column 0, where v_0 = 1, scaled by 2^(l - 2) = q / 4): about q/4 for 1, about 0 for 0
function gswDecrypt(P, C, v) { const x = gswPhase(P, [C[P.l - 2]], v)[0], d = Math.min(x, P.q - x), d1 = Math.abs(x - P.q / 4); return d1 < d ? 1 : 0; }
// the error of a ciphertext whose bit is known: the largest |C v - mu G v| over its rows
function gswNoise(P, C, v, mu) {
    let worst = 0;
    gswPhase(P, C, v).forEach((x, k) => { const want = mu * mod(2 ** (k % P.l) * v[Math.floor(k / P.l)], P.q), e = mod(x - want, P.q); worst = Math.max(worst, Math.min(e, P.q - e)); });
    return worst;
}
// G^-1: the bits of every entry, as an N x N matrix of 0/1 (row r: entry c of C's row r in binary, l bits per column)
function bitDecompose(P, C) { return C.map(row => { const out = new Uint8Array(P.N); for (let c = 0; c <= P.n; c++) { let x = row[c]; for (let b = 0; b < P.l; b++) { out[c * P.l + b] = x & 1; x = Math.floor(x / 2); } } return out; }); }
// homomorphic operations
const gswAdd = (P, C1, C2) => C1.map((row, k) => row.map((x, c) => mod(x + C2[k][c], P.q)));
function gswMul(P, C1, C2, stats = null) {
    const D = bitDecompose(P, C1), out = Array.from({ length: P.N }, () => new Array(P.n + 1).fill(0));
    for (let r = 0; r < P.N; r++) { const Dr = D[r], o = out[r]; for (let k = 0; k < P.N; k++) if (Dr[k]) { const Ck = C2[k]; for (let c = 0; c <= P.n; c++) o[c] += Ck[c]; } for (let c = 0; c <= P.n; c++) o[c] = mod(o[c], P.q); }
    if (stats) stats.muls++;
    return out;
}
// NAND(a, b) = 1 - a b: G minus the product
function gswNand(P, C1, C2, stats) { const M = gswMul(P, C1, C2, stats); return M.map((row, k) => row.map((x, c) => mod((c === Math.floor(k / P.l) ? 2 ** (k % P.l) : 0) - x, P.q))); }
function gswNot(P, C) { return C.map((row, k) => row.map((x, c) => mod((c === Math.floor(k / P.l) ? 2 ** (k % P.l) : 0) - x, P.q))); }
// END core
