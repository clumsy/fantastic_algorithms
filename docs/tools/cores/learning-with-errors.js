// BEGIN core
// Learning with errors (Regev, 2005): a secret vector s of length n, and samples (a, <a, s> + e mod q) with a
// uniform and e a small random error. Without the errors, Gaussian elimination would find s from n samples; with
// them, the best known attacks take time exponential in n, for quantum computers too. A message m modulo t is
// hidden as b = <a, s> + e + m * floor(q / t): whoever knows s subtracts <a, s>, and the error is small enough to
// round away. Ciphertexts add componentwise, so plaintexts add, and errors add too: the error is the budget.
// Toy parameters, for learning only: not constant-time, and the sampler is not a true discrete Gaussian.
function seeded(seed) { let x = seed >>> 0; return () => { x = (x + 0x6D2B79F5) >>> 0; let t = x; t = Math.imul(t ^ (t >>> 15), t | 1); t ^= t + Math.imul(t ^ (t >>> 7), t | 61); return ((t ^ (t >>> 14)) >>> 0) / 4294967296; }; }
const mod = (x, q) => ((x % q) + q) % q;
// a rounded normal of standard deviation sigma: close enough to a discrete Gaussian for a demonstration
function smallError(rnd, sigma) { let u = 0; while (u === 0) u = rnd(); return Math.round(sigma * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * rnd())); }
// parameters: dimension n, modulus q (a power of two below 2^30, so every inner product stays exact in doubles),
// plaintext modulus t, error width sigma, and m public samples
function lweParams(n = 256, logq = 26, t = 256, sigma = 3.2, m = 512) { const q = 2 ** logq; return { n, q, t, sigma, m, delta: Math.floor(q / t) }; }
function dotMod(a, s, q) { let x = 0; for (let i = 0; i < a.length; i++) x += a[i] * s[i]; return mod(x, q); }

// secret key: a ternary vector; public key: m samples (A_j, b_j = <A_j, s> + e_j)
function lweKeygen(P, rnd) {
    const s = Array.from({ length: P.n }, () => Math.floor(rnd() * 3) - 1);
    const A = Array.from({ length: P.m }, () => Array.from({ length: P.n }, () => Math.floor(rnd() * P.q)));
    const b = A.map(a => mod(dotMod(a, s, P.q) + smallError(rnd, P.sigma), P.q));
    return { s, pub: { A, b } };
}
// public-key encryption: combine the public samples with random coefficients x_j in {-1, 0, 1}, which gives
// another sample with a larger error, sum x_j e_j, and put the message in the high bits:
// (sum x_j A_j, sum x_j b_j + m delta). Coefficients of mean 0 keep the error centred, so errors of many
// ciphertexts add like a random walk; a plain subset sum would give each one the same offset, sum e_j / 2.
function lweEncrypt(P, pub, m, rnd) {
    const a = new Array(P.n).fill(0); let b = 0;
    for (let j = 0; j < P.m; j++) {
        const x = Math.floor(rnd() * 3) - 1;
        if (x) { const Aj = pub.A[j]; for (let i = 0; i < P.n; i++) a[i] += x * Aj[i]; b += x * pub.b[j]; }
    }
    return { a: a.map(v => mod(v, P.q)), b: mod(b + mod(m, P.t) * P.delta, P.q) };
}
// the standard deviation of a fresh ciphertext's error: sqrt(2m/3) sigma, since 2/3 of the coefficients are +-1
const freshSigma = P => P.sigma * Math.sqrt(2 * P.m / 3);
// the noisy value b - <a, s> = m delta + error, rounded to the nearest multiple of delta
function lwePhase(P, s, c) { return mod(c.b - dotMod(c.a, s, P.q), P.q); }
function lweDecrypt(P, s, c) { return mod(Math.round(lwePhase(P, s, c) / P.delta), P.t); }
// the error left in a ciphertext whose plaintext is known; decryption is right while |error| < delta / 2
function lweNoise(P, s, c, m) { const e = mod(lwePhase(P, s, c) - mod(m, P.t) * P.delta, P.q); return e > P.q / 2 ? e - P.q : e; }

// homomorphic operations with the public key only: componentwise addition, and multiplication by a small integer,
// which multiplies the error by the same integer
const lweAdd = (P, c1, c2) => ({ a: c1.a.map((x, i) => mod(x + c2.a[i], P.q)), b: mod(c1.b + c2.b, P.q) });
const lweScale = (P, c, k) => ({ a: c.a.map(x => mod(x * k, P.q)), b: mod(c.b * k, P.q) });
const lweAddPlain = (P, c, k) => ({ a: c.a, b: mod(c.b + mod(k, P.t) * P.delta, P.q) });

// how many fresh ciphertexts can be summed while the error stays within 4 standard deviations of delta / 2:
// errors add like a random walk, so the standard deviation of a sum of k grows like sqrt(k)
function additionBudget(P) { return Math.floor((P.delta / 2 / (4 * freshSigma(P))) ** 2); }

// without the error the secret falls to linear algebra: n samples of <a, s> mod q, solved by Gaussian elimination
// modulo the prime q. This is why the errors are what make the problem hard.
function solveWithoutErrors(samples, n, q) {
    const inv = a => { let [r0, r1, s0, s1] = [mod(a, q), q, 1n, 0n].map(BigInt); while (r1) { const k = r0 / r1; [r0, r1] = [r1, r0 - k * r1]; [s0, s1] = [s1, s0 - k * s1]; } return Number(((s0 % BigInt(q)) + BigInt(q)) % BigInt(q)); };
    const mul = (x, y) => Number(BigInt(x) * BigInt(y) % BigInt(q));
    const M = samples.map(([a, b]) => [...a, b]);
    for (let col = 0, row = 0; col < n; col++) {
        const piv = M.findIndex((r, i) => i >= row && r[col] !== 0);
        if (piv < 0) return null;
        [M[row], M[piv]] = [M[piv], M[row]];
        const iv = inv(M[row][col]); M[row] = M[row].map(x => mul(x, iv));
        for (let i = 0; i < M.length; i++) if (i !== row && M[i][col]) { const f = M[i][col]; M[i] = M[i].map((x, j) => mod(x - mul(f, M[row][j]), q)); }
        row++;
    }
    return M.slice(0, n).map(r => r[n]);
}
// END core
