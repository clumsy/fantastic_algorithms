// BEGIN core
// Regret matching (Hart and Mas-Colell, 2000) and counterfactual regret minimisation (CFR, Zinkevich, Johanson,
// Bowling and Piccione, 2007). Regret matching plays each action in proportion to its positive regret, how much
// better it would have done than what was played, summed over the past. In a two-player zero-sum game, if both
// players do this, their average strategies converge to a Nash equilibrium. CFR applies it at every
// information set of a game with hidden information, weighting each regret by the probability that the others
// (chance and the opponent) reach that information set.
function regretMatch(regret) {
    const pos = regret.map(r => Math.max(r, 0)), s = pos.reduce((a, b) => a + b, 0);
    return s > 0 ? pos.map(p => p / s) : regret.map(() => 1 / regret.length);
}
// a matrix game A (row player's payoffs; the column player gets -A), by regret matching in self-play
function solveMatrixGame(A, iterations) {
    const m = A.length, n = A[0].length, rR = new Array(m).fill(0), rC = new Array(n).fill(0), sR = new Array(m).fill(0), sC = new Array(n).fill(0);
    for (let t = 0; t < iterations; t++) {
        const x = regretMatch(rR), y = regretMatch(rC);
        const rowVals = A.map(row => row.reduce((s, a, j) => s + a * y[j], 0)), v = rowVals.reduce((s, u, i) => s + u * x[i], 0);
        const colVals = [...Array(n).keys()].map(j => -A.reduce((s, row, i) => s + row[j] * x[i], 0));
        rowVals.forEach((u, i) => { rR[i] += u - v; sR[i] += x[i]; });
        colVals.forEach((u, j) => { rC[j] += u + v; sC[j] += y[j]; });
    }
    const x = sR.map(s => s / iterations), y = sC.map(s => s / iterations);
    return { x, y, gap: Math.max(...A.map(row => row.reduce((s, a, j) => s + a * y[j], 0))) - Math.min(...[...Array(n).keys()].map(j => A.reduce((s, row, i) => s + row[j] * x[i], 0))) };
}
// Kuhn poker: cards J < Q < K (0, 1, 2), one each, ante 1. Player 1 checks (p) or bets 1 (b); after a check
// player 2 checks (showdown) or bets; facing a bet, a player calls (b) or folds (p). Information sets are a
// player's card and the history, such as "1pb" for holding the queen after "check, bet".
const KUHN_DEALS = [[0, 1], [0, 2], [1, 0], [1, 2], [2, 0], [2, 1]];
function kuhnTerminal(h) { return h === 'pp' || h === 'bb' || h === 'bp' || h === 'pbb' || h === 'pbp'; }
function kuhnPayoff(h, cards) {               // for player 1
    const win = cards[0] > cards[1] ? 1 : -1;
    if (h === 'pp') return win;
    if (h === 'bp') return 1;                 // player 2 folded
    if (h === 'pbp') return -1;               // player 1 folded
    return 2 * win;                           // a called bet
}
function kuhnCFR(iterations, plus = false) {
    const nodes = new Map();                  // info set -> { regret[2], sum[2] }
    const get = k => { if (!nodes.has(k)) nodes.set(k, { regret: [0, 0], sum: [0, 0] }); return nodes.get(k); };
    const cfr = (cards, h, p1, p2, t) => {    // returns the value for the player to move; p1, p2 reach probabilities
        if (kuhnTerminal(h)) { const u = kuhnPayoff(h, cards); return h.length % 2 === 0 ? u : -u; }
        const me = h.length % 2, node = get(cards[me] + h), s = regretMatch(node.regret), util = [0, 0];
        let v = 0;
        for (let a = 0; a < 2; a++) {
            const nh = h + (a ? 'b' : 'p');
            util[a] = me === 0 ? -cfr(cards, nh, p1 * s[a], p2, t) : -cfr(cards, nh, p1, p2 * s[a], t);
            v += s[a] * util[a];
        }
        const other = me === 0 ? p2 : p1, mine = me === 0 ? p1 : p2;
        for (let a = 0; a < 2; a++) {
            node.regret[a] += other * (util[a] - v);
            if (plus) node.regret[a] = Math.max(node.regret[a], 0);          // CFR+: forget negative regret
            node.sum[a] += (plus ? t : 1) * mine * s[a];                       // CFR+ weights later iterations more
        }
        return v;
    };
    let total = 0;
    for (let t = 1; t <= iterations; t++) for (const d of KUHN_DEALS) total += cfr(d, '', 1, 1, t) / 6;
    const strategy = {};
    for (const [k, nd] of nodes) { const s = nd.sum[0] + nd.sum[1]; strategy[k] = s > 0 ? nd.sum[1] / s : 0.5; }   // probability of b (bet or call)
    return strategy;
}
// the value of a Kuhn strategy profile for player 1, and how much each player could gain by switching to a best
// response (exploitability: 0 exactly at an equilibrium)
function kuhnValue(strategy) {
    const go = (cards, h) => {
        if (kuhnTerminal(h)) return kuhnPayoff(h, cards);
        const b = strategy[cards[h.length % 2] + h];
        return (1 - b) * go(cards, h + 'p') + b * go(cards, h + 'b');
    };
    return KUHN_DEALS.reduce((s, d) => s + go(d, ''), 0) / 6;
}
function kuhnBestResponse(strategy, br) {     // the best value player br can get against the other's strategy
    // enumerate br's pure strategies: one action at each of its 6 information sets
    const sets = br === 0 ? ['0', '1', '2', '0pb', '1pb', '2pb'] : ['0p', '1p', '2p', '0b', '1b', '2b'];
    let best = -Infinity;
    for (let mask = 0; mask < 64; mask++) {
        const s = { ...strategy };
        sets.forEach((k, i) => { s[k] = mask >> i & 1; });
        const v = br === 0 ? kuhnValue(s) : -kuhnValue(s);
        if (v > best) best = v;
    }
    return best;
}
function kuhnExploitability(strategy) { return (kuhnBestResponse(strategy, 0) + kuhnBestResponse(strategy, 1)) / 2; }
// END core
