'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const seed = C.utf8('test seed'), m1 = C.utf8('pay bob 5'), m2 = C.utf8('pay bob 500');
    // Lamport: verifies, rejects another message, a changed secret, and a key from another seed
    const k = C.lamportKey(seed, 0), s1 = C.lamportSign(k.sk, m1);
    ok(C.lamportVerify(k.pk, m1, s1) && !C.lamportVerify(k.pk, m2, s1), 'Lamport');
    const bad = s1.map(x => Uint8Array.from(x)); bad[R(256)][R(32)] ^= 1;
    ok(!C.lamportVerify(k.pk, m1, bad) && !C.lamportVerify(C.lamportKey(C.utf8('other'), 0).pk, m1, s1), 'tampered');
    ok(s1.length * 32 === 8192 && k.pk.length * 32 === 16384, 'sizes');
    // Merkle signature scheme: 16 one-time keys under one 32-byte root
    const st = C.merkleKeygen(seed, 4), root = st.root, sigs = [];
    for (let t = 0; t < 16; t++) { const m = C.utf8('message ' + t), s = C.merkleSign(st, m); sigs.push([m, s]); ok(C.merkleVerify(root, 16, m, s), 'MSS ' + t); }
    ok(C.merkleSign(st, m1) === null, 'keys run out');
    for (const [m, s] of sigs) {
        ok(!C.merkleVerify(root, 16, m2, s), 'other message');
        const wrongJ = { ...s, j: (s.j + 1) % 16 }; ok(!C.merkleVerify(root, 16, m, wrongJ), 'wrong index');
        const other = C.merkleKeygen(C.utf8('mallory'), 4), forged = C.merkleSign(other, m); ok(!C.merkleVerify(root, 16, m, forged), 'a key outside the tree');
    }
    // reuse: one signature never lets a forger sign a fresh random message; 6 signatures with one key usually do
    const once = C.forgeFromReuse([s1], [m1], 2000, t => C.utf8('forged ' + t));
    ok(once.msg === null && once.known === 256, 'one signature reveals exactly half');
    const many = [], msgs = []; for (let t = 0; t < 6; t++) { const m = C.utf8('reused ' + t); msgs.push(m); many.push(C.lamportSign(k.sk, m)); }
    const f = C.forgeFromReuse(many, msgs, 2000, t => C.utf8('forged ' + t));
    ok(f.msg && C.lamportVerify(k.pk, f.msg, f.sig), 'forgery after reuse');
    {
    // the post's three bits with the toy lock, and how likely a forgery is after 2, 4, 6 and 8 letters
    const lock = x => x * x % 1000, sec = [[17, 42], [58, 23], [91, 36]], show = w => [...w].map((b, i) => sec[i][+b]).join();
    ok(sec.map(p => p.map(lock).join()).join(' ') === '289,764 364,529 281,296' && show('101') === '42,58,36' && show('110') === '42,23,91', 'three bits');
    const odds = k => 1 / (1 - 2 ** -k) ** 256; ok(Math.round(odds(6)) === 56 && Math.round(odds(8)) === 3 && Math.round(odds(4) / 1e6) === 15 && Math.round(Math.log10(odds(2))) === 32, 'odds ' + [2, 4, 6, 8].map(odds));
    }
    return 'Lamport signatures (8 KiB, public key 16 KiB) verify and reject another message, a changed secret and another key; the Merkle scheme signs 16 messages under one 32-byte root, then refuses, and rejects another message, a wrong index and a key outside the tree; one signature reveals exactly 256 of the 512 secrets and no forgery in 2,000 tries, but after 6 signatures with the same key, ' + f.known + ' secrets are known and a forgery was found on try ' + f.tries;
};
