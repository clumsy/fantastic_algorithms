'use strict';
const crypto = require('crypto');
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const bytes = n => Uint8Array.from({ length: n }, () => R(256));           // seeded, so runs repeat
    // the post's numbers: 23 and 4 with the secrets 3 and 7, all the powers of 4, and Eve's two ways
    const m23 = (x, k) => Number(C.modPow(BigInt(x), BigInt(k), 23n));
    ok(m23(4, 3) === 18 && m23(4, 7) === 8 && m23(8, 3) === 6 && m23(18, 7) === 6 && m23(4, 21) === 6, 'Alice and Bob');
    ok([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(k => m23(4, k)).join() === '4,16,18,3,12,2,8,9,13,6,1' && 8 * m23(4, 4) % 23 === 1 && m23(22, 2) === 1 && C.babyStepGiantStep(4n, 8n, 23n, 11n).x === 7n, 'Eve');
    // the RFC 3526 prime: equal to Node's built-in modp14, a safe prime, and 2 generates the order-q subgroup
    const p = C.MODP2048, q = (p - 1n) / 2n, G = { p, q, g: 2n };
    ok(p.toString(16) === crypto.getDiffieHellman('modp14').getPrime('hex').replace(/^0+/, ''), 'equals Node modp14');
    ok(p.toString(2).length === 2048 && C.isProbablePrime(p, 8, bytes) && C.isProbablePrime(q, 8, bytes), 'safe prime');
    ok(C.modPow(2n, q, p) === 1n, '2 has order q');
    // an exchange agrees, and matches Node's own Diffie-Hellman with the same secrets
    const a = C.dhKeypair(G, bytes), b = C.dhKeypair(G, bytes), s1 = C.dhShared(G, a.secret, b.pub), s2 = C.dhShared(G, b.secret, a.pub);
    ok(s1 === s2, 'shared secrets agree');
    const nd = crypto.createDiffieHellman(crypto.getDiffieHellman('modp14').getPrime(), Buffer.from([2]));
    nd.setPrivateKey(Buffer.from(a.secret.toString(16).padStart(512, '0'), 'hex'));
    ok(BigInt('0x' + nd.computeSecret(Buffer.from(b.pub.toString(16).padStart(512, '0'), 'hex')).toString('hex')) === s1, 'equals Node DH');
    // invalid public values are refused: 0, 1, p - 1 (order 2), and values that are not reduced mod p
    for (const bad of [0n, 1n, p - 1n, p, p + 2n]) { let threw = false; try { C.dhShared(G, a.secret, bad); } catch (e) { threw = true; } ok(threw, 'refused ' + bad); }
    // Miller-Rabin against trial division on small numbers, and Carmichael numbers
    for (let n = 0n; n < 3000n; n++) { let pr = n >= 2n; for (let d = 2n; d * d <= n; d++) if (n % d === 0n) { pr = false; break; } ok(C.isProbablePrime(n, 16, bytes) === pr, 'MR ' + n); }
    for (const c of [561n, 1105n, 1729n, 2465n, 2821n, 6601n, 8911n, 41041n]) ok(!C.isProbablePrime(c, 16, bytes), 'Carmichael ' + c);
    // small groups fall to baby-step giant-step
    let found = 0, steps = [];
    for (const bits of [24, 32, 40]) {
        const H = C.safePrime(bits, bytes);
        ok(H.p.toString(2).length === bits && C.isProbablePrime(H.q, 16, bytes) && C.modPow(H.g, H.q, H.p) === 1n, 'safe prime ' + bits);
        for (let t = 0; t < 3; t++) {
            const k = C.dhKeypair(H, bytes), r = C.babyStepGiantStep(H.g, k.pub, H.p, H.q);
            ok(r && C.modPow(H.g, r.x, H.p) === k.pub && r.x === k.secret, 'BSGS ' + bits);
            ok(r.steps <= 2 * Math.ceil(Math.sqrt(Number(H.q))) + 1, 'steps');
            found++; if (t === 0) steps.push(r.steps);
        }
    }
    return 'the RFC 3526 2048-bit prime equals Node modp14, is a safe prime, and 2 has order q; an exchange agrees and matches Node Diffie-Hellman; invalid public values refused; Miller-Rabin equals trial division below 3,000 and rejects 8 Carmichael numbers; baby-step giant-step recovered all ' + found + ' secrets in 24-, 32- and 40-bit safe-prime groups, in ' + steps.join(', ') + ' steps';
};
