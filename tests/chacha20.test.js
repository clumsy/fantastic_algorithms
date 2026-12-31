'use strict';
const crypto = require('crypto');
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's H and its noise, and the tiny numbers of the stirring
    ok((72 ^ 0b10110101) === 0b11111101 && (0b11111101 ^ 0b10110101) === 72, 'one letter');
    const a4 = (0b0101 + 0b0011) % 16, d4 = 0b1001 ^ a4; ok(a4 === 0b1000 && d4 === 0b0001 && ((d4 << 2 | d4 >> 2) & 15) === 0b0100, 'tiny numbers');
    const fromHex = h => Uint8Array.from(h.replace(/[\s:]/g, '').match(/../g), x => parseInt(x, 16));
    const bytes = n => Uint8Array.from({ length: n }, () => R(256));
    // RFC 8439 2.1.1: the quarter round test vector
    const s = new Uint32Array([0x11111111, 0x01020304, 0x9b8d6f43, 0x01234567]);
    C.quarterRound(s, 0, 1, 2, 3);
    ok([...s].map(x => x.toString(16)).join() === 'ea2a92f4,cb1cf8ce,4581472e,5881c4bb', 'quarter round');
    // RFC 8439 2.3.2: the block function
    const key = fromHex('000102030405060708090a0b0c0d0e0f101112131415161718191a1b1c1d1e1f');
    const blk = C.chachaBlock(key, 1, fromHex('000000090000004a00000000'));
    ok(C.hex(blk) === '10f1e7e4d13b5915500fdd1fa32071c4c7d1f4c733c068030422aa9ac3d46c4ed2826446079faa0914c2d705d98b02a2b5129cd1de164eb9cbd083e8a2503c4e', 'block');
    // RFC 8439 2.4.2: encrypting the "sunscreen" text
    const pt = C.utf8("Ladies and Gentlemen of the class of '99: If I could offer you only one tip for the future, sunscreen would be it.");
    const ct = C.chacha20(key, fromHex('000000000000004a00000000'), 1, pt);
    ok(C.hex(ct).startsWith('6e2e359a2568f98041ba0728dd0d6981e97e7aec1d4360c20a27afccfd9fae0bf91b65c5524733ab8f593dabcd62b3571639d624e65152ab8f530c359f0861d807ca0dbf500d6a6156a38e088a22b65e52bc514d16ccf806818ce91ab77937365af90bbf74a35be6b40b8eedf2785e42874d'), 'sunscreen');
    ok(new TextDecoder().decode(C.chacha20(key, fromHex('000000000000004a00000000'), 1, ct)) === new TextDecoder().decode(pt), 'decrypts');
    // against Node's chacha20 (16-byte IV = 4-byte little-endian counter || 12-byte nonce) on random inputs and lengths
    for (let t = 0; t < 60; t++) {
        const k = bytes(32), n = bytes(12), c0 = R(1000), m = bytes(R(700)), iv = Buffer.concat([Buffer.from(Uint8Array.of(c0 & 255, c0 >> 8 & 255, 0, 0)), Buffer.from(n)]);
        const node = crypto.createCipheriv('chacha20', k, iv).update(m);
        ok(Buffer.from(C.chacha20(k, n, c0, m)).equals(node), 'Node ' + t);
    }
    // nonce reuse: the XOR of two ciphertexts under the same key and nonce is the XOR of the plaintexts
    const m1 = C.utf8('attack at dawn, bring the maps'), m2 = C.utf8('retreat at six, leave the guns'), k2 = bytes(32), n2 = bytes(12);
    const x = C.chacha20(k2, n2, 0, m1).map((v, i) => v ^ C.chacha20(k2, n2, 0, m2)[i]);
    ok(x.every((v, i) => v === (m1[i] ^ m2[i])), 'nonce reuse leaks the XOR');
    // keystream statistics: 1 MiB has close to 50% one bits and no repeated 16-byte block
    const ks = C.chacha20(bytes(32), bytes(12), 0, new Uint8Array(1 << 20));
    let ones = 0; for (const v of ks) { let b = v; while (b) { ones += b & 1; b >>= 1; } }
    const seen = new Set(); for (let i = 0; i < ks.length; i += 16) seen.add(C.hex(ks.subarray(i, i + 16)));
    ok(Math.abs(ones / (8 << 20) - 0.5) < 0.001 && seen.size === ks.length / 16, 'keystream');
    return 'RFC 8439 quarter round, block function and sunscreen encryption vectors; equal to Node chacha20 on 60 random keys, nonces, counters and lengths; reusing a nonce leaks the XOR of the plaintexts; 1 MiB of keystream has ' + (100 * ones / (8 << 20)).toFixed(3) + '% one bits and no repeated 16-byte block';
};
