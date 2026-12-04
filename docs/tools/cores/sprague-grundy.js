// BEGIN core
// Impartial games: two players alternate, the same moves are open to both, and whoever
// cannot move loses. Nim: heaps of stones, a move takes any number from one heap. The
// player to move loses exactly when the xor of the heap sizes is 0. Sprague-Grundy: every
// impartial game position is equivalent to a Nim heap of size grundy(p) = mex of the
// grundy values of its moves, and a sum of games has the xor of its parts' values.
function mex(values) {                            // the smallest non-negative integer not in values
    const s = new Set(values); let m = 0;
    while (s.has(m)) m++;
    return m;
}

function nimSum(heaps) { return heaps.reduce((a, b) => a ^ b, 0); }

function nimMove(heaps) {                         // a winning move [heap, new size], or null if none exists
    const x = nimSum(heaps);
    if (!x) return null;
    for (let i = 0; i < heaps.length; i++) if ((heaps[i] ^ x) < heaps[i]) return [i, heaps[i] ^ x];
    return null;
}

// grundy values 0..n of a subtraction game: a move removes s stones for some s in S
function subtractionGrundy(S, n) {
    const g = [];
    for (let k = 0; k <= n; k++) g.push(mex(S.filter(s => s <= k).map(s => g[k - s])));
    return g;
}

// any game given by a move function on hashable positions, memoised
function grundyOf(pos, moves, memo = new Map()) {
    const key = JSON.stringify(pos);
    if (memo.has(key)) return memo.get(key);
    const g = mex(moves(pos).map(p => grundyOf(p, moves, memo)));
    memo.set(key, g);
    return g;
}

// brute force for testing: can the player to move win a position of a game?
function wins(pos, moves, memo = new Map()) {
    const key = JSON.stringify(pos);
    if (memo.has(key)) return memo.get(key);
    const w = moves(pos).some(p => !wins(p, moves, memo));
    memo.set(key, w);
    return w;
}
// END core
