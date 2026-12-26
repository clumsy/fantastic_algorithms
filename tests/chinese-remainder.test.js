'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const gcd = (a, b) => b ? gcd(b, a % b) : a;
    // random pairwise coprime moduli: the reconstruction agrees with brute force search
    for (let t = 0; t < 2000; t++) {
        const ms = [];
        while (ms.length < 1 + R(4)) { const m = 2 + R(40); if (ms.every(x => gcd(x, m) === 1)) ms.push(m); }
        const M = ms.reduce((p, m) => p * m, 1), x = R(M), rs = ms.map(m => x % m);
        const g = C.crtGauss(rs, ms), h = C.garner(rs, ms);
        ok(g.x === BigInt(x) && h.x === BigInt(x) && g.M === BigInt(M), 'reconstruct ' + x + ' from ' + rs + ' mod ' + ms);
        ok(h.digits.every((d, i) => d >= 0 && d < ms[i]), 'mixed-radix digits');
    }
    // the map x -> residues is a bijection on [0, M)
    const ms = [4, 9, 5, 7], M = 1260, seen = new Set();
    for (let x = 0; x < M; x++) seen.add(ms.map(m => x % m).join(','));
    ok(seen.size === M, 'bijection');
    ok(C.garner([2, 3, 2], [3, 5, 7]).x === 23n, "Sunzi's puzzle");
    // the text's walk: the digits count the start and the steps of size 1, m1, m1 m2, ...
    ok(C.garner([2, 3, 2], [3, 5, 7]).digits.join() === '2,2,1', 'the digits of 23');
    for (let t = 0; t < 300; t++) {
        const ms = [3, 5, 7, 11].slice(0, 2 + R(3)), rs = ms.map(m => R(m)), steps = [];
        let x = 0, size = 1;
        ms.forEach((m, i) => { let n = 0; while (x % m !== rs[i]) { x += size; n++; } steps.push(n); size *= m; });
        const g = C.garner(rs, ms);
        ok(g.x === BigInt(x) && g.digits.join() === steps.join(), 'steps ' + steps + ' to ' + x);
    }
    ok(C.rnsMultiply(23n, 4n, [3, 5, 7]).rc.join() === '2,2,1' && C.rnsMultiply(23n, 4n, [3, 5, 7]).x === 92n, '23 times 4 by remainders');
    ok([[70, 3], [21, 5], [15, 7]].every(([e, m]) => [3, 5, 7].every(n => e % n === (n === m ? 1 : 0))), 'the weights 70, 21 and 15');
    ok(C.crt([2, 4], [4, 6]).join() === '10,12' && C.crt([2, 3], [4, 6]) === null, 'moduli 4 and 6');
    // big products from residues modulo primes below 2^26
    const P = C.primesBelow(1 << 26, 12), Mbig = P.reduce((p, m) => p * BigInt(m), 1n);
    ok(P.length === 12 && P.every(p => p < 2 ** 26), 'primes');
    for (let t = 0; t < 300; t++) {
        const dig = n => BigInt('1' + Array.from({ length: n }, () => R(10)).join(''));
        const a = dig(1 + R(40)), b = dig(1 + R(40));
        if (a * b >= Mbig) continue;
        ok(C.rnsMultiply(a, b, P).x === a * b, 'rns product');
    }
    let threw = false; try { C.garner([1, 1], [4, 6]); } catch (e) { threw = true; }
    ok(threw, 'non-coprime moduli are rejected');
    const g = (a, b) => { a = a < 0n ? -a : a; b = b < 0n ? -b : b; while (b) [a, b] = [b, a % b]; return a; };
    // any moduli: the general solver against brute force, including contradictions
    for (let t = 0; t < 1000; t++) {
        const k = 1 + R(4), ms = Array.from({ length: k }, () => BigInt(1 + R(30))), rs = ms.map(m => BigInt(R(Number(m))));
        const res = C.crt(rs, ms), L = ms.reduce((a, b) => a / g(a, b) * b);
        let brute = null; for (let x = 0n; x < L; x++) if (ms.every((m, i) => x % m === rs[i])) { brute = x; break; }
        ok(brute === null ? res === null : res && res[0] === brute && res[1] === L, 'crt ' + rs + ' mod ' + ms);
    }
    return 'Gauss and Garner reconstruct 2000 random numbers from coprime residues; the general solver matches brute force on 1000 systems with any moduli; 12 primes below 2^26 multiply numbers of up to ' + (Mbig.toString().length - 1) + ' digits exactly';
};
