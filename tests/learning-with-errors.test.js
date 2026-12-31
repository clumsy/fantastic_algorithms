'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's prices 3 and 5 on a clock of 97: three bills, a locked 3, a locked 1 and 2 added, and the wrong prices
    const s2 = [3, 5], bills = [[12, 40, 1], [7, 61, -2], [55, 9, 1]].map(([x, y, e]) => ({ a: [x, y], b: C.mod(3 * x + 5 * y + e, 97) })), T = { q: 97, t: 4, delta: 24, n: 2 };
    ok(bills.map(c => c.b).join() === '43,33,17', 'bills');
    const plus = (c, m) => ({ a: c.a, b: C.mod(c.b + 24 * m, 97) }), three = plus(C.lweAdd(T, bills[0], bills[2]), 3);
    ok(three.a.join() === '67,49' && three.b === 35 && C.lwePhase(T, s2, three) === 74 && C.lweDecrypt(T, s2, three) === 3, 'a locked 3');
    const sum12 = C.lweAdd(T, plus(bills[0], 1), plus(bills[2], 2)); ok(sum12.a.join() === '67,49' && sum12.b === 35, '1 + 2 locked');
    const prices = [[43, 33], [42, 35]].map(([x, y]) => { const w = []; for (let p = 0; p < 97; p++) for (let r = 0; r < 97; r++) if (C.mod(12 * p + 40 * r, 97) === x && C.mod(7 * p + 61 * r, 97) === y) w.push(p + ' ' + r); return w.join(); });
    ok(prices.join() === '34 3,3 5', 'prices from the published and the true totals ' + prices);
    ok(C.additionBudget(C.lweParams()) > 290000 && C.additionBudget(C.lweParams()) < 320000 && Math.ceil(257 * 26 / 8) === 836, 'room and size');
    const rnd = C.seeded(11), P = C.lweParams(), { s, pub } = C.lweKeygen(P, rnd);
    // round trips, and the fresh error's spread, sum x_j e_j over the key's own errors e_j
    const fresh = [];
    for (let k = 0; k < 400; k++) {
        const m = Math.floor(rnd() * P.t), c = C.lweEncrypt(P, pub, m, rnd);
        ok(C.lweDecrypt(P, s, c) === m, 'round trip ' + m);
        fresh.push(C.lweNoise(P, s, c, m));
    }
    const sd = Math.sqrt(fresh.reduce((a, e) => a + e * e, 0) / fresh.length), want = Math.sqrt(2 / 3 * pub.b.reduce((acc, b, j) => { const e = C.mod(b - C.dotMod(pub.A[j], s, P.q), P.q); const f = e > P.q / 2 ? e - P.q : e; return acc + f * f; }, 0));
    ok(Math.abs(sd / want - 1) < 0.12, 'fresh noise ' + [sd, want]);
    // additions: plaintexts add modulo t and the noise grows like sqrt(k)
    let sum = C.lweEncrypt(P, pub, 0, rnd), total = 0, k = 0;
    const budget = C.additionBudget(P), checks = [];
    for (; k < Math.min(budget, 3000); k++) {
        const m = Math.floor(rnd() * P.t), c = C.lweEncrypt(P, pub, m, rnd);
        sum = C.lweAdd(P, sum, c); total = (total + m) % P.t;
        if ((k & (k + 1)) === 0) ok(C.lweDecrypt(P, s, sum) === total, 'sum of ' + (k + 1));
    }
    ok(C.lweDecrypt(P, s, sum) === total, 'within the budget');
    // the noise of a sum of k grows like sqrt(k): root mean square over 12 independent sums for k = 1, 16, 256
    for (const kk of [1, 16, 256]) {
        let sq = 0;
        for (let r = 0; r < 12; r++) { let c = C.lweEncrypt(P, pub, 0, rnd); for (let i = 1; i < kk; i++) c = C.lweAdd(P, c, C.lweEncrypt(P, pub, 0, rnd)); sq += C.lweNoise(P, s, c, 0) ** 2; }
        checks.push([kk, Math.sqrt(sq / 12)]);
    }
    ok(checks[1][1] / checks[0][1] > 2.5 && checks[1][1] / checks[0][1] < 6 && checks[2][1] / checks[1][1] > 2.5 && checks[2][1] / checks[1][1] < 6, 'sqrt growth ' + checks);
    // scaling by a constant and adding a known constant
    for (let r = 0; r < 100; r++) {
        const m = Math.floor(rnd() * P.t), kk = Math.floor(rnd() * 20) - 10, c = C.lweEncrypt(P, pub, m, rnd);
        ok(C.lweDecrypt(P, s, C.lweScale(P, c, kk)) === (((m * kk) % P.t) + P.t) % P.t, 'scale');
        ok(C.lweDecrypt(P, s, C.lweAddPlain(P, c, kk)) === (((m + kk) % P.t) + P.t) % P.t, 'add constant');
    }
    // past the budget: scaling one ciphertext by a large factor pushes its error past delta / 2 and decryption fails
    const c1 = C.lweEncrypt(P, pub, 1, rnd); let failAt = 0;
    for (let f = 1; f < 1 << 20; f *= 2) { const cs = C.lweScale(P, c1, f * P.t + 1); if (C.lweDecrypt(P, s, cs) !== 1) { failAt = f; break; } }
    ok(failAt > 0, 'noise overflow is reached');
    // the share of ciphertexts that decrypt wrongly after scaling by 1,001 and 5,001, as the post quotes
    const broken = [1001, 5001].map(f => { let bad = 0; for (let i = 0; i < 300; i++) { const m = 1 + Math.floor(rnd() * 9); if (C.lweDecrypt(P, s, C.lweScale(P, C.lweEncrypt(P, pub, m, rnd), f)) !== (m * f) % P.t) bad++; } return bad / 300; });
    ok(broken[0] < 0.05 && broken[1] > 0.55 && broken[1] < 0.85, 'scaling failures ' + broken);
    // a small public tally, and secrecy in the weak sense the demo can show: ciphertexts of 0 and 1 have the same
    // distribution of b (uniform-looking), measured by the mean of b / q
    const means = [0, 1].map(m => { let x = 0; for (let r = 0; r < 300; r++) x += C.lweEncrypt(P, pub, m, rnd).b / P.q; return x / 300; });
    ok(means.every(v => Math.abs(v - 0.5) < 0.06), 'b looks uniform ' + means);
    // without errors, n samples reveal the secret by Gaussian elimination modulo a prime
    const qp = 65521, n = 24, sec = Array.from({ length: n }, () => Math.floor(rnd() * qp));
    const samples = Array.from({ length: n + 4 }, () => { const a = Array.from({ length: n }, () => Math.floor(rnd() * qp)); return [a, C.dotMod(a, sec, qp)]; });
    const found = C.solveWithoutErrors(samples, n, qp);
    ok(found && found.every((v, i) => v === sec[i]), 'no errors: solved');
    const noisy = samples.map(([a, b]) => [a, C.mod(b + Math.round(rnd() * 4 - 2), qp)]), wrong = C.solveWithoutErrors(noisy, n, qp);
    ok(!wrong || wrong.some((v, i) => v !== sec[i]), 'errors defeat elimination');
    return '400 encryptions with n = 256, q = 2^26, t = 256 decrypted correctly, with fresh noise of standard deviation ' + sd.toFixed(0) + ' against ' + want.toFixed(0) + ' predicted; sums of up to ' + k + ' ciphertexts decrypted correctly (the budget is about ' + budget.toLocaleString('en-US') + '), and the noise of a sum of 1, 16 and 256 had root mean square ' + checks.map(([, e]) => e.toFixed(0)).join(', ') + ' against delta / 2 = ' + P.delta / 2 + '; scaling by 1,001 and 5,001 broke ' + broken.map(w => Math.round(100 * w) + '%').join(' and ') + ' of decryptions; without errors, Gaussian elimination recovered a 24-entry secret, and errors of ±2 defeated it';
};
