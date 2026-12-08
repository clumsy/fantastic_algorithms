// BEGIN core
// X25519 (Bernstein, 2006; RFC 7748): Diffie-Hellman on Curve25519, y^2 = x^3 + 486662 x^2 + x over the prime field
// p = 2^255 - 19. A secret is 32 random bytes, "clamped" (low 3 bits cleared, so the scalar is a multiple of the
// cofactor 8; bit 254 set, so every scalar has the same length); a public key is the x-coordinate of [k]B for the
// base point with x = 9. The Montgomery ladder computes [k]P from x-coordinates alone, with the same sequence of
// operations for every scalar bit: one doubling and one differential addition, swapped by the bit.
// For learning: BigInt arithmetic is not constant-time, so this leaks timing; use a real library for real keys.
const P25519 = (1n << 255n) - 19n, A24 = 121665n;          // (486662 - 2) / 4
const fmod = a => { a %= P25519; return a < 0n ? a + P25519 : a; };
function modPow(b, e, m) { let r = 1n; b %= m; for (; e > 0n; e >>= 1n) { if (e & 1n) r = r * b % m; b = b * b % m; } return r; }
function decodeLE(b) { let x = 0n; for (let i = b.length - 1; i >= 0; i--) x = x << 8n | BigInt(b[i]); return x; }
function encodeLE(x) { const out = new Uint8Array(32); for (let i = 0; i < 32; i++) { out[i] = Number(x & 255n); x >>= 8n; } return out; }
function clamp(k) { const c = Uint8Array.from(k); c[0] &= 248; c[31] &= 127; c[31] |= 64; return decodeLE(c); }
function ladder(k, u, trace) {                    // RFC 7748 section 5: returns x([k]P) for x(P) = u
    let x2 = 1n, z2 = 0n, x3 = u, z3 = 1n, swap = 0n;
    for (let t = 254; t >= 0; t--) {
        const bit = (k >> BigInt(t)) & 1n;
        swap ^= bit;
        if (swap) { [x2, x3] = [x3, x2]; [z2, z3] = [z3, z2]; }
        swap = bit;
        const A = fmod(x2 + z2), AA = A * A % P25519, B = fmod(x2 - z2), BB = B * B % P25519, E = fmod(AA - BB);
        const C = fmod(x3 + z3), D = fmod(x3 - z3), DA = D * A % P25519, CB = C * B % P25519;
        x3 = fmod(DA + CB); x3 = x3 * x3 % P25519;
        z3 = fmod(DA - CB); z3 = u * (z3 * z3 % P25519) % P25519;
        x2 = AA * BB % P25519;
        z2 = E * fmod(AA + A24 * E) % P25519;
        if (trace) trace.push(Number(bit));
    }
    if (swap) { [x2, x3] = [x3, x2]; [z2, z3] = [z3, z2]; }
    return x2 * modPow(z2, P25519 - 2n, P25519) % P25519;   // x2 / z2, by Fermat
}
function x25519(scalar, uBytes) {               // 32-byte scalar and u-coordinate -> 32-byte shared value
    const u = decodeLE(Uint8Array.from(uBytes, (v, i) => i === 31 ? v & 127 : v)) % P25519;   // the top bit is ignored
    return encodeLE(ladder(clamp(scalar), u));
}
const BASE = encodeLE(9n);
const x25519Base = sk => x25519(sk, BASE);
const hex = b => [...b].map(x => x.toString(16).padStart(2, '0')).join('');
// for the figure and demo: a small curve of the same Montgomery form over a tiny prime, with all its points
function smallCurvePoints(p, A) {
    const pts = [];
    for (let x = 0; x < p; x++) { const r = (x * x * x + A * x * x + x) % p; for (let y = 0; y < p; y++) if ((y * y) % p === r) pts.push([x, y]); }
    return pts;
}
// END core
