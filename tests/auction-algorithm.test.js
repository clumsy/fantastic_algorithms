'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 1500; t++) {
        const n = 1 + R(7), a = Array.from({ length: n }, () => Array.from({ length: n }, () => R(3) ? R(50) : R(4)));
        const res = C.auction(a), want = C.bestAssignmentBrute(a);
        ok(new Set(res.obj).size === n && res.obj.every(j => j >= 0), 'a perfect assignment');
        ok(res.total === want, 'optimal ' + res.total + ' vs ' + want + ' ' + JSON.stringify(a));
        // epsilon complementary slackness: each bidder is within eps of its best value
        const K = n + 1;
        res.obj.forEach((j, i) => { const v = a[i][j] * K - res.price[j], best = Math.max(...a[i].map((x, k) => x * K - res.price[k])); ok(v >= best - 1, 'eps-CS'); });
    }
    const n = 60, a = Array.from({ length: n }, () => Array.from({ length: n }, () => R(1000))), r = C.auction(a);
    {
    // the post's three rooms: five bids, and 220 in all
    const bids = [], res = C.auction([[100, 80, 40], [90, 50, 30], [80, 60, 50]], b => bids.push('ABC'[b.i] + b.j + (b.old >= 0 ? 'ABC'[b.old] : '')));
    ok(bids.join() === 'A0,B0A,C1,A1C,C2' && res.total === 220, 'three rooms ' + bids + ' ' + res.total);
    }
    return 'auctions are optimal on 1500 random benefit matrices up to 7 x 7, checked against all assignments, and every bidder ends within eps of its best value; a 60 x 60 auction took ' + r.bids + ' bids';
};
