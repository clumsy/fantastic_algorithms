'use strict';
module.exports = (C, { rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const r = rng(51), pts = (n, d) => Array.from({ length: n }, () => Array.from({ length: d }, () => Math.round(r() * 1000) / 10));
    // nearest and k nearest against a scan, including duplicate points and queries on points
    for (let t = 0; t < 200; t++) {
        const d = 1 + Math.floor(r() * 4), P = pts(1 + Math.floor(r() * 300), d); if (t % 5 === 0) P.push(...P.slice(0, 10));
        const T = C.kdBuild(P);
        for (let s = 0; s < 10; s++) {
            const q = s % 3 ? Array.from({ length: d }, () => r() * 100) : P[Math.floor(r() * P.length)].slice(), k = 1 + Math.floor(r() * 5);
            const want = P.map(p => C.sqd(p, q)).sort((a, b) => a - b).slice(0, k), got = C.kdNearest(P, T, q, k).map(x => x[1]);
            ok(got.length === Math.min(k, P.length) && got.every((v, i) => v === want[i]), 'k nearest');
            const lo = q.map(v => v - 20), hi = q.map(v => v + 15);
            ok(C.kdRange(P, T, lo, hi).join() === P.map((p, i) => i).filter(i => P[i].every((v, j) => v >= lo[j] && v <= hi[j])).join(), 'range');
        }
        ok(C.kdDepth(T) <= Math.ceil(Math.log2(P.length + 1)), 'balanced');
    }
    // nodes visited per nearest-neighbour query on 20,000 uniform points as the dimension grows
    const visits = [2, 4, 8, 16].map(d => { const P = Array.from({ length: 20000 }, () => Array.from({ length: d }, () => r())), T = C.kdBuild(P); let v = 0; for (let s = 0; s < 50; s++) { const st = { visited: 0 }; C.kdNearest(P, T, Array.from({ length: d }, () => r()), 1, st); v += st.visited; } return v / 50; });
    ok(visits[0] < 100 && visits[3] > 20 * visits[0], 'curse of dimensionality ' + visits);
    {
    // the post's six cafes: the tree, and the search from (9, 2) that looks at three of them
    const cafe = [[2, 3], [5, 4], [9, 6], [4, 7], [8, 1], [7, 2]], tree6 = C.kdBuild(cafe), at6 = n => n ? '(' + cafe[n.i].join() + ')' : '', st6 = { visited: 0 };
    ok(at6(tree6) + at6(tree6.left) + at6(tree6.right) + at6(tree6.left.left) + at6(tree6.left.right) + at6(tree6.right.left) === '(7,2)(5,4)(9,6)(2,3)(4,7)(8,1)', 'the tree');
    ok(C.kdNearest(cafe, tree6, [9, 2], 1, st6)[0].join() === '4,2' && st6.visited === 3, 'the search ' + st6.visited);
    }
    return 'nearest, k-nearest and box queries matched a full scan on 200 random sets in 1 to 4 dimensions with duplicates; trees were balanced; on 20,000 uniform points a nearest-neighbour query visited ' + visits.map((v, i) => Math.round(v).toLocaleString('en-US') + ' nodes in ' + [2, 4, 8, 16][i] + ' dimensions').join(', ');
};
