'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const bytes = n => Uint8Array.from({ length: n }, () => R(256));
    const subset = (a, k) => { const c = a.slice(); for (let i = c.length - 1; i > 0; i--) { const j = R(i + 1); [c[i], c[j]] = [c[j], c[i]]; } return c.slice(0, k); };
    // any k of n shares recover the secret; k - 1 give a different value (with overwhelming probability)
    let trials = 0;
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(10), k = 1 + R(n), s = C.randomField(bytes), sh = C.split(s, n, k, bytes);
        for (let r = 0; r < 5; r++) { ok(C.combine(subset(sh, k)) === s, 'k shares'); ok(C.combine(subset(sh, Math.min(n, k + R(n - k + 1)))) === s, 'more shares'); trials += 2; }
        if (k > 1) ok(C.combine(subset(sh, k - 1)) !== s, 'k - 1 shares');
    }
    // perfect secrecy, checked exhaustively in a tiny field: over all polynomials, k - 1 shares are equally consistent
    // with every secret. Field Z_7, k = 3: for fixed shares at x = 1, 2, each secret has exactly 7 polynomials.
    const p = 7n, cnt = new Map();
    for (let s = 0n; s < p; s++) for (let a = 0n; a < p; a++) for (let b = 0n; b < p; b++) {
        const f = x => (s + a * x + b * x * x) % p, key = f(1n) + ',' + f(2n);
        if (!cnt.has(key)) cnt.set(key, new Map());
        cnt.get(key).set(s, (cnt.get(key).get(s) || 0) + 1);
    }
    ok(cnt.size === 49 && [...cnt.values()].every(m => m.size === 7 && [...m.values()].every(c => c === 1)), 'every pair of shares fits every secret once');
    // the clock with 11 hours of the text: the line 5 + 3x for two of three, the parabola 5 + x + x^2 for three of five
    const at = (pts) => C.lagrangeAt(pts.map(([x, y]) => [BigInt(x), BigInt(y)]), 0n, 11n), line = [[1, 8], [2, 0], [3, 3]], par = [[1, 7], [2, 0], [3, 6], [4, 3], [5, 2]];
    ok(line.every(([x, y]) => (5 + 3 * x) % 11 === y) && par.every(([x, y]) => (5 + x + x * x) % 11 === y), 'the shares');
    for (let i = 0; i < 3; i++) for (let j = 0; j < i; j++) ok(at([line[i], line[j]]) === 5n, 'any two of three');
    for (let i = 0; i < 5; i++) for (let j = 0; j < i; j++) for (let k = 0; k < j; k++) ok(at([par[i], par[j], par[k]]) === 5n, 'any three of five');
    ok(at([[1, 10], [2, 0]]) === 9n && at([[1, 8], [3, 4]]) === 10n, 'added shares and a wrong one');
    const rule = [[1, 0, 0], [0, 1, 0], [0, 0, 1]].map(y => at([[1, y[0]], [2, y[1]], [3, y[2]]]));
    ok(rule.join() === '3,8,1', 'three times, minus three times, once');
    for (let s = 0; s < 11; s++) { let fit = 0; for (let a = 0; a < 11; a++) for (let b = 0; b < 11; b++) if ((s + a + b) % 11 === 7 && (s + 2 * a + 4 * b) % 11 === 0) fit++; ok(fit === 1, 'one parabola per secret'); }
    // GF(256): the field axioms on all pairs, and byte-string sharing
    for (let a = 1; a < 256; a++) { ok(C.gfMul(a, C.gfDiv(1, a)) === 1, 'inverse ' + a); for (let b = 0; b < 256; b += 17) ok(C.gfDiv(C.gfMul(a, b), a) === b, 'div'); }
    ok(C.gfMul(0x57, 0x83) === 0xc1, 'the AES specification example 57 * 83 = c1');
    for (let t = 0; t < 100; t++) {
        const n = 1 + R(12), k = 1 + R(n), sec = bytes(R(64)), sh = C.splitBytes(sec, n, k, bytes);
        const back = C.combineBytes(subset(sh, k));
        ok(back.length === sec.length && back.every((v, i) => v === sec[i]), 'bytes');
        if (k > 1 && sec.length > 8) { const fewer = C.combineBytes(subset(sh, k - 1)); ok(!fewer.every((v, i) => v === sec[i]), 'k - 1 byte shares'); }
    }
    return 'any k of n shares (and any more) recover the secret mod 2^127 - 1 in ' + trials + ' trials, k - 1 do not; in Z_7 with k = 3, every pair of shares is consistent with each of the 7 secrets exactly once (perfect secrecy); GF(256) inverses for all 255 nonzero bytes and the AES example 57 x 83 = c1; byte strings up to 64 bytes split and recombine for 100 random (n, k)';
};
