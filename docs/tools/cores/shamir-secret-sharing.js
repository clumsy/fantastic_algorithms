// BEGIN core
// Shamir secret sharing (1979): to split a secret s into n shares so that any k recover it and any k - 1 reveal
// nothing, pick a random polynomial f of degree k - 1 with f(0) = s, and hand out the points (i, f(i)). k points
// fix the polynomial (Lagrange interpolation); with k - 1 points, every value of f(0) is equally consistent.
// Arithmetic is in a field: integers modulo the prime 2^127 - 1 for numbers, and GF(256) for byte strings, where
// each byte is shared with its own polynomial. For learning: real use needs a secure random source (used by
// default here), authenticated shares, and care with how shares are stored and combined.
const PRIME = (1n << 127n) - 1n;
const mod = (a, p = PRIME) => ((a % p) + p) % p;
function powMod(b, e, p = PRIME) { let r = 1n; b = mod(b, p); for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % p; b = b * b % p; } return r; }
const invMod = (a, p = PRIME) => powMod(a, p - 2n, p);
function secureBytes(n) { const a = new Uint8Array(n); globalThis.crypto.getRandomValues(a); return a; }
function randomField(bytes = secureBytes) { for (;;) { let x = 0n; for (const v of bytes(16)) x = x << 8n | BigInt(v); x &= PRIME; if (x < PRIME) return x; } }
function split(secret, n, k, bytes = secureBytes) {   // secret < PRIME; returns [[x, y], ...] for x = 1..n
    if (!(k >= 1 && k <= n && n < 1000)) throw new Error('need 1 <= k <= n');
    const coef = [mod(secret), ...Array.from({ length: k - 1 }, () => randomField(bytes))];
    return Array.from({ length: n }, (_, i) => { const x = BigInt(i + 1); let y = 0n; for (let j = k - 1; j >= 0; j--) y = (y * x + coef[j]) % PRIME; return [x, y]; });
}
function lagrangeAt(points, x0 = 0n, p = PRIME) {     // the value at x0 of the polynomial through the points
    let s = 0n;
    for (let i = 0; i < points.length; i++) {
        let num = 1n, den = 1n;
        for (let j = 0; j < points.length; j++) if (j !== i) { num = num * mod(x0 - points[j][0], p) % p; den = den * mod(points[i][0] - points[j][0], p) % p; }
        s = (s + points[i][1] * num % p * invMod(den, p)) % p;
    }
    return s;
}
const combine = shares => lagrangeAt(shares, 0n);
// GF(2^8) with the AES polynomial x^8 + x^4 + x^3 + x + 1, by log and exp tables over the generator 3
const GF_EXP = new Uint8Array(512), GF_LOG = new Uint8Array(256);
(() => { let x = 1; for (let i = 0; i < 255; i++) { GF_EXP[i] = x; GF_LOG[x] = i; x ^= (x << 1) ^ (x & 0x80 ? 0x11b : 0); x &= 255; } for (let i = 255; i < 512; i++) GF_EXP[i] = GF_EXP[i - 255]; })();
const gfMul = (a, b) => a && b ? GF_EXP[GF_LOG[a] + GF_LOG[b]] : 0;
const gfDiv = (a, b) => a ? GF_EXP[GF_LOG[a] + 255 - GF_LOG[b]] : 0;
function splitBytes(secret, n, k, bytes = secureBytes) {   // secret: Uint8Array; shares: { x, y: Uint8Array }, x = 1..n
    if (!(k >= 1 && k <= n && n <= 255)) throw new Error('need 1 <= k <= n <= 255');
    const shares = Array.from({ length: n }, (_, i) => ({ x: i + 1, y: new Uint8Array(secret.length) }));
    secret.forEach((s, b) => {
        const c = [s, ...bytes(k - 1)];
        for (const sh of shares) { let y = 0; for (let j = k - 1; j >= 0; j--) y = gfMul(y, sh.x) ^ c[j]; sh.y[b] = y; }   // Horner; addition is XOR
    });
    return shares;
}
function combineBytes(shares) {
    const len = shares[0].y.length, out = new Uint8Array(len);
    for (let b = 0; b < len; b++) {
        let s = 0;
        for (let i = 0; i < shares.length; i++) {
            let num = 1, den = 1;                         // the Lagrange basis at 0: prod x_j / (x_j - x_i), and minus is XOR
            for (let j = 0; j < shares.length; j++) if (j !== i) { num = gfMul(num, shares[j].x); den = gfMul(den, shares[j].x ^ shares[i].x); }
            s ^= gfMul(shares[i].y[b], gfDiv(num, den));
        }
        out[b] = s;
    }
    return out;
}
const utf8 = s => new TextEncoder().encode(s);
const hex = b => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
// END core
