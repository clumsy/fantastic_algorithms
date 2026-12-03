'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 500; t++) {
        const n = R(30), a = Array.from({ length: n }, () => R(t % 2 ? 5 : 100));
        let brute = 0; const L = new Array(n).fill(0), Rr = new Array(n).fill(0);
        for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) if (a[i] > a[j]) { brute++; L[j]++; Rr[i]++; }
        ok(C.countInversions(a) === brute, 'count');
        const v = C.inversionVectors(a);
        ok(v.left.join() === L.join() && v.right.join() === Rr.join(), 'vectors');
    }
    const items = Array.from({ length: 20 }, (_, i) => i), sh = items.slice().sort(() => Math.random() - 0.5);
    ok(C.kendallTau(items, items) === 1 && C.kendallTau(items, items.slice().reverse()) === -1, 'tau extremes');
    let bd = 0; for (let i = 0; i < 20; i++) for (let j = i + 1; j < 20; j++) { const x = items[i], y = items[j]; if ((sh.indexOf(x) < sh.indexOf(y)) !== true) bd++; }
    ok(C.kendallDistance(items, sh) === bd, 'kendall distance');
    const n = 1e6, a = Array.from({ length: n }, () => Math.random()), st = { moves: 0 };
    const inv = C.countInversions(a, st);
    return '1e6 random numbers: ' + (inv / (n * (n - 1) / 4)).toFixed(4) + ' of the expected n(n-1)/4 inversions, ' + (st.moves / n).toFixed(1) + ' moves per element';
};
