'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // lines and segments against brute force at every x
    for (let t = 0; t < 600; t++) {
        const lo = -R(40), hi = R(60), T = new C.LiChaoTree(lo, hi), L = [];
        const k = 1 + R(25), segs = R(2) === 1;
        for (let i = 0; i < k; i++) {
            const m = R(21) - 10, c = R(401) - 200;
            let a = lo, b = hi;
            if (segs) { a = lo + R(hi - lo + 1); b = a + R(hi - a + 1); }
            T.add(m, c, a, b); L.push([m, c, a, b]);
            if (R(4) === 0) {                      // queries between insertions too
                const x = lo + R(hi - lo + 1), want = Math.min(Infinity, ...L.filter(s => s[2] <= x && x <= s[3]).map(s => s[0] * x + s[1]));
                ok(T.query(x) === want, 'interleaved query');
            }
        }
        for (let x = lo; x <= hi; x++) {
            const want = Math.min(Infinity, ...L.filter(s => s[2] <= x && x <= s[3]).map(s => s[0] * x + s[1]));
            ok(T.query(x) === want, (segs ? 'segments' : 'lines') + ' at ' + x + ': ' + T.query(x) + ' vs ' + want);
        }
    }
    // a line insertion visits at most one node per level; queries likewise
    const U = 1 << 16, T = new C.LiChaoTree(0, U - 1);
    let worst = 0, worstSeg = 0;
    for (let i = 0; i < 3000; i++) {
        let visits = 0; T.add(R(2001) - 1000, R(2e6) - 1e6, 0, U - 1, () => visits++); worst = Math.max(worst, visits);
        const a = R(U), b = a + R(U - a); visits = 0; T.add(R(2001) - 1000, R(2e6) - 1e6, a, b, () => visits++); worstSeg = Math.max(worstSeg, visits);
    }
    ok(worst <= 17, 'line visits ' + worst);
    const T2 = new C.LiChaoTree(0, 1e9); for (let i = 0; i < 5000; i++) T2.add(R(2001) - 1000, R(2e9) - 1e9);
    ok(T2.line.length <= 5000, 'n lines make at most n nodes: ' + T2.line.length);
    let qv = 0; T.query(12345, () => qv++); ok(qv <= 17, 'query visits');
    {
    // the post's four offers: C in the first place, B and A below it, D thrown out
    const T = new C.LiChaoTree(0, 7); [[0, 7], [2, 0], [0.5, 4], [1.5, 2]].forEach(([m, c]) => T.add(m, c));
    ok(T.line.filter(Boolean).map(l => l.join('/')).join(' ') === '0.5/4 0/7 2/0' && T.query(7) === 7 && T.query(2) === 4, 'bikes: ' + JSON.stringify(T.line));
    }
    return 'lines and segments match brute force on 600 random sets; over 2^16 values of x a line insertion compared lines at most ' + worst + ' times (17 levels), a segment ' + worstSeg + ' times';
};
