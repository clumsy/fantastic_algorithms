// BEGIN core
// Reed-Solomon codes over GF(256), the bytes-and-burst code of QR codes, CDs, DVDs, RAID 6 and deep-space links.
// A message of k bytes becomes a polynomial; the codeword is it times x^(n-k) plus the remainder modulo
// g(x) = (x - a^0)(x - a^1)...(x - a^(n-k-1)), so every codeword vanishes at those n - k powers of a primitive
// element a. Errors show up as nonzero values there, the syndromes; Berlekamp-Massey turns them into the error
// locator polynomial, a Chien search finds its roots (the error positions) and Forney's formula the error values.
// Up to floor((n - k) / 2) wrong bytes anywhere in the block are corrected.
const GF_EXP = new Uint8Array(512), GF_LOG = new Uint8Array(256);
(function () { let x = 1; for (let i = 0; i < 255; i++) { GF_EXP[i] = x; GF_LOG[x] = i; x <<= 1; if (x & 0x100) x ^= 0x11d; } for (let i = 255; i < 512; i++) GF_EXP[i] = GF_EXP[i - 255]; })();
const gfMul = (a, b) => (a && b ? GF_EXP[GF_LOG[a] + GF_LOG[b]] : 0);
const gfDiv = (a, b) => { if (!b) throw new Error('division by zero'); return a ? GF_EXP[(GF_LOG[a] + 255 - GF_LOG[b]) % 255] : 0; };
const gfPow = (a, e) => (a ? GF_EXP[((GF_LOG[a] * e) % 255 + 255) % 255] : (e ? 0 : 1));
const gfInv = a => GF_EXP[255 - GF_LOG[a]];
// polynomials as arrays, highest degree first
function polyMul(p, q) { const r = new Array(p.length + q.length - 1).fill(0); p.forEach((a, i) => q.forEach((b, j) => { r[i + j] ^= gfMul(a, b); })); return r; }
function polyEval(p, x) { let y = 0; for (const c of p) y = gfMul(y, x) ^ c; return y; }
function generator(nsym) { let g = [1]; for (let i = 0; i < nsym; i++) g = polyMul(g, [1, GF_EXP[i]]); return g; }
function rsEncode(msg, nsym) {                    // systematic: the message bytes, then nsym check bytes
    if (msg.length + nsym > 255) throw new Error('a block holds at most 255 bytes');
    const g = generator(nsym), out = msg.concat(new Array(nsym).fill(0));
    for (let i = 0; i < msg.length; i++) { const c = out[i]; if (c) for (let j = 1; j < g.length; j++) out[i + j] ^= gfMul(g[j], c); }
    return msg.concat(out.slice(msg.length));
}
function syndromes(cw, nsym) { const s = []; for (let i = 0; i < nsym; i++) s.push(polyEval(cw, GF_EXP[i])); return s; }
// Berlekamp-Massey over GF(256): the shortest LFSR (error locator, lowest degree first) generating the syndromes
function berlekampMassey(s) {
    let C = [1], B = [1], L = 0, m = 1, b = 1;
    for (let n = 0; n < s.length; n++) {
        let d = s[n]; for (let i = 1; i <= L; i++) d ^= gfMul(C[i] || 0, s[n - i]);
        if (d === 0) { m++; continue; }
        const T = C.slice(), coef = gfDiv(d, b), need = B.length + m;
        while (C.length < need) C.push(0);
        for (let i = 0; i < B.length; i++) C[i + m] ^= gfMul(coef, B[i]);
        if (2 * L <= n) { L = n + 1 - L; B = T; b = d; m = 1; } else m++;
    }
    return C.slice(0, L + 1);
}
function rsDecode(received, nsym) {
    const cw = received.slice(), n = cw.length, s = syndromes(cw, nsym);
    if (s.every(x => x === 0)) return { ok: true, msg: cw.slice(0, n - nsym), errors: [] };
    const lambda = berlekampMassey(s), L = lambda.length - 1;          // lambda(x) = prod (1 - X_j x), lowest first
    if (2 * L > nsym) return { ok: false, reason: 'too many errors' };
    const evalLow = (p, x) => { let y = 0; for (let i = p.length - 1; i >= 0; i--) y = gfMul(y, x) ^ p[i]; return y; };
    const pos = [];                               // Chien search: position i (from the end) is wrong iff lambda(a^-i) = 0
    for (let i = 0; i < n; i++) if (evalLow(lambda, gfPow(2, -i)) === 0) pos.push(i);
    if (pos.length !== L) return { ok: false, reason: 'error locator has the wrong number of roots' };
    // Forney: omega(x) = S(x) lambda(x) mod x^nsym; error value at X = X omega(1/X) / lambda'(1/X), with a^0 the first root
    const omega = new Array(nsym).fill(0);
    for (let i = 0; i < nsym; i++) for (let j = 0; j <= Math.min(i, L); j++) omega[i] ^= gfMul(s[i - j], lambda[j]);
    const dl = lambda.map((c, i) => (i % 2 ? c : 0)).slice(1);         // formal derivative in characteristic 2
    for (const i of pos) {
        const X = gfPow(2, i), Xi = gfInv(X);
        const mag = gfDiv(gfMul(X, evalLow(omega, Xi)), evalLow(dl, Xi));
        cw[n - 1 - i] ^= mag;
    }
    if (!syndromes(cw, nsym).every(x => x === 0)) return { ok: false, reason: 'correction failed' };
    return { ok: true, msg: cw.slice(0, n - nsym), errors: pos.map(i => n - 1 - i).sort((a, b) => a - b) };
}
// erasures (positions known to be bad, such as a lost disk or a scratched sector) cost one check byte each instead
// of two: with e erasures the code still corrects floor((nsym - e) / 2) unknown errors. Here only erasures, by
// solving for the erased bytes as a linear system over GF(256).
function rsFillErasures(received, nsym, erased) {
    const n = received.length, e = erased.length;
    if (e > nsym) return null;
    const cw = received.slice(); erased.forEach(p => { cw[p] = 0; });
    const s = syndromes(cw, nsym);              // s_i = sum over erased p of v_p a^(i (n - 1 - p)): solve e equations
    const A = []; for (let i = 0; i < e; i++) A.push(erased.map(p => gfPow(2, i * (n - 1 - p))).concat([s[i]]));
    for (let c = 0; c < e; c++) {                 // Gauss-Jordan elimination over GF(256)
        let r = c; while (r < e && !A[r][c]) r++; if (r === e) return null;
        [A[c], A[r]] = [A[r], A[c]]; const inv = gfInv(A[c][c]); A[c] = A[c].map(x => gfMul(x, inv));
        for (let q = 0; q < e; q++) if (q !== c && A[q][c]) { const f = A[q][c]; A[q] = A[q].map((x, j) => x ^ gfMul(f, A[c][j])); }
    }
    erased.forEach((p, c) => { cw[p] = A[c][e]; });
    return cw;
}
// END core
