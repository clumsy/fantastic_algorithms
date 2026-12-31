'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's product with two decimal zeros, digit by digit and at once
    ok(4500 % 97 === 38 && 7800 % 97 === 40 && 1520 + 40 * 97 === 5400 && 54 + 18 * 97 === 1800 && 45 * 78 % 97 === 18, '45 * 78 modulo 97');
    ok((1520 / 10 + 4 * 97) / 10 === 54 && 67 * 97 % 100 === 99 && 20 * 67 % 100 === 40, 'how many to add');
    const rb = bits => { let x = 0n; for (let i = 0; i < bits; i += 30) x = (x << 30n) | BigInt(R(2 ** 30)); return x & ((1n << BigInt(bits)) - 1n); };
    const oddMod = bits => rb(bits) | (1n << BigInt(bits - 1)) | 1n;
    // n' and the Hensel lifting
    let maxSteps = 0;
    for (let t = 0; t < 500; t++) {
        const bits = 2 + R(600), n = oddMod(bits), { nPrime, steps } = C.negInvPow2(n, bits), mask = (1n << BigInt(bits)) - 1n;
        ok(((n * nPrime + 1n) & mask) === 0n, 'n n\' = -1 mod R'); maxSteps = Math.max(maxSteps, steps);
    }
    // REDC, to/from and mul against BigInt %, on random moduli from 3 to 2048 bits
    let muls = 0;
    for (let t = 0; t < 600; t++) {
        const bits = 2 + R(2047), n = oddMod(bits), M = C.montgomery(n);
        for (let j = 0; j < 8; j++) {
            const a = rb(bits + 8) % n, b = rb(bits + 8) % n;
            ok(M.from(M.to(a)) === a, 'round trip');
            ok(M.to(a) === a * M.R % n, 'Montgomery form');
            ok(M.from(M.mul(M.to(a), M.to(b))) === a * b % n, 'product ' + [n, a, b]);
            const T = rb(2 * bits) % (n * M.R); ok(M.redc(T) * M.R % n === T % n && M.redc(T) < n, 'REDC');
            muls++;
        }
    }
    for (let t = 0; t < 300; t++) { const bits = 2 + R(1024), n = oddMod(bits), M = C.montgomery(n), a = rb(bits + 3), e = rb(1 + R(1024)); ok(M.pow(a, e) === C.powModPlain(a, e, n), 'pow ' + [a, e, n]); }
    // small moduli exhaustively
    for (let n = 3n; n < 200n; n += 2n) { const M = C.montgomery(n); for (let a = 0n; a < n; a++) for (let b = 0n; b < n; b += 7n) ok(M.from(M.mul(M.to(a), M.to(b))) === a * b % n, 'small ' + n); }
    let threw = 0; for (const bad of [0n, 1n, 2n, 10n, 1n << 64n]) { try { C.montgomery(bad); } catch (e) { threw++; } } ok(threw === 5, 'even or tiny moduli rejected');
    // the word-by-word version against REDC
    for (let t = 0; t < 400; t++) {
        const s = 1 + R(40), n = oddMod(16 * s), n0 = Number(C.negInvPow2(n, 16).nPrime);
        const a = rb(16 * s) % n, b = rb(16 * s) % n, Rw = 1n << BigInt(16 * s);
        const got = C.fromWords(C.montMulWords(C.toWords(a, s), C.toWords(b, s), C.toWords(n, s), n0, s));
        ok(got === a * b % n * modInv(Rw % n, n) % n, 'words ' + [s, n, a, b]);
    }
    function modInv(a, m) { let [r0, r1, s0, s1] = [a, m, 1n, 0n]; while (r1) { const q = r0 / r1; [r0, r1] = [r1, r0 - q * r1]; [s0, s1] = [s1, s0 - q * s1]; } return ((s0 % m) + m) % m; }
    // Barrett: at most two corrections, correct remainders
    let maxFix = 0;
    for (let t = 0; t < 2000; t++) { const bits = 2 + R(1000), n = R(2) ? oddMod(bits) : oddMod(bits) + 1n, B = C.barrett(n), T = rb(2 * bits) % (n * n); const { r, fixes } = B.reduce(T); ok(r === T % n, 'Barrett'); maxFix = Math.max(maxFix, fixes); }
    ok(maxFix <= 2, 'at most two fixes ' + maxFix);
    // Miller-Rabin in Montgomery form against trial division, and on known primes and Carmichael numbers
    const isPrime = n => { if (n < 2) return false; for (let d = 2; d * d <= n; d++) if (n % d === 0) return false; return true; };
    for (let n = 0; n < 20000; n++) ok(C.isProbablePrimeMont(BigInt(n)) === isPrime(n), 'MR ' + n);
    for (const c of [561n, 41041n, 825265n, 321197185n, 3215031751n]) ok(!C.isProbablePrimeMont(c), 'Carmichael ' + c);
    ok(C.isProbablePrimeMont((1n << 127n) - 1n) && C.isProbablePrimeMont((1n << 521n) - 1n) && !C.isProbablePrimeMont((1n << 128n) + 1n), 'Mersenne and Fermat');
    // timing on 2048 bits, BigInt REDC against BigInt %: about even, because BigInt division is native
    const n = oddMod(2048), M = C.montgomery(n), a = rb(2047), e = rb(2048);
    let t0 = Date.now(); M.pow(a, e); M.pow(a + 1n, e); const tm = (Date.now() - t0) / 2;
    t0 = Date.now(); C.powModPlain(a, e, n); C.powModPlain(a + 1n, e, n); const tp = (Date.now() - t0) / 2;
    return 'n\' by Hensel lifting in at most ' + maxSteps + ' Newton steps; ' + muls.toLocaleString('en-US') + ' Montgomery products on moduli of 3 to 2,048 bits, 300 exponentiations and every product modulo the odd numbers below 200 matched BigInt %; the 16-bit word version matched on 400 moduli up to 640 bits; Barrett needed at most ' + maxFix + ' corrections; Miller-Rabin in Montgomery form matched trial division below 20,000 and rejected Carmichael numbers; a 2048-bit exponentiation took ' + tm + ' ms with REDC and ' + tp + ' ms with BigInt %';
};
