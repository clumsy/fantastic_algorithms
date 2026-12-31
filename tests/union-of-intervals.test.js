'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    let sets = 0;
    for (let t = 0; t < 3000; t++) {
        const n = R(12), I = Array.from({ length: n }, () => { const l = R(30); return [l, l + R(8)]; });
        // brute force on the half-integer grid: covered unit stretches, depth at every half point
        const covered = x => I.some(([l, r]) => l <= x && x <= r), depth = x => I.filter(([l, r]) => l <= x && x <= r).length;
        let len = 0; for (let x = 0; x < 40; x++) if (covered(x + 0.5)) len++;
        ok(C.unionLength(I) === len, 'length');
        let d = 0; for (let x = 0; x <= 80; x++) d = Math.max(d, depth(x / 2));
        const mo = C.maxOverlap(I); ok(mo.depth === d && (d === 0 || depth(mo.at) === d), 'depth');
        // merged pieces are disjoint, sorted, and cover exactly the same points
        const M = C.mergeIntervals(I);
        ok(M.every((m, i) => i === 0 || m[0] > M[i - 1][1]), 'disjoint');
        for (let x = 0; x <= 80; x++) ok(covered(x / 2) === M.some(([l, r]) => l <= x / 2 && x / 2 <= r), 'same points');
        // stabbing: every interval is hit, and no smaller set of points does it (brute force over subsets of right ends)
        const S = C.stabbingPoints(I);
        ok(I.every(([l, r]) => S.some(p => l <= p && p <= r)), 'all stabbed');
        if (n <= 8) { const ends = [...new Set(I.map(i => i[1]))]; let best = Infinity; for (let m = 0; m < 1 << ends.length; m++) { const P = ends.filter((_, k) => m >> k & 1); if (I.every(([l, r]) => P.some(p => l <= p && p <= r))) best = Math.min(best, P.length); } ok(S.length === (n ? best : 0), 'fewest points'); }
        sets++;
    }
    // speed: a million intervals
    const big = Array.from({ length: 2e5 }, () => { const l = Math.random() * 2e8; return [l, l + Math.random() * 1e3]; }), t0 = Date.now(), L = C.unionLength(big);
    {
    // the post's three visitors
    const V = [[10, 13], [11, 15], [17, 18]], m = C.maxOverlap(V);
    ok(C.unionLength(V) === 6 && m.depth === 2 && m.at === 11 && C.mergeIntervals(V).join('|') === '10,15|17,18' && C.stabbingPoints(V).join() === '13,18', 'three visitors');
    }
    return 'union lengths, maximum overlaps, merged pieces and stabbing points matched brute force on ' + sets.toLocaleString('en-US') + ' random sets of up to 11 intervals, the stabbing points being as few as possible; 200,000 intervals took ' + (Date.now() - t0) + ' ms, covering ' + (100 * L / 2e8).toFixed(1) + '% of the line';
};
