'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(77), bytes = n => Uint8Array.from({ length: n }, () => Math.floor(r() * 256));
    // tiny keys, exhaustively: (m, r) -> (1 + n)^m r^n mod n^2 is a bijection from Z_n x Z_n* onto Z_{n^2}*,
    // so every ciphertext decrypts to exactly one m, and decryption inverts encryption for every m and r
    for (const [p, q] of [[5n, 7n], [11n, 13n], [17n, 23n]]) {
        const n = p * q, n2 = n * n, lambda = (p - 1n) * (q - 1n) / C.gcd(p - 1n, q - 1n), pub = { n, n2 }, priv = { lambda, mu: C.egcdInv(lambda, n), p, q };
        const seen = new Set();
        for (let m = 0n; m < n; m++) for (let rr = 1n; rr < n; rr++) {
            if (C.gcd(rr, n) !== 1n) continue;
            const c = C.modPow(1n + n, m, n2) * C.modPow(rr, n, n2) % n2;
            ok(!seen.has(c), 'bijection'); seen.add(c);
            ok(C.decrypt(pub, priv, c) === m, 'decrypt ' + [p, q, m, rr]);
        }
        ok(seen.size === Number(n * (p - 1n) * (q - 1n)), 'onto the units');
    }
    // the post's example: the key 15, Ann's 3 with the random number 2 and Bob's 4 with 7, on a clock with 225 hours
    const tiny = { n: 15n, n2: 225n }, key = { lambda: 4n, mu: 4n }, pw = (b, e) => C.modPow(b, e, 225n);
    ok(pw(2n, 15n) === 143n && pw(7n, 15n) === 118n && 46n * 61n % 225n === 106n && 143n * 118n % 225n === 224n, 'written numbers and masks');
    ok(46n * 143n % 225n === 53n && 61n * 118n % 225n === 223n && 53n * 223n % 225n === 119n && 106n * 224n % 225n === 119n, 'what is sent');
    ok(pw(143n, 4n) === 1n && pw(118n, 4n) === 1n && pw(119n, 4n) === 196n && C.decrypt(tiny, key, 119n) === 7n, 'opened');
    ok(pw(53n, 2n) === 109n && C.decrypt(tiny, key, 109n) === 6n, 'twice');
    const units = [1n, 2n, 4n, 7n, 8n, 11n, 13n, 14n];
    ok(units.map(u => 46n * pw(u, 15n) % 225n).join() === '46,53,154,28,197,71,172,179', 'all the ways to lock 3');
    for (let u = 1n; u < 225n; u++) if (C.gcd(u, 15n) === 1n) ok(pw(u, 60n) === 1n, 'back at 1 after 60 steps');
    // real-sized keys
    const t0 = Date.now(), { pub, priv } = C.paillierKeygen(1024, bytes), tk = Date.now() - t0;
    ok(pub.n.toString(2).length === 1024, 'key length');
    const rand = () => BigInt(Math.floor(r() * 2 ** 40)) - (1n << 39n);
    let ops = 0;
    for (let t = 0; t < 20; t++) {
        const a = rand(), b = rand(), k = rand(), ca = C.encrypt(pub, a, bytes), cb = C.encrypt(pub, b, bytes);
        ok(C.decryptSigned(pub, priv, ca) === a, 'round trip');
        ok(C.encrypt(pub, a, bytes) !== ca, 'probabilistic: two encryptions of the same value differ');
        ok(C.decryptSigned(pub, priv, C.addCipher(pub, ca, cb)) === a + b, 'E(a) E(b) = E(a + b)');
        ok(C.decryptSigned(pub, priv, C.addPlain(pub, ca, k)) === a + k, 'add a constant');
        ok(C.decryptSigned(pub, priv, C.mulPlain(pub, ca, k)) === a * k, 'E(a)^k = E(k a)');
        ok(C.decryptSigned(pub, priv, C.negate(pub, ca)) === -a, 'negate');
        const cr = C.rerandomize(pub, ca, bytes);
        ok(cr !== ca && C.decryptSigned(pub, priv, cr) === a, 'rerandomize');
        ops += 6;
    }
    // sums wrap around modulo n, which is the only limit on what can be added
    const big = C.encrypt(pub, pub.n - 1n, bytes);
    ok(C.decrypt(pub, priv, C.addPlain(pub, big, 2n)) === 1n, 'wraps modulo n');
    // a vote of 101 voters, and a private dot product
    const votes = Array.from({ length: 101 }, () => r() < 0.6 ? 1n : 0n), enc = votes.map(v => C.encrypt(pub, v, bytes));
    ok(C.decrypt(pub, priv, C.tally(pub, enc)) === votes.reduce((a, b) => a + b, 0n), 'tally');
    const x = Array.from({ length: 20 }, () => BigInt(Math.floor(r() * 1000))), w = Array.from({ length: 20 }, () => Math.floor(r() * 200) - 100);
    const dot = x.reduce((s, v, i) => s + v * BigInt(w[i]), 0n);
    ok(C.decryptSigned(pub, priv, C.encryptedDotProduct(pub, x.map(v => C.encrypt(pub, v, bytes)), w)) === dot, 'dot product');
    return 'on tiny keys, encryption mapped every (m, r) to a distinct unit modulo n^2 and decryption inverted it; with a 1024-bit key (generated in ' + tk + ' ms), ' + ops + ' homomorphic additions, scalings, negations and rerandomizations decrypted correctly, a tally of 101 encrypted votes and an encrypted 20-term dot product came out exact';
};
