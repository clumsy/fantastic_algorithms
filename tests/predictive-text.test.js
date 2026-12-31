'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    for (let t = 0; t < 200; t++) {
        const vocab = new Map();
        for (let i = 0; i < 1 + R(40); i++) vocab.set(Array.from({ length: 1 + R(5) }, () => 'abcde'[R(5)]).join(''), 1 + R(20));
        const words = [...vocab], tr = new C.Completer(words), t9 = new C.Completer(words, C.t9key);
        const best = (pred) => words.filter(([w]) => pred(w)).sort((a, b) => b[1] - a[1] || (a[0] < b[0] ? -1 : 1));
        for (let q = 0; q < 20; q++) {
            const p = Array.from({ length: R(4) }, () => 'abcdef'[R(6)]).join('');
            const want = best(w => w.startsWith(p));
            ok(tr.complete(p) === (want.length ? want[0][0] : null), 'complete ' + p);
            ok(tr.topK(p, 3).join() === want.slice(0, 3).map(x => x[0]).join(), 'topK ' + p);
            const digits = [...p].map(C.t9key).join('');
            const w9 = best(w => [...w].slice(0, p.length).map(C.t9key).join('') === digits && w.length >= p.length);
            ok(t9.complete(p) === (w9.length ? w9[0][0] : null), 't9 ' + p);
            ok(t9.topK(p, 3).join() === w9.slice(0, 3).map(x => x[0]).join(), 't9 topK ' + p);
        }
    }
    {
    // the post's five words, and the two on the keys 4663
    const five = new C.Completer([['to', 40], ['tree', 6], ['the', 50], ['this', 25], ['they', 30]]), keys = new C.Completer([['good', 2], ['home', 1]], C.t9key);
    ok(['t', 'th', 'tr', 'thi', 'they'].map(p => five.complete(p)).join() === 'the,the,tree,this,they' && keys.topK('4663', 3).join() === 'good,home', 'five words');
    }
};
