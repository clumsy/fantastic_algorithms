// BEGIN core
// Monte Carlo tree search with UCT (Kocsis and Szepesvari, 2006): choose a move in a two-player game by
// growing a search tree one node per iteration. Select: from the root, follow the child maximising
// wins/visits + c sqrt(ln(parent visits) / visits) (the UCB1 bandit rule) to a node with untried moves.
// Expand: add one untried move. Simulate: play random moves to the end. Back up: add the result to every
// node on the path, from the point of view of the player who moved into it. Play the most visited move.
// game: { moves(s), play(s, m) -> new state, winner(s) -> 1 or 2 for a win, 0 for a draw, null if not over, toMove(s) }
function mcts(game, root, iterations, c = Math.SQRT2) {
    const node = (s, parent, move) => ({ s, parent, move, children: [], untried: game.winner(s) === null ? game.moves(s) : [], wins: 0, visits: 0, by: parent ? game.toMove(parent.s) : 0 });
    const top = node(root, null, null);
    for (let it = 0; it < iterations; it++) {
        let n = top;
        while (!n.untried.length && n.children.length) {            // select
            const lnN = Math.log(n.visits);
            let best = null, bv = -Infinity;
            for (const ch of n.children) { const v = ch.wins / ch.visits + c * Math.sqrt(lnN / ch.visits); if (v > bv) { bv = v; best = ch; } }
            n = best;
        }
        if (n.untried.length) {                                       // expand
            const m = n.untried.splice(Math.floor(Math.random() * n.untried.length), 1)[0];
            const ch = node(game.play(n.s, m), n, m); n.children.push(ch); n = ch;
        }
        let s = n.s, w = game.winner(s);
        while (w === null) { const ms = game.moves(s); s = game.play(s, ms[Math.floor(Math.random() * ms.length)]); w = game.winner(s); }   // simulate
        for (let p = n; p; p = p.parent) { p.visits++; p.wins += w === 0 ? 0.5 : w === p.by ? 1 : 0; }   // back up
    }
    let best = top.children[0];
    for (const ch of top.children) if (ch.visits > best.visits) best = ch;
    return { move: best.move, stats: top.children.map(ch => ({ move: ch.move, visits: ch.visits, value: ch.wins / ch.visits })) };
}
// Connect Four on a 6 x 7 board: drop a disc into a column; four in a row in any direction wins
const C4 = {
    W: 7, H: 6,
    start() { return { b: new Int8Array(42), h: new Int8Array(7), turn: 1, last: -1, n: 0 }; },
    toMove: s => s.turn,
    moves: s => { const ms = []; for (let c = 0; c < 7; c++) if (s.h[c] < 6) ms.push(c); return ms; },
    play(s, c) { const b = s.b.slice(), h = s.h.slice(); b[h[c] * 7 + c] = s.turn; h[c]++; return { b, h, turn: 3 - s.turn, last: (h[c] - 1) * 7 + c, n: s.n + 1 }; },
    winner(s) {
        if (s.last < 0) return null;
        const r0 = Math.floor(s.last / 7), c0 = s.last % 7, p = s.b[s.last];
        for (const [dr, dc] of [[0, 1], [1, 0], [1, 1], [1, -1]]) {
            let k = 1;
            for (const sg of [1, -1]) for (let r = r0 + sg * dr, c = c0 + sg * dc; r >= 0 && r < 6 && c >= 0 && c < 7 && s.b[r * 7 + c] === p; r += sg * dr, c += sg * dc) k++;
            if (k >= 4) return p;
        }
        return s.n === 42 ? 0 : null;
    },
};
// tic-tac-toe, small enough to check against perfect play
const TTT = {
    start() { return { b: new Int8Array(9), turn: 1 }; },
    toMove: s => s.turn,
    moves: s => [...Array(9).keys()].filter(i => !s.b[i]),
    play(s, i) { const b = s.b.slice(); b[i] = s.turn; return { b, turn: 3 - s.turn }; },
    winner(s) {
        for (const [a, b, c] of [[0, 1, 2], [3, 4, 5], [6, 7, 8], [0, 3, 6], [1, 4, 7], [2, 5, 8], [0, 4, 8], [2, 4, 6]]) if (s.b[a] && s.b[a] === s.b[b] && s.b[a] === s.b[c]) return s.b[a];
        return s.b.every(x => x) ? 0 : null;
    },
};
// END core
