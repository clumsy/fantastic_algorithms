'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    const rand = (n, m) => Array.from({ length: n }, () => Array.from({ length: m }, () => R(21) - 10));
    for (let t = 0; t < 200; t++) {
        const n = 1 + R(8), p = 1 + R(8), m = 1 + R(8), A = rand(n, p), B = rand(p, m), P = C.matMul(A, B);
        for (let i = 0; i < n; i++) for (let j = 0; j < m; j++) { let s = 0; for (let k = 0; k < p; k++) s += A[i][k] * B[k][j]; ok(P[i][j] === s, 'matMul'); }
        ok(C.freivalds(A, B, P).equal, 'a correct product always passes');
        const W = P.map(r => r.slice()); W[R(n)][R(m)] += 1 + R(5);
        ok(!C.freivalds(A, B, W, 40).equal, 'a wrong product is caught in 40 rounds');
    }
    // one wrong entry in column j is caught exactly when x_j = 1: probability 1/2 per round
    const n = 30, A = rand(n, n), B = rand(n, n), W = C.matMul(A, B); W[3][7] += 1;
    let caught = 0; const trials = 4000;
    for (let t = 0; t < trials; t++) if (!C.freivalds(A, B, W, 1).equal) caught++;
    ok(Math.abs(caught / trials - 0.5) < 0.04, 'one-round detection ' + caught / trials);
    {
    // the post's shopping: the table with its mistake, and what the choice of shops shows
    const buy = [[2, 1, 0], [1, 3, 1], [0, 2, 4]], price = [[2, 3, 4], [1, 2, 1], [3, 2, 2]], bill = C.matMul(buy, price).map(r => [...r]);
    ok(JSON.stringify(bill) === '[[5,8,9],[8,11,9],[14,12,10]]', 'the bill'); bill[1][2] = 10;
    const both = x => [C.matVec(buy, C.matVec(price, x)), C.matVec(bill, x)].map(v => [...v].join()).join(' '); ok(both([1, 0, 1]) === '14,17,24 14,18,24' && both([1, 1, 0]) === '13,19,26 13,19,26', 'the shops ' + both([1, 0, 1]));
    }
    return 'one wrong entry caught in ' + (100 * caught / trials).toFixed(1) + '% of single rounds';
};
