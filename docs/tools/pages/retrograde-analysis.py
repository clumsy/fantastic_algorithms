import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>There are seven stones on the table. We take turns, and each of us takes one or two. Whoever can't take any more has lost. Do you want to begin?</p>
<p>You could try out everything that may happen. For seven stones that is possible. But for chess nobody has ever managed it, because there are far too many games.</p>
<p>It is much easier <b>from the end</b>. When there are no stones left, it is clear who has lost. From there go back one step, then another one. For each number of stones you soon know who wins, and you never have to try anything twice.</p>
<p>In this way computers have worked out every chess position with up to seven pieces. For these positions a computer knows the best move and how many moves it still takes. In draughts the whole game was solved like that in 2007.</p>
<p>I like it because you turn the time round, and a game that seemed impossible to see through becomes a simple list.</p>

<h3 id="seven-stones">Seven Stones</h3>
<p>Ask for each number of stones what happens to whoever has to take next. With 0 stones he has lost. With 1 or 2 he takes them all, and the other one has lost:</p>
<table class="steps words">
<thead><tr><th>stones</th><th>whoever is next</th><th>because</th></tr></thead>
<tbody>
<tr><td>0</td><td class="result">loses</td><td>there is nothing left to take</td></tr>
<tr><td>1</td><td>wins</td><td>takes one and leaves 0</td></tr>
<tr><td>2</td><td>wins</td><td>takes two and leaves 0</td></tr>
<tr><td>3</td><td class="result">loses</td><td>leaves 2 or 1, and both are good for the other</td></tr>
<tr><td>4</td><td>wins</td><td>takes one and leaves 3</td></tr>
<tr><td>5</td><td>wins</td><td>takes two and leaves 3</td></tr>
<tr><td>6</td><td class="result">loses</td><td>leaves 5 or 4</td></tr>
<tr><td>7</td><td>wins</td><td>takes one and leaves 6</td></tr>
</tbody>
</table>
<p>So yes, begin, and take one. Whatever the other one does after that, you can always leave him 3 and then 0.</p>

<h3 id="labelling-backwards">Two Rules Are Enough</h3>
<p>The table shows how it always works:</p>
<ul>
<li><b>One good move is enough to win.</b> If from here you can get to a position in which the other one loses, you win. Make that move.</li>
<li><b>To lose, all your moves have to be bad.</b> If each of them leads to a position in which the other one wins, there is nothing you can do.</li>
</ul>
<p>Now do that backwards. Begin with all positions in which the game is over and lost. Every position from which you get there with one move is won. Then look at those from which you get only to won ones. They are lost. And so on, step by step.</p>
<p>For each position you remember how many of its moves are still open. If one of them turns out to be bad, count one down. When nothing is left, it is lost. So each move is looked at only once, even if there are millions.</p>
<p>And because you go back step by step, you also know <b>how long it still takes</b>. Whoever wins wants it to be over soon, and whoever loses wants to hold out as long as possible.</p>

<h3 id="draws">And If Neither of Them Wins?</h3>
<p>In many games you can go back and forth for ever. Two kings alone on a chessboard could walk around for all eternity.</p>
<p>With this method that takes care of itself. Such positions are simply never reached from the end. When nothing new comes any more, <b>everything that is left over is a draw</b>. Nobody can force anything there.</p>

<h3 id="chess-endgames">King and Rook Against King</h3>
<p>That is the first ending everybody learns in chess. There are three pieces and 64 squares, so together with whose turn it is $2 \cdot 64 \cdot 64 \cdot 64 = 524{,}288$ positions. For a computer that is little. The demo works out all of them in less than a second, only from the rules.</p>
<p>The result is that White always wins, and it never takes more than 16 moves. How long it takes at most depends on where the black king stands:</p>
<img src="img/krk.svg" alt="a chessboard with a number on each square, how many moves it takes at most if the black king stands there; in the corners it is 12, and in the middle up to 16"/>
<p>In the corner it is quickest. For that is where he has to go in the end anyway.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many positions the game has:</p>
<ul>
<li><b>So few that all of them fit into memory.</b> Take this. Afterwards you can play perfectly.</li>
<li><b>Too many, as in chess with all the pieces.</b> Then look only a few moves ahead. Or <a href="../monte-carlo-tree-search/index.html">play very many games at random</a> and see what goes well.</li>
<li><b>Several piles of stones at once.</b> Then you needn't look at all piles together. See <a href="../sprague-grundy/index.html">a number for each pile</a>.</li>
<li><b>A puzzle for one player.</b> Then nobody plays against you, and it is simply the shortest way. See the <a href="../fifteen-puzzle/index.html">fifteen puzzle</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Whose turn it is belongs to the position.</b> The same stones may be won for one and lost for the other.</p>
<p><b>No moves doesn't always mean lost.</b> In chess the king may be unable to move without being attacked. Then it is a draw. So look closely who has lost at the end.</p>
<p><b>Going backwards you need the moves the other way round.</b> From where can one have come here? That is often harder to write down than the ordinary moves. If there is enough memory, first go through all of them forwards and turn them round.</p>
<p><b>Rules that depend on the past.</b> In chess it is a draw if nothing is taken for fifty moves. That can't be seen from the position.</p>
<p>Richard Bellman suggested it for chess in 1965. In the 1980s Ken Thompson worked out many endings with it, and some turned out quite different from what had been in the books for a hundred years.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>solve(game) {
  for each position p
    open[p] <- how many moves there are from p
  known <- all positions in which whoever is next
           has lost already, with length 0
  for each p in known, also those that come later
    for each q from which one move leads to p
      if q has no result yet {
        if p is lost
          q is won, length of p + 1, add q to known
        else {
          open[q] <- open[q] - 1
          if open[q] = 0
            q is lost, length of p + 1, add it too
        }
      }
  whatever has no result now is a draw
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>All positions with a king and a rook against a king are being worked out. Then you see the one that takes longest. Go through it with the arrows. Both sides always play the best move. Try it with a queen, or begin with a position at random. How long does it take then?</p>
'''
demo_js = ESC + r'''

let raT = null, raLine = [], raK = 0;
function raBuild() {
    const N = +document.getElementById('ran').value, piece = document.getElementById('rap').value, t0 = performance.now();
    raT = kingsEndgame(N, piece);
    const ms = performance.now() - t0;
    let deep = -1, legal = 0, won = 0;
    for (let i = 0; i < raT.n; i += 2) if (raT.legal[i]) { legal++; if (raT.value[i] === 1) { won++; if (deep < 0 || raT.depth[i] > raT.depth[deep]) deep = i; } }
    raT.info = 'There are ' + legal.toLocaleString('en-US') + ' positions in which it is White’s turn, and ' + (won === legal ? 'all' : won.toLocaleString('en-US')) + ' of them are won. Working out everything took ' + ms.toFixed(0) + ' ms.';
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
    piece(p.wk, '♔', 'blue'); piece(p.wq, T.piece === 'Q' ? '♕' : '♖', 'blue'); piece(p.bk, '♚', 'darkorange');
    for (let c = 0; c < N; c++) svg += '<text x="' + (20 + c * S + S / 2) + '" y="' + (N * S + 16) + '" text-anchor="middle" font-size="11" fill="gray">' + 'abcdefgh'[c] + '</text>';
    for (let r = 0; r < N; r++) svg += '<text x="10" y="' + ((N - 1 - r) * S + S / 2 + 4) + '" text-anchor="middle" font-size="11" fill="gray">' + (r + 1) + '</text>';
    document.getElementById('rafig').innerHTML = svg + '</svg>';
    const v = T.value[i], d = T.depth[i], side = p.side === 0 ? 'White' : 'Black';
    const status = v === 0 ? 'It is ' + side + '’s turn, and it will be a draw' : d === 0 ? 'Checkmate' : 'It is ' + side + '’s turn, and ' + (v === 1 ? 'White wins in ' + (d + 1) / 2 : 'Black loses in ' + d / 2) + ' move' + ((v === 1 ? (d + 1) / 2 : d / 2) === 1 ? '' : 's');
    document.getElementById('ranote').textContent = status + '. This is step ' + raK + ' of ' + (raLine.length - 1) + '. ' + T.info;
}
'''
demo_html = r'''
<div id="demo">
  <label>board <select id="ran"><option>4</option><option>5</option><option>6</option><option>7</option><option selected>8</option></select></label>
  <label>piece <select id="rap"><option value="Q">queen</option><option value="R" selected>rook</option></select></label>
  <button onClick="raBuild()">Work it out</button>
  <button onClick="raPlay(raT.deep)">The longest</button>
  <button onClick="raRandom()">Any position</button>
  <button onClick="raStep(-1)" aria-label="back">&larr;</button>
  <button onClick="raStep(1)" aria-label="on">&rarr;</button>
  <div id="rafig"></div>
  <p id="ranote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1073/pnas.53.2.244">On the Application of Dynamic Programming to the Determination of Optimal Play in Chess and Checkers</a> - Bellman (1965).</li>',
 '<li>Retrograde Analysis of Certain Endgames - Thompson (1986), ICCA Journal 9.</li>',
 '<li><a rel="external" href="https://doi.org/10.1126/science.1144079">Checkers Is Solved</a> - Schaeffer et al. (2007), with retrograde endgame databases of up to ten pieces.</li>',
]
page('retrograde-analysis/index.html', 'Retrograde Analysis', body, 'cores/retrograde-analysis.js', demo_js, demo_html, 'raBuild();', further)
