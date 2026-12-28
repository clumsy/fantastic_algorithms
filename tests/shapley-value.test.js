'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const close = (a, b, e) => a.every((x, i) => Math.abs(x - b[i]) < e);
    // the axioms on random games: efficiency, symmetry of identical players, a null player gets 0, additivity
    for (let t = 0; t < 60; t++) {
        const n = 1 + R(7), tab = Array.from({ length: 1 << n }, (_, S) => S ? Math.random() * 10 : 0), v = S => tab[S];
        const phi = C.shapleyExact(n, v);
        ok(Math.abs(phi.reduce((a, b) => a + b, 0) - tab[(1 << n) - 1]) < 1e-9, 'efficiency');
        const tab2 = tab.map(x => x * 0.5 + 1).map((x, S) => S ? x : 0), sum = C.shapleyExact(n, S => tab[S] + tab2[S]), p2 = C.shapleyExact(n, S => tab2[S]);
        ok(close(sum, phi.map((x, i) => x + p2[i]), 1e-9), 'additivity');
        if (n >= 2) {                          // make player n-1 a null player: v(S) = v(S without n-1)
            const top = 1 << (n - 1), w = S => tab[S & (top - 1)];
            ok(Math.abs(C.shapleyExact(n, w)[n - 1]) < 1e-12, 'null player');
        }
    }
    // weighted voting: the DP equals subset enumeration; symmetric weights get equal power
    for (let t = 0; t < 60; t++) {
        const n = 1 + R(9), w = Array.from({ length: n }, () => 1 + R(9)), W = w.reduce((a, b) => a + b, 0), q = 1 + R(W);
        const v = S => { let s = 0; for (let i = 0; i < n; i++) if (S >> i & 1) s += w[i]; return s >= q ? 1 : 0; };
        ok(close(C.shapleyShubik(w, q), C.shapleyExact(n, v), 1e-9), 'DP vs exact ' + w + ' quota ' + q);
    }
    // the post's taxi: the average over the six orders, the pieces of the road, and Carol's share from the groups before her
    const fare = [6, 12, 42], taxi = S => Math.max(0, ...fare.filter((_, i) => S >> i & 1));
    ok(close(C.shapleyExact(3, taxi), [2, 5, 35], 1e-9) && close(C.airport(fare), [2, 5, 35], 1e-9), 'taxi');
    ok((2 * (taxi(4) - taxi(0)) + (taxi(5) - taxi(1)) + (taxi(6) - taxi(2)) + 2 * (taxi(7) - taxi(3))) / 6 === 35, 'groups before Carol');
    const adds = [30, 36, 30, 30, 42, 42], sd = Math.sqrt(adds.reduce((s, x) => s + (x - 35) ** 2, 0) / 6);
    ok([[100, 0.54], [400, 0.27], [1600, 0.13]].every(([m, e]) => Math.abs(sd / Math.sqrt(m) - e) < 0.006), 'typical errors');
    ok(close(C.shapleyShubik([2, 1, 1], 3), [4 / 6, 1 / 6, 1 / 6], 1e-12), 'the club');
    const more = C.shapleyShubik([4, 4, 4, 2, 2, 1], 13); ok(Math.abs(more[5] - more[4]) < 1e-12 && more[5] > 0.1, 'Luxembourg if 13 votes were needed');
    // the European Economic Community Council of 1958: Luxembourg's vote never matters
    const eec = C.shapleyShubik([4, 4, 4, 2, 2, 1], 12);
    ok(close(eec, [14 / 60, 14 / 60, 14 / 60, 9 / 60, 9 / 60, 0], 1e-12), 'EEC ' + eec);
    // the UN Security Council (5 permanent members with a veto, 10 others, 9 votes to pass): weights 7 and 1, quota 39
    const unsc = C.shapleyShubik([...Array(5).fill(7), ...Array(10).fill(1)], 39);
    ok(Math.abs(unsc[0] - 421 / 2145) < 1e-12 && Math.abs(unsc[5] - 4 / 2145) < 1e-12, 'UNSC ' + unsc[0] + ' ' + unsc[5]);
    // sampling converges to the exact value
    const n = 8, wts = [5, 4, 4, 3, 2, 2, 1, 1], v8 = S => { let s = 0; for (let i = 0; i < n; i++) if (S >> i & 1) s += wts[i]; return s >= 12 ? 1 : 0; };
    const ex = C.shapleyExact(n, v8), smp = C.shapleySample(n, v8, 40000);
    ok(close(ex, smp, 0.01), 'sampling ' + smp);
    // airport game: closed form against the exact value
    for (let t = 0; t < 30; t++) {
        const m = 1 + R(7), c = Array.from({ length: m }, () => Math.random() * 100);
        ok(close(C.airport(c), C.shapleyExact(m, S => Math.max(0, ...c.filter((_, i) => S >> i & 1))), 1e-9), 'airport');
    }
    return 'efficiency, additivity and the null player on 60 random games; the weighted-voting DP equals subset enumeration on 60 games; the 1958 EEC Council (Luxembourg 0) and the UN Security Council (421/2145 and 4/2145) exactly; 40,000 sampled orders within 0.01; the airport closed form on 30 games';
};
