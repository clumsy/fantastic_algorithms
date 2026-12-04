'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const gcd = (a, b) => b ? gcd(b, a % b) : a;
    // continued fractions and convergents rebuild the fraction
    for (let t = 0; t < 2000; t++) {
        const p = BigInt(R(5000) - 1000), q = BigInt(1 + R(3000)), cf = C.continuedFraction(p, q), cv = C.convergents(cf), [h, k] = cv[cv.length - 1];
        const g = BigInt(gcd(Math.abs(Number(p)), Number(q)));
        ok(h === p / g && k === q / g, 'last convergent ' + p + '/' + q);
        ok(cf.slice(1).every(a => a >= 1n), 'partial quotients');
        cv.forEach(([a, b], i) => { if (i) { const [c, d] = cv[i - 1]; const det = a * d - b * c; ok(det === 1n || det === -1n, 'neighbouring convergents differ by 1/(k k\')'); } });
    }
    // the Stern-Brocot path from the continued fraction matches the direct walk
    for (let t = 0; t < 1000; t++) {
        const q = 1 + R(400), p = 1 + R(800), g = gcd(p, q);
        const runs = C.sternBrocotPath(BigInt(p), BigInt(q)).map(([c, r]) => c.repeat(Number(r))).join('');
        ok(runs === C.sternBrocotWalk(BigInt(p / g), BigInt(q / g)).path, 'path ' + p + '/' + q);
    }
    // best approximations against brute force over denominators
    for (let t = 0; t < 500; t++) {
        const q = 1 + R(5000), p = R(3 * q), N = 1 + R(200);
        const [a, b] = C.bestApproximation(BigInt(p), BigInt(q), BigInt(N));
        let best = Infinity;
        for (let d = 1; d <= N; d++) { const n = Math.round(p * d / q); best = Math.min(best, Math.abs(n / d - p / q)); }
        ok(b <= BigInt(N) && Math.abs(Number(a) / Number(b) - p / q) <= best + 1e-15, 'best approximation of ' + p + '/' + q + ' with N = ' + N);
    }
    // pi from 50 digits: convergents 3, 22/7, 333/106, 355/113, 103993/33102
    const PI = 314159265358979323846264338327950288419716939937510n, TEN = 10n ** 50n;
    const cv = C.convergents(C.continuedFraction(PI, TEN)).slice(0, 5).map(([a, b]) => a + '/' + b).join(' ');
    ok(cv === '3/1 22/7 333/106 355/113 103993/33102', 'pi convergents ' + cv);
    // Farey: neighbours a/b, c/d satisfy bc - ad = 1, and the length is 1 + sum of phi(k)
    for (let n = 1; n <= 60; n++) {
        const F = C.farey(n), phi = k => { let c = 0; for (let i = 1; i <= k; i++) if (gcd(i, k) === 1) c++; return c; };
        ok(F.length === 1 + Array.from({ length: n }, (_, i) => phi(i + 1)).reduce((a, b) => a + b, 0), 'Farey length ' + n);
        ok(F.every((f, i) => !i || F[i - 1][1] * f[0] - F[i - 1][0] * f[1] === 1), 'Farey neighbours ' + n);
    }
    return 'continued fractions, Stern-Brocot paths and best approximations match brute force; pi: ' + cv + '; Farey sequences up to order 60 check out';
};
