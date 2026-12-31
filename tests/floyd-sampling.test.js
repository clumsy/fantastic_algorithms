'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const c = {}; for (let t = 0; t < 50000; t++) { const k = [...C.floydSample(5, 3)].sort().join(''); c[k] = (c[k] || 0) + 1; }
    ok(Object.keys(c).length === 10 && Object.values(c).every(v => Math.abs(v / 50000 - 0.1) < 0.008), 'uniform subsets');
    for (let t = 0; t < 500; t++) { const n = 1 + R(30), k = R(n + 1), s = C.floydSample(n, k); ok(s.size === k && [...s].every(x => x >= 1 && x <= n), 'size'); }
    {
    // the post's raffle: the wheel stops at 3, 8, 3 and 6
    const stops = [3, 8, 3, 6], tops = [7, 8, 9, 10], log = []; let turn = 0; const prize = C.floydSample(10, 4, () => (stops[turn] - 0.5) / tops[turn++], log);
    ok([...prize].join() === '3,8,9,6' && log.map(r => r.j).join() === '7,8,9,10', 'the raffle: ' + [...prize]);
    }
};
