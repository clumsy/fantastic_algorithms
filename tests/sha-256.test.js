'use strict';
const crypto = require('crypto');
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const bytes = n => Buffer.from(Array.from({ length: n }, () => R(256)));   // seeded, so runs repeat
    // the post's tiny hash, and how fast "hello" and "hallo" drift apart in the real one
    const tiny = w => { const s = [1]; for (const ch of w) s.push((s[s.length - 1] * 31 + ch.charCodeAt(0) - 96) % 1000); return s.slice(1).join(); };
    ok(tiny('hello') === '39,214,646,38,193' && tiny('hallo').endsWith(',29') && tiny('boo').endsWith(',193'), 'the tiny hash');
    const stir = w => { const t = []; C.sha256Compress(C.SHA256_H0.slice(), C.sha256Pad(C.utf8(w))[0], t); return t; }, one = stir('hello'), two = stir('hallo');
    const apart = [1, 2, 3, 4, 5, 6, 12, 64].map(r => one[r - 1].reduce((s, x, i) => s + ((x ^ two[r - 1][i]) >>> 0).toString(2).replace(/0/g, '').length, 0));
    ok(apart.join() === '2,16,48,73,95,116,129,116', 'how fast it spreads ' + apart);
    // FIPS 180-4 / NIST examples
    ok(C.sha256Hex('abc') === 'ba7816bf8f01cfea414140de5dae2223b00361a396177a9cb410ff61f20015ad', 'abc');
    ok(C.sha256Hex('') === 'e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855', 'empty');
    ok(C.sha256Hex('abcdbcdecdefdefgefghfghighijhijkijkljklmklmnlmnomnopnopq') === '248d6a61d20638b8e5c026930c3e6039a33ce45964ff2167f6ecedd419db06c1', '448 bits');
    ok(C.sha256Hex(C.utf8('a'.repeat(1000000))) === 'cdc76e5c9914fb9281a1c7e284d73e67f1809a48a497200e046d39ccc7112cd0', 'a million a');
    // against Node's implementation at every length around the block boundaries, and random inputs
    for (let n = 0; n < 200; n++) { const b = bytes(n); ok(C.hex(C.sha256(b)) === crypto.createHash('sha256').update(b).digest('hex'), 'length ' + n); }
    for (let t = 0; t < 200; t++) { const b = bytes(R(5000)); ok(C.hex(C.sha256(b)) === crypto.createHash('sha256').update(b).digest('hex'), 'random'); }
    // HMAC: RFC 4231 test case 2, and random keys against Node, including keys longer than a block
    ok(C.hex(C.hmacSha256(C.utf8('Jefe'), C.utf8('what do ya want for nothing?'))) === '5bdcc146bf60754e6a042426089575c75a003f089d2739839dec58b964ec3843', 'RFC 4231');
    for (let t = 0; t < 100; t++) { const k = bytes(R(150)), m = bytes(R(300)); ok(C.hex(C.hmacSha256(k, m)) === crypto.createHmac('sha256', k).update(m).digest('hex'), 'HMAC'); }
    // avalanche: flipping one input bit changes about half of the 256 output bits
    let total = 0, lo = 256, hi = 0; const T = 2000;
    for (let t = 0; t < T; t++) {
        const b = bytes(1 + R(100)), c = Uint8Array.from(b), i = R(b.length * 8); c[i >> 3] ^= 1 << (i & 7);
        const x = C.sha256(b), y = C.sha256(c); let d = 0; for (let j = 0; j < 32; j++) { let v = x[j] ^ y[j]; while (v) { d += v & 1; v >>= 1; } }
        total += d; lo = Math.min(lo, d); hi = Math.max(hi, d);
    }
    ok(Math.abs(total / T - 128) < 1.5, 'avalanche ' + total / T);
    return 'the FIPS 180-4 examples (abc, empty, 448 bits, a million a); equal to Node crypto at every length 0..199 and 200 random inputs; HMAC: RFC 4231 case 2 and 100 random keys; one flipped input bit changes ' + (total / T).toFixed(1) + ' of 256 output bits on average (' + lo + ' to ' + hi + ')';
};
