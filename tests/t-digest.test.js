'use strict';
module.exports = (C) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const n = 100000, gen = [() => Math.random(), () => -Math.log(1 - Math.random()), () => Math.random() ** 4 * 1000];
    let worstTail = 0, worstMid = 0, sizes = [];
    for (const g of gen) {
        const xs = Array.from({ length: n }, g), d = new C.TDigest(100);
        xs.forEach(x => d.add(x));
        const sorted = xs.slice().sort((a, b) => a - b);
        const rank = v => { let lo = 0, hi = n; while (lo < hi) { const m = (lo + hi) >> 1; if (sorted[m] < v) lo = m + 1; else hi = m; } return lo / n; };
        for (const q of [0.001, 0.01, 0.99, 0.999]) worstTail = Math.max(worstTail, Math.abs(rank(d.quantile(q)) - q));
        for (const q of [0.25, 0.5, 0.75]) worstMid = Math.max(worstMid, Math.abs(rank(d.quantile(q)) - q));
        sizes.push(d.centroids.length);
    }
    // with the arcsine scale the outermost cluster holds about pi^2 / delta^2 of the data,
    // so tail ranks are only resolved to about twice that
    ok(worstTail < 2.5 * Math.PI ** 2 / 100 ** 2, 'tail rank error ' + worstTail);
    ok(worstMid < 0.01, 'middle rank error ' + worstMid);
    ok(Math.max(...sizes) <= 100, 'centroids ' + sizes);
    // merging two halves gives about the same quantiles as one digest
    const a = new C.TDigest(100), b = new C.TDigest(100), xs = Array.from({ length: n }, () => Math.random());
    xs.forEach((x, i) => (i % 2 ? a : b).add(x)); a.merge(b);
    ok(Math.abs(a.quantile(0.99) - 0.99) < 0.003 && Math.abs(a.quantile(0.5) - 0.5) < 0.01, 'merge');
    {
    // the post's twenty callers in six piles
    const calls = [2, 3, 3, 4, 4, 5, 5, 5, 6, 6, 6, 6, 7, 8, 8, 9, 11, 14, 20, 45], few = new C.TDigest(10); calls.forEach(x => few.add(x)); few.compress();
    ok(few.centroids.map(c => c[1]).join() === '1,4,6,5,3,1' && few.centroids.map(c => +c[0].toFixed(3)).join() === '2,3.5,5.5,7.6,15,45', 'the piles: ' + few.centroids);
    ok(few.quantile(0.5).toFixed(1) === '6.3' && few.quantile(1) === 45 && calls.reduce((a, b) => a + b) === 177, 'the one in the middle, the last one, and the average');
    }
    return 'worst rank error tails ' + worstTail.toExponential(1) + ', middle ' + worstMid.toExponential(1) + ', centroids ' + sizes.join('/');
};
