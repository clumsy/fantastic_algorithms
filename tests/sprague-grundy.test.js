'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // Nim: moves on a tuple of heaps
    const nimMoves = h => { const out = []; h.forEach((x, i) => { for (let y = 0; y < x; y++) { const c = h.slice(); c[i] = y; out.push(c.sort((a, b) => a - b)); } }); return out; };
    const memo = new Map();
    for (let t = 0; t < 400; t++) {
        const h = Array.from({ length: 1 + R(4) }, () => R(8)).sort((a, b) => a - b);
        ok(C.wins(h, nimMoves, memo) === (C.nimSum(h) !== 0), 'Bouton for ' + h);
        const mv = C.nimMove(h);
        if (mv) { const c = h.slice(); c[mv[0]] = mv[1]; ok(C.nimSum(c) === 0 && mv[1] < h[mv[0]], 'the move reaches xor 0'); }
        else ok(C.nimSum(h) === 0, 'no move only at xor 0');
    }
    // Sprague-Grundy: a sum of subtraction games is won exactly when the xor of grundy values is nonzero
    const S = [1, 3, 4], G = C.subtractionGrundy(S, 60);
    ok(G.slice(0, 14).join('') === '01012320101232', 'grundy values of S = {1, 3, 4}: ' + G.slice(0, 14).join(''));
    const sumMoves = h => { const out = []; h.forEach((x, i) => S.forEach(s => { if (s <= x) { const c = h.slice(); c[i] = x - s; out.push(c.sort((a, b) => a - b)); } })); return out; };
    const m2 = new Map();
    for (let t = 0; t < 400; t++) {
        const h = Array.from({ length: 1 + R(3) }, () => R(20)).sort((a, b) => a - b);
        ok(C.wins(h, sumMoves, m2) === (h.reduce((a, x) => a ^ G[x], 0) !== 0), 'sum of subtraction games ' + h);
        ok(C.grundyOf(h, sumMoves) === h.reduce((a, x) => a ^ G[x], 0), 'grundy of a sum is the xor');
    }
    // the period: S = {1, 3, 4} repeats with period 7
    ok(G.every((g, k) => k < 7 || g === G[k - 7]), 'period 7');
    // Kayles: knock down one pin or two adjacent pins from rows of pins; grundy values by splitting rows
    const K = [0];
    for (let n = 1; n <= 100; n++) { const opts = []; for (const take of [1, 2]) for (let a = 0; a + take <= n; a++) opts.push(K[a] ^ K[n - take - a]); K.push(C.mex(opts)); }
    ok(K.slice(0, 13).join(',') === '0,1,2,3,1,4,3,2,1,4,2,6,4', 'Kayles ' + K.slice(0, 13));
    ok(K.slice(83).every((g, i) => g === K[83 + i - 12]) && K[70] !== K[82], 'Kayles repeats with period 12 from 71 on, and 70 is the last exception');
    {
    // the post's piles: 3, 4 and 5, then how many beginnings are lost, then taking 1, 3 or 4
    ok(JSON.stringify(C.nimMove([3, 4, 5])) === '[0,1]' && JSON.stringify(C.nimMove([1, 4, 6])) === '[2,5]', 'take two from the pile of three');
    let lost = 0; for (let a = 1; a <= 9; a++) for (let b = 1; b <= 9; b++) for (let c = 1; c <= 9; c++) if (!C.nimSum([a, b, c])) lost++;
    ok(lost === 48, 'lost beginnings: ' + lost);
    const worth = C.subtractionGrundy([1, 3, 4], 14); ok(worth.slice(0, 8).join('') === '01012320' && worth[4] === 2 && (worth[4] ^ worth[4] ^ worth[7]) === 0, 'piles of 4, 5 and 7');
    }
    return 'Bouton\'s rule and Sprague-Grundy sums agree with brute-force game search; S = {1, 3, 4} has period 7; Kayles grundy values ' + K.slice(0, 13).join(', ');
};
