'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // the regret bound sqrt(T ln n / 2) holds on random, drifting and adversarial loss sequences
    let worstRatio = 0;
    for (let t = 0; t < 40; t++) {
        const n = 2 + R(30), T = 200 + R(3000), eta = Math.sqrt(8 * Math.log(n) / T), kind = t % 3;
        const rounds = [];
        let logw = new Array(n).fill(0);
        for (let s = 0; s < T; s++) {
            let loss;
            if (kind === 0) loss = Array.from({ length: n }, () => Math.random());
            else if (kind === 1) loss = Array.from({ length: n }, (_, i) => Math.random() < (s < T / 2 ? i / n : 1 - i / n) ? 1 : 0);
            else {                            // adversary: loss 1 on the currently heaviest expert, 0 elsewhere
                const top = logw.indexOf(Math.max(...logw)); loss = new Array(n).fill(0); loss[top] = 1;
            }
            rounds.push(loss); logw = logw.map((l, i) => l - eta * loss[i]);
        }
        const played = C.hedge(rounds, eta).reduce((a, b) => a + b, 0);
        const best = Math.min(...[...Array(n).keys()].map(i => rounds.reduce((s, l) => s + l[i], 0)));
        const bound = Math.sqrt(T * Math.log(n) / 2);
        ok(played - best <= bound + 1e-9, 'regret ' + (played - best) + ' > bound ' + bound);
        worstRatio = Math.max(worstRatio, (played - best) / bound);
    }
    // the post's three friends: a mistake takes away half. The risks of the four days, and the trap for following the leader
    const near = (a, b) => Math.abs(a - b) < 1e-9, days = [[1, 0, 1], [1, 0, 0], [0, 0, 1], [1, 0, 0]], risk = C.hedge(days, Math.log(2));
    ok([2 / 3, 4 / 16, 4 / 14, 2 / 12].every((v, i) => near(v, risk[i])) && Math.abs(risk.reduce((a, b) => a + b) - 1.4) < 0.05, 'four days ' + risk);
    const miss = [0, 0, 0], trap = [];
    for (let t = 0; t < 30; t++) { const lead = miss.indexOf(Math.min(...miss)), l = [0, 0, 0]; l[lead] = 1; miss[lead]++; trap.push(l); }
    ok(miss.every(m => m === 10) && Math.abs(C.hedge(trap, Math.log(2)).reduce((a, b) => a + b) - 12) < 0.5, 'the trap');
    // taking away the part c costs at most ln(n) / c + L* ln(1 / (1 - c)) / c, the table of the post, also when the leader is always wrong
    const most = (c, n, best) => (Math.log(n) - best * Math.log(1 - c)) / c;
    ok([[0.5, 72], [0.1, 64], [0.01, 160]].every(([c, v]) => Math.round(most(c, 3, 50)) === v), 'table');
    for (const c of [0.5, 0.1, 0.01]) ok(C.hedge(trap, -Math.log(1 - c)).reduce((a, b) => a + b) <= most(c, 3, 10), 'bound for ' + c);
    const rps = C.mwZeroSum([[0, -1, 2], [1, 0, -1], [-2, 1, 0]], 20000);
    ok([0.25, 0.5, 0.25].every((v, i) => Math.abs(v - rps.x[i]) < 0.005) && rps.lower <= 0 && rps.upper >= 0 && rps.upper - rps.lower < 0.01, 'rock counts double');
    // zero-sum games: lower <= value <= upper, and the gap shrinks with T. Matching pennies: value 0; a 2 x 2 game
    // with no saddle point: value (ad - bc) / (a + d - b - c)
    const mp = C.mwZeroSum([[1, -1], [-1, 1]], 4000);
    ok(mp.lower <= 1e-9 && mp.upper >= -1e-9 && mp.upper - mp.lower < 0.1, 'matching pennies');
    const [a, b, c, d] = [3, -1, -2, 4], v2 = (a * d - b * c) / (a + d - b - c), g2 = C.mwZeroSum([[a, b], [c, d]], 20000);
    ok(g2.lower <= v2 + 1e-9 && g2.upper >= v2 - 1e-9 && g2.upper - g2.lower < 0.1, '2 x 2 value ' + v2 + ' in [' + g2.lower + ', ' + g2.upper + ']');
    let gaps = [];
    for (let t = 0; t < 20; t++) {
        const m = 2 + R(8), n = 2 + R(8), A = Array.from({ length: m }, () => Array.from({ length: n }, () => Math.random()));
        const g1 = C.mwZeroSum(A, 1000), g = C.mwZeroSum(A, 16000);
        ok(g.lower <= g.upper + 1e-9 && g1.lower <= g.upper + 1e-9 && g.lower <= g1.upper + 1e-9, 'bounds consistent');
        ok(g.upper - g.lower <= 2 * Math.sqrt(Math.log(m) / (2 * 16000)) + 1e-9, 'gap within the theory');
        gaps.push((g1.upper - g1.lower) / (g.upper - g.lower));
    }
    gaps.sort((x, y) => x - y);
    ok(gaps[10] > 2, 'the gap shrinks: median ratio ' + gaps[10]);
    return 'Hedge regret within sqrt(T ln n / 2) on 40 random, drifting and adversarial sequences (at most ' + (100 * worstRatio).toFixed(0) + '% of the bound); zero-sum games: matching pennies and a 2 x 2 game bracketed by the bounds, and on 20 random games the gap is within 2 sqrt(ln m / 2T) and shrinks about ' + gaps[10].toFixed(1) + ' times from T = 1,000 to 16,000';
};
