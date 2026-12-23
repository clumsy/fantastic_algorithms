import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>There is a pile of stones. Two players take one or two in turn, and
whoever can't move loses. Do you want to start with $7$ stones? Begin at the
end. With $0$ you have lost. With $1$ or $2$ you take them all and win. With
$3$ you must leave $1$ or $2$, so you lose. In the same way $6$ loses, and so
with $7$ you take one and win.</p>
<p>That is retrograde analysis: solving a game completely by
working backwards from the positions where it ends. Forward search, like
minimax or <a href="../monte-carlo-tree-search/index.html">Monte Carlo Tree Search</a>, starts at the current position and looks ahead as far as
it can afford; retrograde analysis labels <em>every</em> position as won,
lost or drawn, with the number of moves to the end, once and for all.
Bellman proposed it for chess and checkers in 1965, Ströhlein computed the
first chess endgames by computer in 1970, and Thompson's tables in the
1980s overturned endgame theory that players had trusted for a century.
Endgame tablebases built this way now cover every chess position with up
to seven pieces; the same method solved checkers in 2007, and solves any
game whose positions fit in memory: puzzles, board games, the endgames of
others.</p>
<p>I like it because perfect play falls out of a single
breadth-first search, run backwards.</p>

<h3 id="labelling-backwards">Labelling Backwards</h3>
<p>Treat the game as a graph: a node for each position with the player to
move, an edge for each legal move. A position where the player to move
has lost, such as checkmate, is a LOSS at depth $0$. Then:</p>
<ul>
<li>A position with a move into a LOSS is a WIN: make that move. Its depth
is one more than the shallowest such LOSS, the quickest win.</li>
<li>A position whose every move leads into a WIN is a LOSS. Its depth is one
more than the deepest of those WINs, the longest resistance.</li>
<li>Positions never labelled are DRAWs: neither side can force a result, as
when play can repeat forever or ends in stalemate.</li>
</ul>
<p>So one good move is enough to win, but to lose, all of your moves must be
bad.</p>
<p>Breadth-first search over the reversed moves does this level by level.
Each newly labelled position is examined once, from its predecessors: a
LOSS makes each predecessor a WIN; a WIN decrements a counter of the
predecessor's unresolved moves, and when the counter reaches zero the
predecessor is a LOSS.</p>
<p>Total time is linear in the number of positions
and moves, and cycles in the game graph need no special care: positions on
a cycle that nobody can escape profitably are simply never labelled.</p>

<h3 id="chess-endgames">Chess Endgames</h3>
<p>King and rook against king has $2 \times 64^3 = 524{,}288$ index
values for the three squares and the side to move, of which
$399{,}112$ are legal positions. The demo's code generates the moves of every position, inverts
them, and runs the backward search: on the $8 \times 8$ board, for both
king and queen and king and rook, it took under a second in Node. The
longest forced mate is $10$ moves with a queen and $16$ with a rook, the
known values, and every legal position with the stronger side to move is
won. For each square of the defending king, the longest mate with a
rook:</p>
<img src="img/krk.svg" alt="an 8 by 8 board giving, for each square of the defending king, the longest forced mate by king and rook in moves: 16 in the middle, 14 along the edges and 12 in the corners" style="display: block; width: 70%; margin: 2em auto;"/>
<p>The depths also give perfect play: from a WIN, move to a LOSS one ply
shallower; from a LOSS, move to the deepest WIN available. The code
checked its random game graphs, with cycles, against a brute-force
fixpoint of the three rules, and played the deepest rook position out to
mate in exactly $31$ plies.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>retrograde(positions, moves) {
  left[p] <- number of moves from p
  queue <- positions where the mover has lost
  label them LOSS, depth 0
  while queue is not empty {
    take q from queue
    for each predecessor p of q, unlabelled {
      if q is LOSS:
        p <- WIN, depth q + 1; enqueue p
      else {
        left[p] <- left[p] - 1
        if left[p] = 0:
          p <- LOSS, depth q + 1; enqueue p
      }
    }
  }
  unlabelled positions are DRAWs
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can build the table for king and queen or king and rook
against a lone king, on boards from $4 \times 4$ to $8 \times 8$, and
watch perfect play from the deepest position, or from a random one. White
mates as fast as possible; Black resists as long as possible.</p>
'''
demo_js = ESC + r'''

let raT = null, raLine = [], raK = 0;
function raBuild() {
    const N = +document.getElementById('ran').value, piece = document.getElementById('rap').value, t0 = performance.now();
    raT = kingsEndgame(N, piece);
    const ms = performance.now() - t0;
    let deep = -1, legal = 0, won = 0;
    for (let i = 0; i < raT.n; i += 2) if (raT.legal[i]) { legal++; if (raT.value[i] === 1) { won++; if (deep < 0 || raT.depth[i] > raT.depth[deep]) deep = i; } }
    raT.info = N + ' × ' + N + ', K' + piece + ' v K: ' + legal.toLocaleString('en-US') + ' legal positions with White to move, ' + won.toLocaleString('en-US') + ' won; built in ' + ms.toFixed(0) + ' ms.';
    raT.deep = deep;
    raPlay(deep);
}
function raRandom() {
    if (!raT) return;
    let i; do { i = 2 * Math.floor(Math.random() * (raT.n / 2)); } while (!raT.legal[i]);
    raPlay(i);
}
function raPlay(i) {                             // the optimal line from position i
    raLine = [i];
    while (raT.depth[i] > 0) {
        const nx = [...raT.to.subarray(raT.start[i], raT.start[i + 1])].filter(j => j < raT.n);
        i = raT.value[i] === 1 ? nx.find(j => raT.value[j] === -1 && raT.depth[j] === raT.depth[i] - 1) : nx.reduce((a, j) => raT.depth[j] > raT.depth[a] ? j : a, nx[0]);
        if (i === undefined) break;
        raLine.push(i);
    }
    raK = 0; raDraw();
}
function raStep(d) { raK = Math.max(0, Math.min(raLine.length - 1, raK + d)); raDraw(); }
function raDraw() {
    const T = raT, N = T.N, i = raLine[raK], p = T.decode(i), S = Math.floor(320 / N);
    let svg = '<svg viewBox="0 0 ' + (N * S + 30) + ' ' + (N * S + 24) + '" width="' + (N * S + 30) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (let r = 0; r < N; r++) for (let c = 0; c < N; c++) svg += '<rect x="' + (20 + c * S) + '" y="' + ((N - 1 - r) * S) + '" width="' + S + '" height="' + S + '" fill="gray" fill-opacity="' + ((r + c) % 2 ? 0.08 : 0.3) + '"/>';
    const piece = (sq, ch, col) => { const r = Math.floor(sq / N), c = sq % N; svg += '<text x="' + (20 + c * S + S / 2) + '" y="' + ((N - 1 - r) * S + S * 0.72) + '" text-anchor="middle" font-size="' + (S * 0.72) + '" fill="' + col + '">' + ch + '</text>'; };
    piece(p.wk, '♔', 'blue'); piece(p.wq, T.piece === 'Q' ? '♕' : '♖', 'blue'); piece(p.bk, '♚', 'red');
    for (let c = 0; c < N; c++) svg += '<text x="' + (20 + c * S + S / 2) + '" y="' + (N * S + 16) + '" text-anchor="middle" font-size="11" fill="gray">' + 'abcdefgh'[c] + '</text>';
    for (let r = 0; r < N; r++) svg += '<text x="10" y="' + ((N - 1 - r) * S + S / 2 + 4) + '" text-anchor="middle" font-size="11" fill="gray">' + (r + 1) + '</text>';
    document.getElementById('rafig').innerHTML = svg + '</svg>';
    const v = T.value[i], d = T.depth[i], side = p.side === 0 ? 'White' : 'Black';
    const status = v === 0 ? 'drawn (stalemate, the ' + (T.piece === 'Q' ? 'queen' : 'rook') + ' can be taken, or no forced win)' : d === 0 ? 'checkmate' : (v === 1 ? side + ' to move mates in ' + (d + 1) / 2 : side + ' to move is mated in ' + d / 2) + ' move' + ((v === 1 ? (d + 1) / 2 : d / 2) === 1 ? '' : 's');
    document.getElementById('ranote').textContent = T.info + ' Ply ' + raK + ' of ' + (raLine.length - 1) + ': ' + status + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>board <select id="ran"><option>4</option><option>5</option><option>6</option><option>7</option><option selected>8</option></select></label>
  <label>piece <select id="rap"><option value="Q">queen</option><option value="R" selected>rook</option></select></label>
  <button onClick="raBuild()">Build table</button>
  <button onClick="raPlay(raT.deep)">Deepest</button>
  <button onClick="raRandom()">Random position</button>
  <button onClick="raStep(-1)">&larr;</button>
  <button onClick="raStep(1)">&rarr;</button>
  <div id="rafig"></div>
  <p id="ranote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1073/pnas.53.2.244">On the Application of Dynamic Programming to the Determination of Optimal Play in Chess and Checkers</a> - Bellman (1965).</li>',
 '<li>Retrograde Analysis of Certain Endgames - Thompson (1986), ICCA Journal 9.</li>',
 '<li><a rel="external" href="https://doi.org/10.1126/science.1144079">Checkers Is Solved</a> - Schaeffer et al. (2007), with retrograde endgame databases of up to ten pieces.</li>',
]
page('retrograde-analysis/index.html', 'Retrograde Analysis', body, 'cores/retrograde-analysis.js', demo_js, demo_html, 'raBuild();', further)
