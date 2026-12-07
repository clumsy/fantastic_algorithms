// BEGIN core
// Retrograde analysis: solve a finite game by working backwards from its end positions. A position whose
// player to move has lost is a LOSS at depth 0. Going back one move from a LOSS gives a WIN; a position is a
// LOSS once every move from it leads to a WIN, which a counter of unresolved moves per position tells. Breadth
// first, so depths come out as the shortest wins and the longest resistances. Positions never resolved are
// DRAWs: neither side can force anything, as in games with repetition. This is how endgame tablebases are built.
// n positions; succ: CSR arrays (start, to) of moves; lost(i): true when the player to move at i has lost
// (checkmated); terminalDraw(i): the game ends drawn at i (stalemate, capture of the last piece).
// Returns value (1 win, -1 loss, 0 draw, for the player to move) and depth in plies.
function retrograde(n, start, to, lost, terminalDraw) {
    const value = new Int8Array(n), depth = new Int16Array(n).fill(-1), left = new Int32Array(n);
    const pStart = new Int32Array(n + 1);              // predecessors, by inverting the move lists
    for (let e = 0; e < to.length; e++) pStart[to[e] + 1]++;
    for (let i = 0; i < n; i++) pStart[i + 1] += pStart[i];
    const pFrom = new Int32Array(to.length), fill = pStart.slice(0, n);
    for (let i = 0; i < n; i++) for (let e = start[i]; e < start[i + 1]; e++) pFrom[fill[to[e]]++] = i;
    let q = [];
    for (let i = 0; i < n; i++) {
        left[i] = start[i + 1] - start[i];
        if (lost(i)) { value[i] = -1; depth[i] = 0; q.push(i); }
        else if (terminalDraw(i)) depth[i] = -2;        // decided: drawn, never changes
    }
    for (let d = 0; q.length; d++) {
        const next = [];
        for (const i of q) for (let e = pStart[i]; e < pStart[i + 1]; e++) {
            const p = pFrom[e];
            if (depth[p] !== -1) continue;
            if (value[i] === -1) { value[p] = 1; depth[p] = d + 1; next.push(p); }           // a move into a loss wins
            else if (--left[p] === 0) { value[p] = -1; depth[p] = d + 1; next.push(p); }    // every move leads to a win
        }
        q = next;
    }
    for (let i = 0; i < n; i++) if (depth[i] < 0) { value[i] = 0; depth[i] = -1; }
    return { value, depth };
}
// king and queen (or rook) against king on an N x N board. Position index: ((wk * S + wq) * S + bk) * 2 + side,
// S = N * N, side 0 white to move, 1 black. Illegal positions (pieces on the same square, kings adjacent, the
// side not to move in check) get no moves and are left out.
function kingsEndgame(N, piece) {
    const S = N * N, n = S * S * S * 2, R = i => (i / N) | 0, Cc = i => i % N;
    const adj = (a, b) => Math.max(Math.abs(R(a) - R(b)), Math.abs(Cc(a) - Cc(b))) <= 1;
    const dirs = piece === 'Q' ? [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]] : [[1, 0], [-1, 0], [0, 1], [0, -1]];
    const kingDirs = [[1, 0], [-1, 0], [0, 1], [0, -1], [1, 1], [1, -1], [-1, 1], [-1, -1]];
    const slides = (from, blockers) => {           // squares the queen or rook reaches from 'from'
        const out = [];
        for (const [dr, dc] of dirs) for (let r = R(from) + dr, c = Cc(from) + dc; r >= 0 && r < N && c >= 0 && c < N; r += dr, c += dc) { const sq = r * N + c; out.push(sq); if (blockers.includes(sq)) break; }
        return out;
    };
    const attackedByQ = (q, sq, blockers) => slides(q, blockers).includes(sq);
    const decode = i => { const side = i & 1, j = i >> 1, bk = j % S, wq = ((j - bk) / S) % S, wk = Math.floor(j / (S * S)); return { wk, wq, bk, side }; };
    const enc = (wk, wq, bk, side) => ((wk * S + wq) * S + bk) * 2 + side;
    const CAPTURED = n;                              // one extra position: the queen was taken, a draw
    const legal = new Uint8Array(n + 1), inCheck = new Uint8Array(n + 1);
    for (let i = 0; i < n; i++) {
        const { wk, wq, bk, side } = decode(i);
        if (wk === wq || wk === bk || wq === bk || adj(wk, bk)) continue;
        const check = attackedByQ(wq, bk, [wk]);
        if (side === 0 && check) continue;           // black in check with white to move: impossible
        legal[i] = 1; inCheck[i] = side === 1 && check ? 1 : 0;
    }
    const start = new Int32Array(n + 2), moves = [];
    for (let i = 0; i < n; i++) {
        start[i] = moves.length;
        if (!legal[i]) continue;
        const { wk, wq, bk, side } = decode(i);
        if (side === 0) {
            for (const [dr, dc] of kingDirs) { const r = R(wk) + dr, c = Cc(wk) + dc; if (r < 0 || r >= N || c < 0 || c >= N) continue; const sq = r * N + c; if (sq === wq || adj(sq, bk)) continue; const t = enc(sq, wq, bk, 1); if (legal[t]) moves.push(t); }
            for (const sq of slides(wq, [wk, bk])) { if (sq === wk || sq === bk) continue; const t = enc(wk, sq, bk, 1); if (legal[t]) moves.push(t); }
        } else {
            for (const [dr, dc] of kingDirs) {
                const r = R(bk) + dr, c = Cc(bk) + dc; if (r < 0 || r >= N || c < 0 || c >= N) continue; const sq = r * N + c;
                if (adj(sq, wk)) continue;
                if (sq === wq) { moves.push(CAPTURED); continue; }          // the queen is taken: adjacency to wk was checked
                if (attackedByQ(wq, sq, [wk])) continue;                       // the black king does not block its own escape line
                moves.push(enc(wk, wq, sq, 0));
            }
        }
    }
    start[n] = moves.length; start[n + 1] = moves.length;
    const to = Int32Array.from(moves);
    const res = retrograde(n + 1, start, to, i => i < n && legal[i] && inCheck[i] === 1 && start[i + 1] === start[i], i => i === CAPTURED || (i < n && legal[i] && start[i + 1] === start[i]));
    return { N, piece, n, legal, decode, enc, start, to, value: res.value, depth: res.depth };
}
// END core
