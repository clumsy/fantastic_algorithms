'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) {
        const h = new C.SkewHeap(), g = new C.SkewHeap(), ref = [];
        for (let i = 0; i < R(60); i++) { const k = R(100); (i % 2 ? h : g).push(k); ref.push(k); }
        h.meldWith(g); ref.sort((a, b) => a - b);
        const out = []; while (h.size) out.push(h.pop());
        ok(JSON.stringify(out) === JSON.stringify(ref), 'sorted output');
    }
    const h = new C.SkewHeap(), n = 1 << 14;
    for (let i = n; i > 0; i--) h.push(i);
    for (let i = 0; i < n; i++) h.pop();
    const perOp = h.stats.steps / (2 * n);
    ok(perOp < 3 * Math.log2(n), 'amortised ' + perOp);
    {
    // the post's two waiting rooms after joining
    const P = (key, left = null, right = null) => Object.assign(new C.SkewNode(key), { left, right }), show = t => t ? t.key + '(' + show(t.left) + ' ' + show(t.right) + ')' : '';
    ok(show(C.meld(P(1, P(5), P(3, P(9), P(7))), P(2, P(4), P(8)))) === '1(2(3(7(8( ) ) 9( )) 4( )) 5( ))', show(C.meld(P(1, P(5), P(3, P(9), P(7))), P(2, P(4), P(8)))));
    }
    return 'meld steps per operation ' + perOp.toFixed(1) + ' for n = ' + n + ' (log2 n = 14)';
};
