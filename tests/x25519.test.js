'use strict';
const crypto = require('crypto');
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const fromHex = h => Uint8Array.from(h.match(/../g), x => parseInt(x, 16));
    const bytes = n => Uint8Array.from({ length: n }, () => R(256));
    // RFC 7748 section 5.2 test vectors
    ok(C.hex(C.x25519(fromHex('a546e36bf0527c9d3b16154b82465edd62144c0ac1fc5a18506a2244ba449ac4'), fromHex('e6db6867583030db3594c1a424b15f7c726624ec26b3353b10a903a6d0ab1c4c'))) === 'c3da55379de9c6908e94ea4df28d084f32eccf03491c71f754b4075577a28552', 'vector 1');
    ok(C.hex(C.x25519(fromHex('4b66e9d4d1b4673c5ad22691957d6af5c11b6421e0ea01d42ca4169e7918ba0d'), fromHex('e5210f12786811d3f4b7959d0538ae2c31dbe7106fc03c3efc4cd549c715a493'))) === '95cbde9476e8907d7aade45cb4b873f88b595a68799fa152e6f8f7647aac7957', 'vector 2');
    // iterated: k = u = 9, then (k, u) <- (x25519(k, u), k); after 1 and 1,000 iterations (RFC 7748)
    let k = fromHex('09' + '00'.repeat(31)), u = Uint8Array.from(k);
    for (let i = 1; i <= 1000; i++) { const r = C.x25519(k, u); u = k; k = r; if (i === 1) ok(C.hex(k) === '422c8e7a6227d7bca1350b3e2bb7279f7897b87bb6854b783c60e80311ae3079', 'iterated once'); }
    ok(C.hex(k) === '684cf59ba83309552800ef566f2f4d3c1c3887c49360e3875f2eb94d99532c51', 'iterated 1,000 times');
    // the RFC 7748 section 6.1 exchange
    const aSk = fromHex('77076d0a7318a57d3c16c17251b26645df4c2f87ebc0992ab177fba51db92c2a'), bSk = fromHex('5dab087e624a8a4b79e17f8b83800ee66f3bb1292618b6fd1c2f8b27ff88e0eb');
    const aPk = C.x25519Base(aSk), bPk = C.x25519Base(bSk);
    ok(C.hex(aPk) === '8520f0098930a754748b7ddcb43ef75a0dbf3a0d26381af4eba4a98eaa9b4e6a' && C.hex(bPk) === 'de9edb7d7b7dc1b4d35b61c2ece435373f8343c85b78674dadfc7e146f882b4f', 'public keys');
    ok(C.hex(C.x25519(aSk, bPk)) === '4a5d9d5ba4ce2de1728e3bf480350f25e07e21c947d19e3376f09b3c1e161742' && C.hex(C.x25519(bSk, aPk)) === C.hex(C.x25519(aSk, bPk)), 'shared');
    // against Node's X25519 on random keys
    const raw = key => key.export({ format: 'der', type: key.type === 'public' ? 'spki' : 'pkcs8' }).subarray(-32);
    for (let t = 0; t < 20; t++) {
        const a = crypto.generateKeyPairSync('x25519'), b = crypto.generateKeyPairSync('x25519');
        ok(C.hex(C.x25519Base(raw(a.privateKey))) === raw(a.publicKey).toString('hex'), 'Node public key');
        ok(C.hex(C.x25519(raw(a.privateKey), raw(b.publicKey))) === crypto.diffieHellman({ privateKey: a.privateKey, publicKey: b.publicKey }).toString('hex'), 'Node shared');
    }
    // the curve: the base point's x = 9 lies on y^2 = x^3 + 486662 x^2 + x, and the ladder is a homomorphism: [a]([b]P) = [ab]P
    const p = C.P25519, x = 9n, rhs = (x ** 3n + 486662n * x * x + x) % p;
    ok(C.modPow(rhs, (p - 1n) / 2n, p) === 1n, 'x = 9 on the curve');
    for (let t = 0; t < 10; t++) { const s1 = bytes(32), s2 = bytes(32); ok(C.hex(C.x25519(s1, C.x25519Base(s2))) === C.hex(C.x25519(s2, C.x25519Base(s1))), 'commutes'); }
    {
    // the post's curve with eleven places, modulo 43: Alice 5, Bob 3, both at place 4
    const add = (P, Q) => { if (!P) return Q; if (!Q) return P; const p = 43, m = x => ((x % p) + p) % p, inv = a => { for (let i = 1; i < p; i++) if (m(a * i) === 1) return i; }; if (P[0] === Q[0] && m(P[1] + Q[1]) === 0) return null; const l = P[0] === Q[0] ? m((3 * P[0] * P[0] + 12 * P[0] + 1) * inv(m(2 * P[1]))) : m((Q[1] - P[1]) * inv(m(Q[0] - P[0]))), x = m(l * l - 6 - P[0] - Q[0]); return [x, m(l * (P[0] - x) - P[1])]; };
    const hops = (k, P) => { let r = null; for (let i = 0; i < k; i++) r = add(r, P); return r; }, start = [4, 11];
    ok(hops(11, start) === null && hops(5, start).join() === '41,10' && hops(3, start).join() === '16,31', 'eleven places');
    ok(hops(5, hops(3, start)).join() === '15,28' && hops(3, hops(5, start)).join() === '15,28', 'the same place');
    ok(C.smallCurvePoints(43, 6).length === 43, 'all points');
    }
    return 'RFC 7748 vectors 1 and 2, the iterated test after 1 and 1,000 rounds, and the Alice-Bob exchange of section 6.1; equal to Node X25519 on 20 random key pairs; x = 9 is on the curve and the shared secrets commute on 10 random pairs';
};
