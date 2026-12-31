'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const gcd = (a, b) => { while (b) [a, b] = [b, a % b]; return a; };
    // union sizes and the Bonferroni bounds against the real union
    for (let t = 0; t < 1000; t++) {
        const k = 1 + R(7), sets = Array.from({ length: k }, () => [...new Set(Array.from({ length: R(15) }, () => R(25)))]);
        const real = new Set(sets.flat()).size;
        ok(C.unionSize(sets) === real, 'union');
        const b = C.bonferroni(sets);
        ok(b[k - 1] === real, 'all levels give the union');
        b.forEach((s, j) => ok(j % 2 === 0 ? s >= real : s <= real, 'Bonferroni ' + JSON.stringify([sets, b, real])));
    }
    // bounded stars and bars against counting every tuple
    for (let k = 0; k <= 5; k++) for (let u = 0; u <= 6; u++) for (let n = 0; n <= 20; n++) {
        let cnt = 0; const go = (i, left) => { if (i === k) { if (left === 0) cnt++; return; } for (let x = 0; x <= Math.min(u, left); x++) go(i + 1, left - x); }; go(0, n);
        ok(C.boundedCompositions(n, k, u) === BigInt(cnt), 'compositions ' + [n, k, u]);
    }
    ok(C.boundedCompositions(7, 3, 5) === 27n && C.boundedCompositions(7, 3) === 36n, 'three dice to 10');
    // derangements against brute force, and the nearest integer to n!/e
    const perms = n => { const out = []; const go = (a, used) => { if (a.length === n) { out.push(a.slice()); return; } for (let i = 0; i < n; i++) if (!used[i]) { used[i] = 1; a.push(i); go(a, used); a.pop(); used[i] = 0; } }; go([], []); return out; };
    for (let n = 0; n <= 8; n++) ok(C.derangements(n) === BigInt(perms(n).filter(p => p.every((v, i) => v !== i)).length), 'derangements ' + n);
    let f = 1; for (let n = 1; n <= 18; n++) { f *= n; ok(Number(C.derangements(n)) === Math.round(f / Math.E), 'n!/e ' + n); }
    // surjections against brute force over all k^n functions
    for (let n = 0; n <= 7; n++) for (let k = 0; k <= 5; k++) {
        let cnt = 0; const tot = k ** n;
        for (let x = 0; x < tot; x++) { let y = x, hit = 0; for (let i = 0; i < n; i++) { hit |= 1 << (y % k); y = Math.floor(y / k); } if (hit === (1 << k) - 1) cnt++; }
        if (n === 0) cnt = k === 0 ? 1 : 0;
        ok(C.surjections(n, k) === BigInt(cnt), 'surjections ' + n + ' ' + k);
    }
    // coprime counts against gcd
    for (let t = 0; t < 1500; t++) {
        const N = R(3000), m = 1 + R(100000);
        let c = 0; for (let x = 1; x <= N; x++) if (gcd(x, m) === 1) c++;
        ok(C.coprimeUpTo(N, m) === c, 'coprime ' + N + ' ' + m);
    }
    ok(C.coprimeUpTo(30030 * 1000, 30030) === 5760 * 1000, 'a whole number of periods of 30030 holds phi(30030) = 5760 each');
    // coprime pairs and the 6/pi^2 limit
    for (const N of [1, 2, 10, 57, 300]) { let c = 0; for (let a = 1; a <= N; a++) for (let b = 1; b <= N; b++) if (gcd(a, b) === 1) c++; ok(C.coprimePairs(N) === c, 'pairs ' + N); }
    const share = C.coprimePairs(1e6) / 1e12;
    ok(Math.abs(share - 6 / Math.PI ** 2) < 1e-5, 'six over pi squared ' + share);
    // chromatic numbers against brute force over all colourings
    let graphs = 0;
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(7), E = []; for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.45) E.push([u, v]);
        let best = n;
        for (let k = 1; k < n && best === n; k++) { const tot = k ** n; for (let x = 0; x < tot; x++) { const c = []; let y = x; for (let i = 0; i < n; i++) { c.push(y % k); y = Math.floor(y / k); } if (E.every(([u, v]) => c[u] !== c[v])) { best = k; break; } } }
        ok(C.chromaticNumber(n, E) === best, 'chromatic ' + JSON.stringify([n, E, best]));
        graphs++;
    }
    // the Petersen graph: 10 vertices, chromatic number 3; and an odd cycle on 19 vertices needs 3
    const pet = []; for (let i = 0; i < 5; i++) pet.push([i, (i + 1) % 5], [i, i + 5], [i + 5, (i + 2) % 5 + 5]);
    ok(C.chromaticNumber(10, pet) === 3, 'Petersen');
    const cyc = Array.from({ length: 19 }, (_, i) => [i, (i + 1) % 19]);
    const t0 = Date.now(); ok(C.chromaticNumber(19, cyc) === 3, 'odd cycle'); const ms = Date.now() - t0;
    {
    // the post's class, the numbers up to 100, the four coats and three dice
    const kids = [[], [], []]; let id = 0; for (const [n, ...g] of [[7, 0], [5, 1], [5, 2], [6, 0, 1], [3, 0, 2], [2, 1, 2], [2, 0, 1, 2]]) for (let i = 0; i < n; i++, id++) g.forEach(h => kids[h].push(id));
    ok(kids.map(k => k.length).join() === '18,15,12' && Number(C.unionSize(kids)) === 30, 'the class');
    ok(Number(C.coprimeUpTo(100, 30)) === 26 && Number(C.coprimeUpTo(30, 6)) === 10 && Number(C.derangements(4)) === 9 && Number(C.boundedCompositions(7, 3, 5)) === 27, 'the counts');
    }
    return 'union sizes and the alternating Bonferroni bounds matched 1,000 random families; derangements matched brute force to n = 8 and round(n!/e) to 18; surjections matched all k^n functions; coprime counts matched gcd on 1,500 cases; ' + 'coprime pairs up to 10^6 are a share ' + share.toFixed(7) + ' against 6/pi^2 = ' + (6 / Math.PI ** 2).toFixed(7) + '; chromatic numbers matched brute force on ' + graphs + ' graphs, Petersen is 3, and a 19-cycle took ' + ms + ' ms';
};
