'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the post's three rounds, its table of the small poker and how fast it gets better
    const pts = [[0, -1, 1], [1, 0, -1], [-1, 1, 0]], notes = [0, 0, 0], seen = [];
    for (const [me, other] of [[0, 1], [2, 0], [1, 1]]) { for (let k = 0; k < 3; k++) notes[k] += pts[k][other] - pts[me][other]; seen.push(notes.join(' ')); }
    ok(seen.join() === '0 1 2,1 3 2,0 3 3' && C.regretMatch([0, 1, 2]).map(p => p.toFixed(3)).join() === '0.000,0.333,0.667', 'three rounds ' + seen);
    const s4 = C.kuhnCFR(10000), pc = k => Math.round(100 * s4[k]);
    ok(['0', '1', '2', '0b', '1b', '2b'].map(pc).join() === '22,0,67,0,34,100', 'the small poker ' + ['0', '1', '2', '0b', '1b', '2b'].map(pc));
    ok([10, 100, 1000, 10000].map(T => C.kuhnExploitability(C.kuhnCFR(T)).toPrecision(2)).join() === '0.091,0.023,0.0065,0.0015' && Object.keys(s4).length === 12, 'how fast');
    // rock-paper-scissors: the average strategy tends to 1/3 each, and the duality gap to 0
    const rps = C.solveMatrixGame([[0, -1, 1], [1, 0, -1], [-1, 1, 0]], 20000);
    ok(rps.x.every(p => Math.abs(p - 1 / 3) < 0.01) && rps.gap < 0.01, 'RPS ' + rps.x + ' gap ' + rps.gap);
    // random zero-sum games: the gap between the best replies to the averages shrinks like 1/sqrt(T)
    let worst = 0;
    for (let t = 0; t < 30; t++) {
        const m = 2 + R(5), n = 2 + R(5), A = Array.from({ length: m }, () => Array.from({ length: n }, () => Math.random() * 2 - 1));
        const g = C.solveMatrixGame(A, 20000).gap;
        ok(g >= -1e-9 && g < 0.03, 'gap ' + g);
        worst = Math.max(worst, g);
    }
    // Kuhn poker: CFR converges to an equilibrium, game value -1/18 for player 1
    const s = C.kuhnCFR(20000), v = C.kuhnValue(s), e = C.kuhnExploitability(s);
    ok(Math.abs(v + 1 / 18) < 0.003 && e < 0.005, 'Kuhn value ' + v + ' exploitability ' + e);
    // the known family of equilibria: player 1 bets the jack with some alpha in [0, 1/3] and the king with 3 alpha,
    // never bets the queen; player 2 bets the jack after a check 1/3 of the time and calls with the queen 1/3
    const a = s['0'];
    ok(a <= 1 / 3 + 0.02 && Math.abs(s['2'] - 3 * a) < 0.05 && s['1'] < 0.02 && Math.abs(s['0p'] - 1 / 3) < 0.03 && Math.abs(s['1b'] - 1 / 3) < 0.03 && s['2b'] > 0.98 && s['0b'] < 0.02 && Math.abs(s['1pb'] - (a + 1 / 3)) < 0.04 && s['0pb'] < 0.02 && s['2pb'] > 0.98, 'equilibrium shape ' + JSON.stringify(s));
    const sp = C.kuhnCFR(2000, true), ep = C.kuhnExploitability(sp), e2 = C.kuhnExploitability(C.kuhnCFR(2000));
    ok(ep < e2, 'CFR+ converges faster: ' + ep + ' vs ' + e2);
    return 'regret matching: rock-paper-scissors at ' + rps.x.map(p => p.toFixed(3)).join(', ') + ', random zero-sum games within a duality gap of ' + worst.toFixed(4) + ' after 20,000 rounds; Kuhn poker by CFR: value ' + v.toFixed(4) + ' (exact -1/18 = -0.0556), exploitability ' + e.toFixed(4) + ', the known equilibrium shape (bluff the jack with alpha = ' + a.toFixed(3) + ', bet the king with 3 alpha); after 2,000 iterations CFR+ is at ' + ep.toFixed(4) + ' against ' + e2.toFixed(4) + ' for plain CFR';
};
