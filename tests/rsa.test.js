'use strict';
const crypto = require('crypto');
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const bytes = n => Uint8Array.from({ length: n }, () => R(256));
    // small keys: d is the inverse of e, CRT and plain decryption agree on every message tried
    for (let t = 0; t < 20; t++) {
        const k = C.rsaKeygen(256 + 32 * (t % 4), bytes);
        ok(k.n.toString(2).length === 256 + 32 * (t % 4) && k.e * k.d % ((k.p - 1n) * (k.q - 1n) / C.gcd(k.p - 1n, k.q - 1n)) === 1n, 'keygen');
        for (let r = 0; r < 10; r++) { const m = C.os2ip(bytes(20)) % k.n, c = C.rsaEncrypt(k, m); ok(C.rsaDecryptPlain(k, c) === m && C.rsaDecryptCRT(k, c) === m, 'round trip'); }
        // malleability: c * 2^e decrypts to 2m
        const m = 12345n, c2 = C.malleate(k, C.rsaEncrypt(k, m), 2n);
        ok(C.rsaDecryptCRT(k, c2) === 2n * m, 'malleable');
    }
    // the post's small numbers: n = 33, e = 3, d = 7; every message comes back, its circle fits into ten, and the tricks and the signature are right
    const toy = { n: 33n, e: 3n, d: C.egcdInv(3n, 10n), p: 3n, q: 11n, dp: 1n, dq: 7n, qinv: C.egcdInv(11n, 3n) }, pow = (a, k) => Number(C.modPow(BigInt(a), BigInt(k), 33n));
    ok(toy.d === 7n && [1, 2, 3, 4, 5, 6].map(k => pow(4, k)).join() === '4,16,31,25,1,4', 'powers of 4');
    for (let m = 0n; m < 33n; m++) { const c = C.rsaEncrypt(toy, m); ok(C.rsaDecryptPlain(toy, c) === m && C.rsaDecryptCRT(toy, c) === m && pow(m, 11) === Number(m), 'message ' + m); }
    const round = a => [1, 2, 3, 4, 5, 6, 7, 8, 9, 10].find(k => pow(a, k) === 1);
    ok(round(4) === 5 && round(2) === 10 && round(10) === 2 && [2, 7, 8].map(m => pow(m, 3)).join() === '8,13,17', 'circles');
    ok(C.modPow(9n, 7n, 11n) === 4n && C.malleate(toy, 31n, 2n) === 17n && C.rsaDecryptPlain(toy, 17n) === 8n && pow(4, 7) === 16 && pow(16, 3) === 4, 'halves, the doubled message and the signature');
    ok(String(2n ** 2048n).length === 617 && 65537 === 2 ** 16 + 1, 'sizes');
    // interoperability with Node: import our 2048-bit key as a JWK and cross-check OAEP-SHA-256 both ways
    const k = C.rsaKeygen(2048, bytes), b64 = x => Buffer.from(C.i2osp(x, C.byteLen(x))).toString('base64url');
    const jwk = { kty: 'RSA', n: b64(k.n), e: b64(k.e), d: b64(k.d), p: b64(k.p), q: b64(k.q), dp: b64(k.dp), dq: b64(k.dq), qi: b64(k.qinv) };
    const priv = crypto.createPrivateKey({ key: jwk, format: 'jwk' }), pub = crypto.createPublicKey(priv);
    const opts = key => ({ key, padding: crypto.constants.RSA_PKCS1_OAEP_PADDING, oaepHash: 'sha256' });
    for (let t = 0; t < 10; t++) {
        const msg = bytes(R(190));
        ok(Buffer.from(C.oaepDecrypt(k, crypto.publicEncrypt(opts(pub), msg))).equals(Buffer.from(msg)), 'Node encrypts, we decrypt');
        ok(crypto.privateDecrypt(opts(priv), Buffer.from(C.oaepEncrypt(k, msg, undefined, bytes))).equals(Buffer.from(msg)), 'we encrypt, Node decrypts');
    }
    // OAEP is randomised, and any change to the ciphertext is detected
    const m1 = C.utf8('attack at dawn'), c1 = C.oaepEncrypt(k, m1, undefined, bytes), c2 = C.oaepEncrypt(k, m1, undefined, bytes);
    ok(!Buffer.from(c1).equals(Buffer.from(c2)), 'randomised');
    let rejected = 0;
    for (let t = 0; t < 30; t++) { const bad = Uint8Array.from(c1); bad[R(bad.length)] ^= 1 << R(8); try { C.oaepDecrypt(k, bad); } catch (e) { rejected++; } }
    ok(rejected === 30, 'tampering detected ' + rejected);
    // the CRT speed-up on 2048 bits
    const c = C.rsaEncrypt(k, 42n); let t0 = Date.now(); for (let i = 0; i < 5; i++) C.rsaDecryptPlain(k, c); const plain = Date.now() - t0; t0 = Date.now(); for (let i = 0; i < 5; i++) C.rsaDecryptCRT(k, c); const crt = Date.now() - t0;
    ok(crt < plain, 'CRT faster ' + crt + ' vs ' + plain);
    return '20 keys of 256 to 352 bits: e d = 1 mod lcm(p-1, q-1), and plain and CRT decryption invert encryption on 200 messages; textbook RSA is malleable (c 2^e decrypts to 2m); a 2048-bit key interoperates with Node: OAEP-SHA-256 ciphertexts decrypt both ways, are randomised, and all 30 flipped-bit ciphertexts are rejected; CRT decryption ' + (plain / Math.max(1, crt)).toFixed(1) + ' times faster';
};
