'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const shuffle = a => { for (let i = a.length - 1; i > 0; i--) { const j = R(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
    const perms = n => n === 0 ? [[]] : perms(n - 1).flatMap(p => Array.from({ length: n }, (_, i) => [...p.slice(0, i), n - 1, ...p.slice(i)]));
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(5), P = Array.from({ length: n }, () => shuffle([...Array(n).keys()])), A = Array.from({ length: n }, () => shuffle([...Array(n).keys()]));
        const m = C.galeShapley(P, A);
        ok(new Set(m).size === n, 'perfect matching');
        ok(C.blockingPairs(m, P, A).length === 0, 'stable');
        const fr = C.galeShapleySteps(P, A), last = fr[fr.length - 1].partner;
        ok(last.every((p, a) => m[p] === a), 'steps end with the same matching');
        // proposer-optimal: no stable matching gives any proposer a better partner
        const stable = perms(n).filter(q => C.blockingPairs(q, P, A).length === 0);
        for (const q of stable) for (let p = 0; p < n; p++) ok(P[p].indexOf(m[p]) <= P[p].indexOf(q[p]), 'proposer-optimal');
    }
    const n = 1000, P = Array.from({ length: n }, () => shuffle([...Array(n).keys()])), A = Array.from({ length: n }, () => shuffle([...Array(n).keys()])), st = { proposals: 0 };
    const m = C.galeShapley(P, A, st);
    ok(C.blockingPairs(m, P, A).length === 0, 'stable n=1000');
    const avgRank = m.reduce((s, a, p) => s + P[p].indexOf(a), 0) / n;
    {
    // the post's three doctors (Ann, Bob, Cleo) and hospitals (City, Lake, Hill), and the two plans for two of each
    const st = { proposals: 0 }, plan = C.galeShapley([[1, 0, 2], [0, 1, 2], [0, 2, 1]], [[0, 2, 1], [1, 0, 2], [0, 1, 2]], st);
    ok([...plan].join() === '0,1,2' && st.proposals === 6 && [...C.galeShapley([[0, 1], [1, 0]], [[1, 0], [0, 1]])].join() === '0,1' && [...C.galeShapley([[1, 0], [0, 1]], [[0, 1], [1, 0]])].join() === '1,0', 'three doctors ' + plan + ' ' + st.proposals);
    }
    return 'n = 1000 random lists: ' + st.proposals + ' proposals (n ln n ≈ ' + Math.round(n * Math.log(n)) + '), proposers get their choice #' + (avgRank + 1).toFixed(1) + ' on average';
};
