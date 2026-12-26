'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) {
        const n = R(30), a = Array.from({ length: n }, () => R(t % 2 ? 5 : 100));
        let brute = 0; const L = new Array(n).fill(0), Rr = new Array(n).fill(0);
        for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (a[i] > a[j]) { brute++; L[j]++; Rr[i]++; }
        ok(C.countInversions(a) === brute, 'count');
        ok(C.mergeSteps(a).reduce((sum, s) => sum + s.count, 0) === brute, 'the merges');
        const v = C.inversionVectors(a);
        ok(v.left.join() === L.join() && v.right.join() === Rr.join(), 'vectors');
    }
    // the queue of the text: 8 wrong pairs, 1 and 2 inside the halves and 5 across, and as many swaps of neighbours
    const queue = [5, 2, 8, 7, 1, 6], steps = C.mergeSteps(queue), last = steps[steps.length - 1];
    ok(C.countInversions(queue) === 8 && C.inversionVectors(queue).right.join() === '2,1,3,2,0,0', 'the queue');
    ok(C.countInversions([5, 2, 8]) === 1 && C.countInversions([7, 1, 6]) === 2 && last.count === 5, 'inside and across');
    ok(JSON.stringify(last.jumps) === '[[1,[2,5,8]],[6,[8]],[7,[8]]]', 'the jumps');
    let swaps = 0;
    for (let k; (k = queue.findIndex((x, i) => x > queue[i + 1])) >= 0; swaps++) [queue[k], queue[k + 1]] = [queue[k + 1], queue[k]];
    ok(swaps === 8 && queue.join() === '1,2,5,6,7,8', 'swaps of neighbours');
    ok(C.kendallDistance([...'ABCDEF'], [...'CABEDF']) === 3 && Math.abs(C.kendallTau([...'ABCDEF'], [...'CABEDF']) - 0.6) < 1e-12, 'the wines');
    const items = Array.from({ length: 20 }, (_, i) => i), sh = items.slice().sort(() => Math.random() - 0.5);
    ok(C.kendallTau(items, items) === 1 && C.kendallTau(items, items.slice().reverse()) === -1, 'tau extremes');
    let bd = 0; for (let i = 0; i < 20; i++) for (let j = i + 1; j < 20; j++) { const x = items[i], y = items[j]; if ((sh.indexOf(x) < sh.indexOf(y)) !== true) bd++; }
    ok(C.kendallDistance(items, sh) === bd, 'kendall distance');
    const n = 1e6, a = Array.from({ length: n }, () => Math.random()), st = { moves: 0 };
    const inv = C.countInversions(a, st);
    return '1e6 random numbers: ' + (inv / (n * (n - 1) / 4)).toFixed(4) + ' of the expected n(n-1)/4 inversions, ' + (st.moves / n).toFixed(1) + ' moves per element';
};
