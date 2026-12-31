'use strict';
module.exports = (C, { R }) => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // random game graphs, some with cycles: against a brute-force fixpoint of the win/loss rules (iterate until stable)
    for (let t = 0; t < 300; t++) {
        const n = 1 + R(12), succ = Array.from({ length: n }, () => [...new Set(Array.from({ length: R(4) }, () => R(n)))]);
        const start = new Int32Array(n + 1), to = [];
        succ.forEach((s, i) => { start[i] = to.length; to.push(...s); }); start[n] = to.length;
        const lost = i => succ[i].length === 0;                 // no move: the player to move loses
        const r = C.retrograde(n, start, Int32Array.from(to), lost, () => false);
        const v = new Array(n).fill(0);
        for (let it = 0; it <= 2 * n + 2; it++) for (let i = 0; i < n; i++) {
            if (lost(i)) v[i] = -1;
            else if (succ[i].some(j => v[j] === -1)) v[i] = 1;
            else if (succ[i].every(j => v[j] === 1)) v[i] = -1;
        }
        for (let i = 0; i < n; i++) ok(r.value[i] === v[i], 'graph value ' + t + ' at ' + i);
        // depths: a win's depth is 1 + the smallest loss depth among its moves; a loss's is 1 + the largest win depth
        for (let i = 0; i < n; i++) if (r.value[i] === 1) ok(r.depth[i] === 1 + Math.min(...succ[i].filter(j => r.value[j] === -1).map(j => r.depth[j])), 'win depth');
        else if (r.value[i] === -1 && succ[i].length) ok(r.depth[i] === 1 + Math.max(...succ[i].map(j => r.depth[j])), 'loss depth');
    }
    // the classic tablebase facts on the 8 x 8 board: the longest king-and-queen mate takes 10 moves (19 plies),
    // king and rook 16 moves (31 plies), and with white to move every legal position is won
    const t0 = Date.now(), KQ = C.kingsEndgame(8, 'Q'), KR = C.kingsEndgame(8, 'R'), ms = Date.now() - t0;
    const stats = T => { let maxD = 0, whiteLegal = 0, whiteWon = 0; for (let i = 0; i < T.n; i++) if (T.legal[i]) { if (T.value[i] === 1) maxD = Math.max(maxD, T.depth[i]); if ((i & 1) === 0) { whiteLegal++; if (T.value[i] === 1) whiteWon++; } } return { maxD, whiteLegal, whiteWon }; };
    const q = stats(KQ), r = stats(KR);
    ok(q.maxD === 19 && r.maxD === 31, 'longest mates ' + q.maxD + ' ' + r.maxD);
    ok(q.whiteWon === q.whiteLegal && r.whiteWon === r.whiteLegal, 'white to move always wins');
    // optimal play from the deepest position actually mates in that many plies
    let i = [...Array(KR.n).keys()].find(j => KR.legal[j] && KR.value[j] === 1 && KR.depth[j] === 31), plies = 0;
    while (KR.depth[i] > 0) {
        const nexts = [...KR.to.subarray(KR.start[i], KR.start[i + 1])];
        i = KR.value[i] === 1 ? nexts.find(j => KR.value[j] === -1 && KR.depth[j] === KR.depth[i] - 1) : nexts.find(j => KR.depth[j] === KR.depth[i] - 1);
        plies++;
    }
    ok(plies === 31 && KR.value[i] === -1, 'played out');
    {
    // the post's stones: who wins with 0 to 9 of them, and how long it takes
    const first = [0], moves = []; for (let i = 0; i < 10; i++) { for (const d of [1, 2]) if (i >= d) moves.push(i - d); first.push(moves.length); }
    const stones = C.retrograde(10, Int32Array.from(first), Int32Array.from(moves), i => i === 0, () => false);
    ok([...stones.value].map(v => v > 0 ? 'w' : 'l').join('') === 'lwwlwwlwwl' && [...stones.depth].join('') === '0112334556', 'stones');
    }
    return 'win, loss and draw values equal to a brute-force fixpoint on 300 random game graphs with cycles, depths consistent; 8 x 8 tablebases in ' + ms + ' ms: longest mates 10 moves with a queen and 16 with a rook, every position with white to move won, and the 31-ply rook mate played out';
};
