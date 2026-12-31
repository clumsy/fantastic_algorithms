'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const keys = Array.from({ length: 20000 }, (_, i) => 'in' + i), f = C.XorFilter.build(keys);
    ok(keys.every(k => f.has(k)), 'no false negatives');
    let fp = 0; for (let i = 0; i < 100000; i++) if (f.has('out' + i)) fp++; ok(Math.abs(fp / 1e5 - 1 / 256) < 0.0012, 'fp rate ' + fp / 1e5);
    {
    // the post's four names: put aside, fill backwards with the last digit of a sum, and check
    const N = { cat: [5, [1, 4, 7]], dog: [3, [1, 5, 8]], emu: [1, [2, 4, 8]], fox: [7, [3, 5, 7]] }, box = new Array(10).fill(0);
    for (const [n, own] of [['dog', 1], ['cat', 4], ['fox', 3], ['emu', 2]]) box[own] = (((N[n][0] - N[n][1].reduce((s, b) => s + box[b], 0)) % 10) + 10) % 10;
    ok(box.slice(1).join('') === '397200000' && Object.values(N).every(([d, bs]) => bs.reduce((s, b) => s + box[b], 0) % 10 === d), 'nine boxes ' + box);
    }
};
