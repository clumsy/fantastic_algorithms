'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(5), bytes = n => Uint8Array.from({ length: n }, () => Math.floor(r() * 256));
    const G = C.ZK;
    ok(C.modPow(G.g, G.q, G.p) === 1n && G.g !== 1n, 'g has order q');
    // SHA-256 against Node
    const nodeHash = s => require('crypto').createHash('sha256').update(s).digest('hex');
    for (const s of ['', 'abc', 'x'.repeat(200)]) ok(C.hex(C.sha256(C.utf8(s))) === nodeHash(s), 'sha256');
    const { x, y } = C.zkKeygen(G, bytes);
    // completeness: honest rounds always pass, for big and small challenge spaces
    for (let k = 0; k < 10; k++) { const { r: rr, t } = C.zkCommit(G, bytes), c = C.randBelow(G.q, bytes); ok(C.zkVerify(G, y, t, c, C.zkRespond(G, x, rr, c)), 'honest'); }
    // a small group where everything can be counted: p = 2 * 1019 + 1 = 2039, q = 1019, g = 4
    const S = { p: 2039n, q: 1019n, g: 4n }, sk = 777n, sy = C.modPow(4n, sk, 2039n);
    // zero knowledge, exactly: real transcripts with a uniform r and simulated ones give every (t, c, s) the same
    // number of times. Count both over all r (real) and all s (simulated), for each challenge c in {0, 1}
    const real = new Map(), sim = new Map();
    for (const c of [0n, 1n]) for (let v = 0n; v < S.q; v++) {
        const t = C.modPow(4n, v, 2039n), s = (v + c * sk) % S.q, kr = t + ',' + c + ',' + s; real.set(kr, (real.get(kr) || 0) + 1);
        const ts = C.modPow(4n, v, 2039n) * C.invMod(C.modPow(sy, c, 2039n), 2039n) % 2039n, ks = ts + ',' + c + ',' + v; sim.set(ks, (sim.get(ks) || 0) + 1);
    }
    ok(real.size === sim.size && [...real].every(([k, n]) => sim.get(k) === n), 'simulated transcripts have the real distribution');
    [...sim.keys()].forEach(k => { const [t, c, s] = k.split(',').map(BigInt); ok(C.zkVerify(S, sy, t, c, s), 'simulated transcripts verify'); });
    // soundness: answering two challenges reveals the key
    const { r: r1, t } = C.zkCommit(G, bytes), c1 = C.randBelow(G.q, bytes), c2 = C.randBelow(G.q, bytes);
    ok(C.zkExtract(G, c1, C.zkRespond(G, x, r1, c1), c2, C.zkRespond(G, x, r1, c2)) === x, 'extraction');
    // a cheater with one-bit challenges passes each round half the time, so 20 rounds almost never
    let passed = 0, all = 0;
    for (let trial = 0; trial < 300; trial++) { let k = 0; for (; k < 20; k++) if (!C.zkCheatRound(S, sy, 2n, BigInt(r() < 0.5 ? 1 : 0), bytes)) break; passed += k; if (k === 20) all++; }
    ok(Math.abs(passed / 300 - 1) < 0.3 && all === 0, 'cheating rounds ' + passed / 300);
    // signatures: verify, and fail on another message, another key or a changed signature
    const sig = C.schnorrSign(G, x, 'pay 10 to Bob', bytes);
    ok(C.schnorrVerify(G, y, 'pay 10 to Bob', sig), 'signature');
    ok(!C.schnorrVerify(G, y, 'pay 99 to Bob', sig) && !C.schnorrVerify(G, C.zkKeygen(G, bytes).y, 'pay 10 to Bob', sig) && !C.schnorrVerify(G, y, 'pay 10 to Bob', { t: sig.t, s: (sig.s + 1n) % G.q }), 'forgeries fail');
    // nonce reuse: two signatures with the same r give away x
    const fixed = n => { const rr = rng(99); return Uint8Array.from({ length: n }, () => Math.floor(rr() * 256)); };
    const a = C.schnorrSign(G, x, 'one', fixed), b = C.schnorrSign(G, x, 'two', fixed);
    ok(a.t === b.t && C.zkExtract(G, C.zkChallenge(G, a.t, y, 'one'), a.s, C.zkChallenge(G, b.t, y, 'two'), b.s) === x, 'nonce reuse leaks the key');
    {
    // the post's small numbers: secret 7 behind 8, thought of 5, question 3, answer 4; and what question 4 would give away
    const T = { p: 23n, q: 11n, g: 4n }, pw = k => C.modPow(4n, BigInt(k), 23n);
    ok([1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11].map(k => Number(pw(k))).join() === '4,16,18,3,12,2,8,9,13,6,1', 'the list');
    ok(C.zkRespond(T, 7n, 5n, 3n) === 4n && C.zkRespond(T, 7n, 5n, 4n) === 0n && C.zkVerify(T, 8n, 12n, 3n, 4n) && C.zkExtract(T, 3n, 4n, 4n, 0n) === 7n, 'three moves');
    }
    return 'honest proofs verify in the 2048-bit group; in a group of order 1,019, simulated transcripts made without the key have exactly the distribution of real ones; two answers to one commitment revealed the key; a cheater with 1-bit challenges lasted ' + (passed / 300).toFixed(2) + ' rounds on average and never 20; Fiat-Shamir signatures verified and rejected changed messages, keys and signatures; two signatures with a reused nonce gave away the key';
};
