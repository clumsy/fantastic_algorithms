'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const P = C.P, mul = C.mulMod;
    let count = 0;
    for (let t = 0; t < 120; t++) {
        const n = t % 11, N = 1 << n, f = Array.from({ length: N }, () => R(P)), g = Array.from({ length: N }, () => R(P));
        const Z = C.zeta(f.slice(), n);
        for (let S = 0; S < N; S += 1 + R(7)) { let x = 0; for (let T = S; ; T = (T - 1) & S) { x = (x + f[T]) % P; if (!T) break; } ok(Z[S] === x, 'zeta'); }
        ok(C.mobius(Z, n).every((x, S) => x === f[S]), 'mobius undoes zeta');
        const h = C.subsetConvolution(f, g, n), o = C.orConvolution(f, g, n);
        for (let S = 0; S < N; S += 1 + R(5)) {
            let x = 0; for (let T = S; ; T = (T - 1) & S) { x = (x + mul(f[T], g[S ^ T])) % P; if (!T) break; }
            ok(h[S] === x, 'subset convolution n=' + n);
        }
        if (n <= 7) for (let S = 0; S < N; S++) { let x = 0; for (let A = 0; A < N; A++) for (let B = 0; B < N; B++) if ((A | B) === S) x = (x + mul(f[A], g[B])) % P; ok(o[S] === x, 'or convolution'); }
        count++;
    }
    // partitions into independent sets: brute force by building set partitions
    const brute = (n, edges) => {
        const adj = Array.from({ length: n }, () => new Set()); edges.forEach(([u, v]) => { adj[u].add(v); adj[v].add(u); });
        const counts = new Array(n + 1).fill(0), blocks = [];
        const go = v => {
            if (v === n) { counts[blocks.length]++; return; }
            for (const b of blocks) if (![...b].some(u => adj[v].has(u))) { b.add(v); go(v + 1); b.delete(v); }
            blocks.push(new Set([v])); go(v + 1); blocks.pop();
        };
        go(0); if (n === 0) counts[0] = 1;
        return counts;
    };
    let graphs = 0;
    for (let t = 0; t < 150; t++) {
        const n = R(9), edges = [];
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.4) edges.push([u, v]);
        ok(JSON.stringify(C.independentPartitions(n, edges)) === JSON.stringify(brute(n, edges)), 'partitions n=' + n + ' ' + JSON.stringify(edges));
        graphs++;
    }
    // no edges: Stirling numbers of the second kind; a 5-cycle needs 3 colours
    ok(JSON.stringify(C.independentPartitions(5, [])) === '[0,1,15,25,10,1]', 'Stirling');
    const c5 = C.independentPartitions(5, [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0]]);
    ok(c5[2] === 0 && c5[3] === 5, 'C5 ' + c5);
    {
    // the post's eggs and flour, there and back; and the party with fifteen quarrels needs three tables
    const kitchen = C.zeta([1, 2, 3, 4], 2) || null, z = [1, 2, 3, 4]; C.zeta(z, 2); ok(z.join() === '1,3,4,10', 'eggs and flour ' + z); C.mobius(z, 2); ok(z.join() === '1,2,3,4', 'back');
    const pet = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 0], [0, 5], [1, 6], [2, 7], [3, 8], [4, 9], [5, 7], [7, 9], [9, 6], [6, 8], [8, 5]], tb = C.independentPartitions(10, pet); ok(!tb[1] && !tb[2] && tb[3] > 0, 'tables ' + tb);
    }
    return 'zeta, Moebius, OR and subset convolution equal to the direct sums on ' + count + ' random functions on up to 10 elements; partitions into independent sets equal to brute force on ' + graphs + ' random graphs; Stirling numbers; the 5-cycle';
};
