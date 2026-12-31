import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You know the rules of a game, but you have no idea how to play it well. A friend asks you which of two moves is better. What can you do?</p>
<p>Try them out. Make the first move, and then let both sides play at random until the game is over. Do that a hundred times and count the wins. Then do the same with the second move. Even clumsy players win more often from a good position.</p>
<p>That is nearly all of it. With one more idea, which is to spend your games where they matter, it beat the best Go players in the world. The program AlphaGo did that in 2016.</p>
<p>It isn't only for games. The same method plans the way of a robot, the timetable of a factory or the next step of a proof. All it needs is that somebody can play the thing through.</p>
<p>Rémi Coulom gave it its name in 2006. In the same year Levente Kocsis and Csaba Szepesvári found the rule at its heart.</p>
<p>I like it because it knows nothing about the game, and it plays well all the same.</p>

<h3 id="two-moves">A Hundred Games for Two Moves</h3>
<p>You have a hundred random games. How do you divide them between move $A$ and move $B$? Fifty each sounds fair. But if $A$ clearly looks better after twenty, why waste thirty more on $B$?</p>
<p>On the other hand, $B$ may only have been unlucky. So you don't want to drop it for ever.</p>
<p>Here is where you stand:</p>
<table class="steps">
<thead><tr><th>move</th><th>games</th><th>won</th><th>share</th><th>bonus</th><th>together</th></tr></thead>
<tbody>
<tr><td>A</td><td>70</td><td>42</td><td>0.60</td><td>0.36</td><td class="result">0.96</td></tr>
<tr><td>B</td><td>30</td><td>12</td><td>0.40</td><td>0.55</td><td>0.95</td></tr>
</tbody>
</table>
<p>$A$ wins much more often. But $B$ has been tried less, so it gets a larger bonus for what you don't know. <b>Play the move with the larger sum.</b> That is $A$ once more. After that the bonus of $A$ is a little smaller, and soon it is $B$'s turn again.</p>
<p>So a good move gets most of the games. A bad one gets a few now and then, and fewer and fewer of them.</p>

<h3 id="the-ucb-rule">Where the Bonus Comes From</h3>
<p>If a move has had $n$ games, and all moves together have had $N$, the bonus is
$$\sqrt{2}\, \sqrt{\frac{\ln N}{n}}.$$</p>
<p>You don't need to remember that. Remember what it does. With every game for this move it shrinks, because you know more. While the others are played it grows, but very slowly. So nobody is forgotten.</p>
<p>The number in front is up to you. A larger one tries more different things, and a smaller one trusts what it has seen.</p>
<p>The same rule helps you to choose between restaurants. Go to the best you know, but give the others a chance now and then.</p>

<h3 id="four-phases">Looking Further Ahead</h3>
<p>So far you look only one move ahead. But your opponent isn't stupid. He will answer with his best move, and you want to know that.</p>
<p>So do the same one step deeper, and then deeper again. Draw a tree of positions. Each one holds how many games went through it and how many were won. Every new game takes four steps:</p>
<ol>
<li><b>Go down.</b> From the top, always take the move with the largest sum.</li>
<li><b>Add one.</b> When you come to a move that nobody has tried, put it into the tree.</li>
<li><b>Play on at random</b> until the game is over.</li>
<li><b>Go back up</b> and correct all the numbers on the way.</li>
</ol>
<img src="img/phases.svg" alt="the same small tree four times, with wins and games at each position: a blue path goes down, a new green position is added, a random game is played from it, and on the way back up the numbers on the path are corrected in red"/>
<p><b>Mind whose move it is.</b> What is a win for you is a loss for him. So in every second row the wins of the other side are counted. Then he chooses what is best for <em>him</em>, and not for you.</p>
<p>After a few thousand games the tree is deep where it matters and shallow everywhere else. Then make the move that has had the most games.</p>

<h3 id="how-good-is-it">How Good Is It?</h3>
<p>With $3{,}000$ games for each move it never lost at noughts and crosses against a perfect player. At Connect Four it won all $20$ games against a random one, with only $500$ games per move. It blocks three in a row and builds double threats. Nobody told it what that is.</p>
<p><b>It gets better with time.</b> You can stop whenever you like and take the best move so far. If you wait longer, it comes closer and closer to perfect play.</p>
<p><b>Its weak side is traps.</b> Suppose that there is one single answer that saves you, and all others lose. Random players hardly ever find it, so the position looks bad although it is good.</p>
<p>That is why strong programs don't play at random. A neural network says which moves are worth trying, and how good a position looks. The search around it is the one you see here.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know about the game:</p>
<ul>
<li><b>Small games.</b> Look at everything and work backwards, as in <a href="../retrograde-analysis/index.html">retrograde analysis</a>. Then you play perfectly.</li>
<li><b>You can say how good a position is</b>, as in chess with its pieces. Then the classical search with that number is hard to beat.</li>
<li><b>You can only play it through.</b> Then take this one.</li>
<li><b>Hidden cards.</b> Be careful. If you bluff, your opponent learns from it. For poker take <a href="../regret-matching/index.html">regret matching</a>.</li>
</ul>
<p>In books the bonus rule is called UCB, and the search with it is UCT. A random game to the end is a playout.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>best_move(position) {
  repeat as long as there is time {
    n <- position                    # 1. go down
    while all moves of n have been tried
          and n isn't the end:
      n <- the child with the largest
           won / games
           + c * sqrt(ln(games of n) / games)

    if n has a move that nobody tried:
      n <- that move, as a new child   # 2. add one

    w <- who wins if both play on      # 3. play on
         at random from n

    for n and everything above it {    # 4. go back
      games <- games + 1
      if w is the one who moved here:
        won <- won + 1     # half for a draw
    }
  }
  return the move with the most games
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Play Connect Four against it. Click a column, and get four in a row before it does. Below the columns you see how many of its random games went to each move, and how many of them it won. Give it only $200$ games, and you have a good chance.</p>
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
    mcDraw('The computer played column ' + (r.move + 1) + ' after ' + it.toLocaleString('en-US') + ' random games (' + ms.toFixed(0) + ' ms). Your move.');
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
    document.getElementById('mcnote').textContent = w === null ? msg : w === 0 ? 'A draw.' : w === mcHuman ? 'You win.' : 'The computer wins.';
}
'''
demo_html = r'''
<div id="demo">
  <label>random games per move <select id="mci"><option>200</option><option>1000</option><option selected>5000</option><option>20000</option></select></label>
  <button onClick="mcNew(true)">New game, you first</button>
  <button onClick="mcNew(false)">New game, computer first</button>
  <div id="mcfig"></div>
  <p id="mcnote"></p>
  <p style="font-size: 0.85em;">You are red, the computer is orange. Below each column: how many random games it played there, and how many of them it won.</p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/11871842_29">Bandit Based Monte-Carlo Planning</a> - Kocsis and Szepesvári (2006), UCT.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-75538-8_7">Efficient Selectivity and Backup Operators in Monte-Carlo Tree Search</a> - Coulom (2007), from the 2006 Computers and Games conference.</li>',
 '<li><a rel="external" href="https://doi.org/10.1023/A:1013689704352">Finite-time Analysis of the Multiarmed Bandit Problem</a> - Auer, Cesa-Bianchi and Fischer (2002), UCB1.</li>',
]
page('monte-carlo-tree-search/index.html', 'Monte Carlo Tree Search', body, 'cores/monte-carlo-tree-search.js', demo_js, demo_html, 'mcNew(true);', further)
