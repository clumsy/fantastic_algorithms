import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You know the rules of a game, but nothing about playing it well. A friend
asks which of two moves is better. You could play each one and finish the
game with random moves, a hundred times over, and count the wins. Even clumsy
players win more often from a good position.</p>
<p>This post describes Monte Carlo tree search (MCTS) with the UCT rule,
a way to choose moves in a game by playing random games and spending
more of them on the moves that look promising. It needs no evaluation
function, only the rules: which moves are legal and who has won. Coulom
named it in 2006, and Kocsis and Szepesvári's UCT gave it a principled
way to balance trying new moves against deepening good ones. It made
computer Go strong for the first time, and with learned networks in
place of random games it is the search inside AlphaGo and AlphaZero.
Outside games it is used for planning in any setting that can be
simulated.</p>
<p>I like it because random,
clueless games, counted carefully, add up to good play.</p>

<h3 id="four-phases">Four Phases</h3>
<p>The search keeps a tree of positions, each with a count of visits
and of wins for the player who moved into it. Every iteration adds one
node:</p>
<ul>
<li><strong>Select.</strong> From the root, repeatedly go to the child
with the largest $\frac{w}{n} + c\sqrt{\frac{\ln N}{n}}$, where $w/n$ is
the child's win rate, $N$ the parent's visits and $c$ a constant,
$\sqrt 2$ by default, until reaching a node with a move not yet tried.</li>
<li><strong>Expand.</strong> Add a child for one untried move.</li>
<li><strong>Simulate.</strong> From there, play uniformly random moves
to the end of the game.</li>
<li><strong>Back up.</strong> Walk back to the root, adding a visit to
each node and a win to those whose move was made by the winner (half a
win for a draw).</li>
</ul>
<img src="img/phases.svg" alt="one iteration on a small tree with wins over visits at each node: select follows a path down by the UCB rule, expand adds one new child, simulate plays a random game from it to a win for the player at the root, and back up adds a visit to each node on the path and a win at depths 1 and 3" style="display: block; width: 92%; margin: 2em auto;"/>
<p>After the budget of iterations, play the root's most visited move;
visits are a steadier measure than win rates of rarely tried moves.</p>

<h3 id="the-ucb-rule">The UCB Rule</h3>
<p>Each node's choice among its children is a multi-armed bandit: every
child is an arm with an unknown win rate, and each visit is a pull. The
UCB1 rule of Auer, Cesa-Bianchi and Fischer (2002) adds to each observed
rate a bonus that shrinks as the arm is tried, so a move is abandoned
only once it has been tried enough to be confidently worse; its total
regret grows only logarithmically.</p>
<p>Say a position has had $100$ visits. Move A won $42$ of its $70$, and
move B won $12$ of its $30$. A scores $0.60 + 0.36 = 0.96$ and B scores
$0.40 + 0.55 = 0.95$. A wins far more often, but it is nearly B's turn again,
because B has been tried so much less.</p>
<p>Kocsis and Szepesvári showed that
applying it at every node of the tree (UCT) makes the win-rate estimates
converge to the minimax values as the number of iterations grows, so
with enough time the search plays perfectly. A larger $c$ explores more
widely; a smaller one deepens the best line sooner.</p>
<p>The demo's code never lost to perfect play at tic-tac-toe with
$3{,}000$ iterations per move, over $20$ games from both sides, all
draws. At Connect Four it takes an immediate win, blocks a three in a
column, sets up a double threat, and with $500$ iterations per move won
all $20$ games against a random player. Pure random playouts have known
weaknesses: they misjudge positions where only one precise line works,
which is why strong programs replace them with learned evaluations or
add domain knowledge to the playouts.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>mcts(root, iterations) {
  repeat iterations times {
    n <- root
    while n is fully expanded and has children:
      n <- child maximising w/v + c * sqrt(ln N / v)
    if n has an untried move m:
      n <- new child of n after m
    s <- random playout from n to the end
    for each node p from n up to root {
      p.v += 1
      p.w += 1 if p's mover won s (1/2 for a draw)
    }
  }
  return the root's most visited move
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can play Connect Four against MCTS: click a column to drop
a disc, and get four in a row horizontally, vertically or diagonally.
After each of its moves the demo shows how many of its iterations went
to each column and the win rate it estimated there.</p>
'''
demo_js = ESC + r'''

let mcS = null, mcHuman = 1, mcStats = null;
function mcNew(humanFirst) {
    mcHuman = humanFirst ? 1 : 2; mcS = C4.start(); mcStats = null;
    if (!humanFirst) mcAI(); else mcDraw('Your move: click a column.');
}
function mcAI() {
    if (C4.winner(mcS) !== null || C4.toMove(mcS) === mcHuman) return;       // not the AI's turn
    const it = +document.getElementById('mci').value, t0 = performance.now(), r = mcts(C4, mcS, it), ms = performance.now() - t0;
    mcS = C4.play(mcS, r.move); mcStats = r.stats;
    mcDraw('MCTS played column ' + (r.move + 1) + ' after ' + it.toLocaleString('en-US') + ' iterations (' + ms.toFixed(0) + ' ms). Your move.');
}
function mcClick(c) {
    if (!mcS || C4.winner(mcS) !== null || C4.toMove(mcS) !== mcHuman || mcS.h[c] >= 6) return;
    mcS = C4.play(mcS, c);
    if (C4.winner(mcS) === null) { mcDraw('Thinking…'); setTimeout(mcAI, 20); } else mcDraw();
}
function mcDraw(msg) {
    const S = 44, s = mcS;
    let svg = '<svg viewBox="0 0 ' + (7 * S + 8) + ' ' + (6 * S + 44) + '" width="' + (7 * S + 8) + '" style="max-width: 100%; cursor: pointer;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    svg += '<rect x="2" y="2" width="' + (7 * S + 4) + '" height="' + (6 * S + 4) + '" rx="6" fill="blue" fill-opacity="0.18" stroke="blue"/>';
    for (let r = 0; r < 6; r++) for (let c = 0; c < 7; c++) {
        const v = s.b[r * 7 + c], cx = 4 + c * S + S / 2, cy = 4 + (5 - r) * S + S / 2;
        svg += '<circle cx="' + cx + '" cy="' + cy + '" r="' + (S / 2 - 4) + '" fill="' + (v === 0 ? 'none' : v === mcHuman ? 'red' : 'darkorange') + '" stroke="gray" stroke-opacity="0.6"' + (r * 7 + c === s.last ? ' stroke-width="3"' : '') + '/>';
    }
    if (mcStats) mcStats.forEach(st => svg += '<text x="' + (4 + st.move * S + S / 2) + '" y="' + (6 * S + 23) + '" text-anchor="middle" font-size="11" fill="gray">' + st.visits + '</text><text x="' + (4 + st.move * S + S / 2) + '" y="' + (6 * S + 38) + '" text-anchor="middle" font-size="11" fill="gray">' + Math.round(100 * st.value) + '%</text>');
    for (let c = 0; c < 7; c++) svg += '<rect x="' + (4 + c * S) + '" y="4" width="' + S + '" height="' + 6 * S + '" fill="transparent" onclick="mcClick(' + c + ')"/>';
    document.getElementById('mcfig').innerHTML = svg + '</svg>';
    const w = C4.winner(s);
    document.getElementById('mcnote').textContent = w === null ? msg : w === 0 ? 'A draw.' : w === mcHuman ? 'You win.' : 'MCTS wins.';
}
'''
demo_html = r'''
<div id="demo">
  <label>iterations per move <select id="mci"><option>200</option><option>1000</option><option selected>5000</option><option>20000</option></select></label>
  <button onClick="mcNew(true)">New game, you first</button>
  <button onClick="mcNew(false)">New game, MCTS first</button>
  <div id="mcfig"></div>
  <p id="mcnote"></p>
  <p style="font-size: 0.85em;">Red: you; orange: MCTS. Below each column: MCTS's visits there and its estimated win rate.</p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/11871842_29">Bandit Based Monte-Carlo Planning</a> - Kocsis and Szepesvári (2006), UCT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-75538-8_7">Efficient Selectivity and Backup Operators in Monte-Carlo Tree Search</a> - Coulom (2007), from the 2006 Computers and Games conference.</li>',
 '<li><a rel="external" href="https://doi.org/10.1023/A:1013689704352">Finite-time Analysis of the Multiarmed Bandit Problem</a> - Auer, Cesa-Bianchi and Fischer (2002), UCB1.</li>',
]
page('monte-carlo-tree-search/index.html', 'Monte Carlo Tree Search', body, 'cores/monte-carlo-tree-search.js', demo_js, demo_html, 'mcNew(true);', further)
