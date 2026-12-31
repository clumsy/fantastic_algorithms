'use strict';
module.exports = C => {
    const ok = (cond, msg) => { if (!cond) throw new Error(msg); };
    // perfect tic-tac-toe by minimax: MCTS with enough iterations never loses to it, from either side
    const memo = new Map();
    const value = s => {                      // +1 if the player to move wins with best play, 0 draw, -1 loses
        const key = s.b.join('') + s.turn; if (memo.has(key)) return memo.get(key);
        const w = C.TTT.winner(s);
        let v;
        if (w !== null) v = w === 0 ? 0 : (w === s.turn ? 1 : -1);
        else v = Math.max(...C.TTT.moves(s).map(m => -value(C.TTT.play(s, m))));
        memo.set(key, v); return v;
    };
    const perfect = s => { const ms = C.TTT.moves(s); return ms.find(m => -value(C.TTT.play(s, m)) === value(s)); };
    let draws = 0;
    for (let g = 0; g < 20; g++) {
        let s = C.TTT.start(); const mctsSide = 1 + g % 2;
        while (C.TTT.winner(s) === null) s = C.TTT.play(s, C.TTT.toMove(s) === mctsSide ? C.mcts(C.TTT, s, 3000).move : perfect(s));
        ok(C.TTT.winner(s) !== 3 - mctsSide, 'MCTS lost at tic-tac-toe');
        if (C.TTT.winner(s) === 0) draws++;
    }
    // Connect Four tactics: take an immediate win, block the opponent's
    const playCols = cols => cols.reduce((s, c) => C.C4.play(s, c), C.C4.start());
    ok(C.mcts(C.C4, playCols([3, 0, 3, 0, 3, 1]), 2000).move === 3, 'takes the win');
    ok(C.mcts(C.C4, playCols([6, 0, 5, 0, 6, 0]), 2000).move === 0, 'blocks the column');
    ok(C.mcts(C.C4, playCols([0, 3, 6, 4, 6]), 3000).move === 2 || C.mcts(C.C4, playCols([0, 3, 6, 4, 6]), 3000).move === 5, 'makes an open three');
    // against a random player, 500 iterations per move win nearly every game
    let wins = 0; const G = 20;
    for (let g = 0; g < G; g++) {
        let s = C.C4.start(); const side = 1 + g % 2;
        while (C.C4.winner(s) === null) { const ms = C.C4.moves(s); s = C.C4.play(s, C.C4.toMove(s) === side ? C.mcts(C.C4, s, 500).move : ms[Math.floor(Math.random() * ms.length)]); }
        if (C.C4.winner(s) === side) wins++;
    }
    ok(wins >= G - 1, 'beats random: ' + wins + '/' + G);
    {
    // the post's two moves after 100 random games: share, bonus and sum
    const sums = [[42, 70], [12, 30]].map(([w, n]) => [w / n, Math.SQRT2 * Math.sqrt(Math.log(100) / n)].concat(w / n + Math.SQRT2 * Math.sqrt(Math.log(100) / n)).map(v => v.toFixed(2)).join('/')); ok(sums.join() === '0.60/0.36/0.96,0.40/0.55/0.95', 'two moves ' + sums);
    }
    return 'tic-tac-toe with 3,000 iterations against perfect play: no losses in 20 games (' + draws + ' draws); Connect Four: takes a win, blocks a column and makes an open three; beats a random player in ' + wins + ' of ' + G + ' games with 500 iterations';
};
