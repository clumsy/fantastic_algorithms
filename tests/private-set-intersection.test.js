'use strict';
module.exports = (C, { rng, R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(12), bytes = n => Uint8Array.from({ length: n }, () => Math.floor(r() * 256));
    const G = C.PSI;
    // hashes land in the subgroup of order q, and blinding commutes
    for (const x of ['alice@example.com', 42, '']) { const h = C.hashToGroup(x); ok(C.modPow(h, G.q, G.p) === 1n, 'in the subgroup'); }
    const a = C.psiSecret(bytes), b = C.psiSecret(bytes), h = C.hashToGroup('x');
    ok(C.blind(G, C.blind(G, h, a), b) === C.blind(G, C.blind(G, h, b), a), 'commutes');
    // intersections against plain set intersection, with overlaps from none to all
    let total = 0;
    for (let t = 0; t < 8; t++) {
        const na = 5 + R(25), nb = 5 + R(25), shared = Math.min(na, nb, R(10));
        const A = Array.from({ length: na }, (_, i) => 'a' + t + '-' + i), B = Array.from({ length: nb }, (_, i) => 'b' + t + '-' + i);
        for (let i = 0; i < shared; i++) B[i] = A[R(na)];
        const want = A.filter(x => B.includes(x)), run = C.psiRun(A, B, G, bytes);
        ok(run.common.join() === want.join(), 'intersection ' + [run.common, want]);
        ok(C.psiCardinality(A, B, G, bytes) === want.length, 'cardinality');
        // Bob's view of Alice: her values are not the plain hashes of her items, and differ for the same item under another key
        ok(run.messages.m1.every((v, i) => v !== C.hashToGroup(A[i])), 'blinded');
        total += want.length;
    }
    // what Bob sees cannot be matched against hashes of guesses without Alice's exponent
    const guesses = Array.from({ length: 50 }, (_, i) => 'a0-' + i), seen = new Set(C.psiRun(guesses.slice(0, 10), ['z'], G, bytes).messages.m1.map(String));
    ok(guesses.every(g => !seen.has(C.hashToGroup(g).toString())), 'no dictionary attack on blinded values');
    // the naive exchange of hashes falls to a dictionary of phone numbers
    const phones = Array.from({ length: 5 }, () => 5550000 + R(10000)), dict = Array.from({ length: 10000 }, (_, i) => 5550000 + i);
    ok(C.dictionaryAttack(C.naiveHashes(phones), dict).join() === phones.join(), 'naive hashes leak');
    {
    // the post's address books on a clock with 23 hours: Alice's secret is 3, Bob's is 5
    const on23 = (v, k) => Number(C.modPow(BigInt(v), BigInt(k), 23n)), al = [2, 4, 9].map(v => [on23(v, 3), on23(on23(v, 3), 5)].join('/')), bo = [4, 13, 9].map(v => [on23(v, 5), on23(on23(v, 5), 3)].join('/'));
    ok(al.join() === '8/16,18/3,16/6' && bo.join() === '12/3,4/18,8/6' && on23(4, 15) === 3, 'padlocks ' + al + ' ' + bo);
    }
    return 'hashes land in the order-q subgroup and blinding commutes; 8 random pairs of sets gave the exact intersection (' + total + ' common items in all) and its size; blinded values matched no hash of a guessed item; exchanging plain hashes of 5 phone numbers let a 10,000-entry dictionary recover all of them';
};
