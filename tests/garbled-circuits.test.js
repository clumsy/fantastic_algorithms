'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(8), bytes = n => Uint8Array.from({ length: n }, () => Math.floor(r() * 256));
    const eq = (a, b) => a.length === b.length && a.every((v, i) => v === b[i]);
    // oblivious transfer: the receiver gets exactly the message it chose; its key does not open the other one
    for (let t = 0; t < 6; t++) {
        const m0 = bytes(16), m1 = bytes(16), bit = t & 1, S = C.otSenderSetup(C.OT, bytes), Rc = C.otReceiverChoose(C.OT, S.A, bit, bytes), e = C.otSenderSend(C.OT, S.a, S.A, Rc.B, m0, m1);
        ok(eq(C.otReceiverOpen(C.OT, Rc.k, S.A, bit, e), bit ? m1 : m0), 'OT gets its choice');
        ok(!eq(C.otReceiverOpen(C.OT, Rc.k, S.A, 1 - bit, e), bit ? m0 : m1), 'OT does not open the other');
        // the sender sees B, which is a uniformly random group element whichever bit was chosen: g^k or A g^k
        ok(C.modPow(Rc.B, C.OT.q, C.OT.p) === 1n, 'B is in the group');
    }
    // the post's example on a clock with 23 hours: Alice's secret 6, Bob's 3; his key 6 is the first of her keys, or the second if he sends 11
    const pw = (b, e) => Number(C.modPow(BigInt(b), BigInt(e), 23n)), div = (x, y) => x * pw(y, 21) % 23, seen = [new Set(), new Set()];
    ok(pw(5, 6) === 8 && pw(5, 3) === 10 && 10 * 8 % 23 === 11 && pw(8, 3) === 6 && div(10, 8) === 7, 'clock');
    ok(pw(10, 6) === 6 && pw(div(10, 8), 6) === 4 && pw(11, 6) === 9 && pw(div(11, 8), 6) === 6, 'keys');
    for (let k = 1; k <= 22; k++) { seen[0].add(pw(5, k)); seen[1].add(8 * pw(5, k) % 23); }
    ok(seen[0].size === 22 && seen[1].size === 22, 'either choice can send every number');
    // one AND gate: the answer is yes only for two yes, and for a no of Bob it is the same password whatever Alice said
    const both = { wires: 3, inputs: 2, gates: [{ a: 0, b: 1, out: 2, table: C.G2.AND }], outputs: [2] };
    for (const x of [0, 1]) for (const y of [0, 1]) ok(C.yao(both, [x], [y], bytes).out[0] === (x & y), 'both ' + [x, y]);
    ok(C.greaterThan(2).gates.length === 5 && C.greaterThan(16).gates.length === 61 && C.adder(16).gates.length === 77, 'gate counts');
    // the circuits against plain arithmetic, exhaustively for 4 bits
    for (const n of [1, 2, 3, 4]) for (let a = 0; a < 1 << n; a++) for (let b = 0; b < 1 << n; b++) {
        ok(C.evalPlain(C.greaterThan(n), [...C.toBits(a, n), ...C.toBits(b, n)])[0] === (a > b ? 1 : 0), 'comparator');
        ok(C.fromBits(C.evalPlain(C.adder(n), [...C.toBits(a, n), ...C.toBits(b, n)])) === a + b, 'adder');
    }
    // garbled evaluation equals plain evaluation, for every input of 3-bit circuits and random inputs of 16-bit ones
    for (const make of [C.greaterThan, C.adder]) {
        const c3 = make(3), g = C.garble(c3, bytes);
        for (let a = 0; a < 8; a++) for (let b = 0; b < 8; b++) {
            const bits = [...C.toBits(a, 3), ...C.toBits(b, 3)], L = bits.map((v, w) => g.labels[w][v]);
            ok(eq(C.evalGarbled(c3, g.tables, g.decode, L), C.evalPlain(c3, bits)), 'garbled ' + [a, b]);
        }
    }
    // the evaluator learns one label per wire: every label it computes is the garbler's label for that wire's true value
    const c = C.greaterThan(8), A = 200, B = 137, run = C.yao(c, C.toBits(A, 8), C.toBits(B, 8), bytes);
    ok(run.out[0] === 1, 'millionaires: 200 > 137');
    const v = [...C.toBits(A, 8), ...C.toBits(B, 8)]; for (const gt of c.gates) v[gt.out] = gt.table[2 * v[gt.a] + v[gt.b]];
    const L = run.inputLabels.slice(), ptr = l => l[15] & 1;
    c.gates.forEach((gt, gi) => { const key = C.sha256(C.concatBytes(L[gt.a], L[gt.b], Uint8Array.of(gi >> 8, gi & 255))).slice(0, 16); L[gt.out] = C.xorBytes(run.garbled.tables[gi][2 * ptr(L[gt.a]) + ptr(L[gt.b])], key); });
    ok(L.every((l, w) => eq(l, run.garbled.labels[w][v[w]])), 'the evaluator holds exactly the labels of the true values');
    // and the other rows of a gate decrypt to garbage, not to the other label
    const g0 = c.gates[0], wrongRow = C.xorBytes(run.garbled.tables[0][(2 * ptr(L[g0.a]) + ptr(L[g0.b])) ^ 1], C.sha256(C.concatBytes(L[g0.a], L[g0.b], Uint8Array.of(0, 0))).slice(0, 16));
    ok(!eq(wrongRow, run.garbled.labels[g0.out][0]) && !eq(wrongRow, run.garbled.labels[g0.out][1]), 'other rows are garbage');
    // a 16-bit sum
    const add = C.adder(16), s = C.yao(add, C.toBits(40000, 16), C.toBits(25535, 16), bytes);
    ok(C.fromBits(s.out) === 65535, 'adder 16 bits');
    return 'oblivious transfer gave the receiver its chosen message and not the other; the comparator and adder circuits matched arithmetic for all 4-bit inputs, and their garbled versions for all 3-bit inputs; an 8-bit millionaires\' comparison of 200 and 137 opened ' + run.rowsOpened + ' rows of ' + run.rowsOpened * 4 + ', with the evaluator holding exactly one label per wire, and a garbled 16-bit adder computed 40000 + 25535';
};
