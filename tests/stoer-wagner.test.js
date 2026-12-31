'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 400; t++) {
        const n = 2 + R(9), W = Array.from({ length: n }, () => new Array(n).fill(0));
        for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if (Math.random() < 0.6) W[u][v] = W[v][u] = R(10);
        let brute = Infinity;
        for (let m = 1; m < (1 << n) - 1; m++) { const side = []; for (let i = 0; i < n; i++) if (m >> i & 1) side.push(i); brute = Math.min(brute, C.cutWeight(W, side)); }
        const r = C.stoerWagner(W);
        ok(r.weight === brute, 'min cut ' + r.weight + ' vs ' + brute);
        ok(r.side.length > 0 && r.side.length < n && C.cutWeight(W, r.side) === r.weight, 'the side has that cut');
    }
    // two dense clusters joined by a few light edges
    const n = 60, W = Array.from({ length: n }, () => new Array(n).fill(0));
    for (let u = 0; u < n; u++) for (let v = u + 1; v < n; v++) if ((u < 30) === (v < 30) && Math.random() < 0.5) W[u][v] = W[v][u] = 1 + R(5);
    W[3][40] = W[40][3] = 1; W[10][55] = W[55][10] = 2;
    const r = C.stoerWagner(W), side = new Set(r.side);
    ok(r.weight === 3 && [...Array(30).keys()].every(i => side.has(i) === side.has(0)), 'finds the bridge between the clusters');
    let phases = 0; C.stoerWagner(W, () => phases++);
    {
    // the post's five boats
    const ropes = Array.from({ length: 5 }, () => new Array(5).fill(0)); for (const [u, v, w] of [[0, 1, 4], [1, 2, 3], [0, 2, 2], [2, 3, 2], [3, 4, 5], [0, 4, 1]]) ropes[u][v] = ropes[v][u] = w;
    const rounds = [], weak = C.stoerWagner(ropes, p => rounds.push(p)); ok(weak.weight === 3 && weak.side.sort().join() === '3,4' && rounds.map(p => p.cut).join() === '6,3,6,7' && rounds[0].order.join() === '0,1,2,3,4', 'the rounds: ' + rounds.map(p => p.cut));
    ok([0, 1, 2, 3, 4].map(b => C.cutWeight(ropes, [b])).join() === '7,7,7,7,6', 'each boat by itself');
    }
    return 'two clusters of 30 joined by weight 3: found in ' + phases + ' phases';
};
