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
