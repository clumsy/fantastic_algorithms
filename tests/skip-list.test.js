'use strict';
module.exports = (C, { R, rng }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) {
        const s = new C.SkipList(16, 0.5, rng(t + 1)), ref = new Set();
        for (let q = 0; q < 300; q++) {
            const k = R(100), op = R(3);
            if (op === 0) ok(s.insert(k) === !ref.has(k), 'insert'), ref.add(k);
            else if (op === 1) ok(s.delete(k) === ref.has(k), 'delete'), ref.delete(k);
            else ok((s.search(k) !== null) === ref.has(k), 'search');
        }
        const keys = [...s.nodes()].map(x => x.key);
        ok(keys.join() === [...ref].sort((a, b) => a - b).join(), 'sorted order');
        for (let l = 1; l < s.height; l++) {            // every level is a sorted sublist of the one below
            let x = s.head.next[l], prev = -Infinity;
            while (x) { ok(x.key > prev && x.next.length > l, 'level ' + l); prev = x.key; x = x.next[l]; }
        }
    }
    const n = 100000, s = new C.SkipList(32, 0.5, rng(7));
    for (let i = 0; i < n; i++) s.insert(R(1e9));
    let steps = 0; for (let q = 0; q < 1000; q++) { const tr = []; s.search(R(1e9), tr); steps += tr.length; }
    ok(steps / 1000 < 4 * Math.log2(n), 'logarithmic search');
    {
    // the post's railway: the way to 21 with rides and changes
    const rail = new C.SkipList(8); [3, 7, 9, 12, 19, 21, 25, 26].forEach((k, i) => rail.insert(k, [2, 1, 4, 1, 3, 1, 2, 1][i]));
    const ways = []; ok(rail.search(21, ways) && ways.length === 6 && [...new Set(ways.map(([n]) => n.key))].slice(1).join() === '9,19', 'the way to 21: ' + ways.map(([n, l]) => n.key + '/' + l));
    }
    return '100,000 keys: ' + (steps / 1000).toFixed(1) + ' nodes visited per search (2 log2 n = ' + (2 * Math.log2(n)).toFixed(1) + ')';
};
