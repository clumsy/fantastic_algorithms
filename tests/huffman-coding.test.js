'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the optimum by brute force over all full binary trees is costly; compare with the classic
    // recurrence instead: the optimal cost of sorted weights is the two-queue merge cost, and check
    // prefix-freeness, Kraft's equality and the entropy bounds
    for (let t = 0; t < 500; t++) {
        const n = 1 + R(12), w = new Map(Array.from({ length: n }, (_, i) => ['s' + i, 1 + R(t % 2 ? 5 : 100)]));
        const { codes, merges } = huffman_(C, w);
        const cs = [...codes.values()];
        ok(cs.every((a, i) => cs.every((b, j) => i === j || !b.startsWith(a))), 'prefix-free');
        if (n > 1) ok(Math.abs(cs.reduce((s, c) => s + 2 ** -c.length, 0) - 1) < 1e-12, 'Kraft equality');
        const L = C.encodedBits(w, codes), H = C.entropyBits(w), total = [...w.values()].reduce((a, b) => a + b, 0);
        if (n > 1) ok(L === C.huffmanSortedCost([...w.values()].sort((a, b) => a - b)), 'two queues agree');
        if (n > 1) ok(H <= L + 1e-9 && L < H + total, 'entropy bounds');
        ok(merges.length === Math.max(0, n - 1), 'n - 1 merges');
        const fr = C.huffmanSteps(w); ok(fr[fr.length - 1].forest.length === 1, 'one tree at the end');
    }
    // optimality on small inputs: no other assignment of lengths satisfying Kraft does better
    for (let t = 0; t < 200; t++) {
        const n = 2 + R(5), ws = Array.from({ length: n }, () => 1 + R(20)), w = new Map(ws.map((x, i) => [i, x]));
        const best = C.encodedBits(w, C.huffman(w).codes);
        let brute = Infinity;
        const rec = (i, lens) => { if (i === n) { if (lens.reduce((s, l) => s + 2 ** -l, 0) <= 1) brute = Math.min(brute, lens.reduce((s, l, k) => s + l * ws[k], 0)); return; } for (let l = 1; l < n; l++) rec(i + 1, lens.concat(l)); };
        rec(0, []);
        ok(best === brute, 'optimal ' + best + ' vs ' + brute);
    }
    ok(C.huffman(new Map([['x', 7]])).codes.get('x') === '0', 'one symbol');
    const text = 'abracadabra', f = C.frequencies(text), h = C.huffman(f);
    {
    // the post's word and its codes
    const ab = C.huffman(C.frequencies('abracadabra')).codes; ok('abcdr'.split('').map(c => ab.get(c)).join() === '0,110,100,101,111', 'codes ' + [...ab].join(' '));
    ok([...'abracadabra'].map(c => ab.get(c)).join('').length === 23 && C.entropyBits(C.frequencies('abracadabra')).toFixed(1) === '22.4', '23 bits');
    }
    return '"abracadabra": ' + C.encodedBits(f, h.codes) + ' bits against ' + 8 * text.length + ' in ASCII and an entropy of ' + C.entropyBits(f).toFixed(1);
};
function huffman_(C, w) { return C.huffman(w); }
