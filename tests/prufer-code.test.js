'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const canon = E => E.map(([a, b]) => a < b ? a + '-' + b : b + '-' + a).sort().join(',');
    const isTree = (n, E) => { if (E.length !== n - 1) return false; const P = [...Array(n).keys()], f = x => P[x] === x ? x : (P[x] = f(P[x])); for (const [a, b] of E) { const x = f(a), y = f(b); if (x === y) return false; P[x] = y; } return true; };
    // a bijection: every sequence decodes to a tree that encodes back to it, and all n^(n-2) trees are distinct
    for (let n = 2; n <= 7; n++) {
        const seen = new Set(), total = n ** (n - 2);
        for (let x = 0; x < total; x++) {
            const seq = []; for (let i = 0, y = x; i < n - 2; i++, y = Math.floor(y / n)) seq.push(y % n);
            const E = C.decode(seq, n);
            ok(isTree(n, E), 'a tree');
            ok(JSON.stringify(C.encode(n, E)) === JSON.stringify(seq), 'round trip ' + seq);
            seen.add(canon(E));
        }
        ok(seen.size === total, 'Cayley: ' + n + '^' + (n - 2) + ' distinct trees');
    }
    // random big trees round trip, and degrees appear in the code as degree - 1
    for (let t = 0; t < 200; t++) {
        const n = 2 + R(3000), E = []; for (let v = 1; v < n; v++) E.push([v, R(v)]);
        const seq = C.encode(n, E), back = C.decode(seq, n);
        ok(canon(back) === canon(E), 'big round trip');
        const deg = new Array(n).fill(0); E.forEach(([a, b]) => { deg[a]++; deg[b]++; });
        const cnt = new Array(n).fill(0); seq.forEach(v => cnt[v]++);
        ok(cnt.every((c, v) => c === deg[v] - 1), 'each vertex appears degree - 1 times');
    }
    // uniform random trees: from uniform random sequences; check the leaf count averages n/e
    let leaves = 0; const N = 2000, n = 200;
    for (let t = 0; t < N; t++) { const seq = Array.from({ length: n - 2 }, () => R(n)); leaves += n - new Set(seq).size; }
    const mean = leaves / N;
    ok(Math.abs(mean - n * Math.pow(1 - 1 / n, n - 2)) < 1, 'mean leaves ' + mean);
    {
    // the post's six towns (counted from 0 here), and the maps for three to six towns
    const map6 = [[0, 3], [1, 3], [2, 4], [3, 4], [4, 5]], tidy6 = E => E.map(e => e.slice().sort().join('-')).sort().join(' ');
    ok(C.encode(6, map6).join() === '3,3,4,4' && tidy6(C.decode([3, 3, 4, 4], 6)) === tidy6(map6), 'six towns');
    }
    return 'Prufer codes are a bijection for n up to 7 (n^(n-2) trees each); 3000-vertex trees round trip; random trees on 200 vertices have ' + mean.toFixed(1) + ' leaves on average, about n/e';
};
