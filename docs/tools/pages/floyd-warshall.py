import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
from breakit import break_it
body = r'''
<h3 id="introduction">Introduction</h3>
<p>At the back of a road atlas is a table with the distance between any two
cities. How do you fill it in? Start with the direct roads. Then ask for every
pair whether it is shorter to go through Amsterdam. Then whether it is shorter
through Berlin, then Cologne, and so on. Once every city has had its turn, the
table is right.</p>
<p>That is the whole algorithm. It is three loops, one inside the other. Robert Floyd published it in 1962. In the
same year Stephen Warshall used these loops to find out who can reach whom, and Bernard Roy had done that in France in 1959 already.</p>
<p>It gives you all the distances at once. For a few hundred places with many roads between them it is hard to beat.</p>
<p>I like it because the order of the loops is the whole idea. Put the stop into the outermost loop, and it works. Put it
anywhere else, and it doesn't.</p>

<h3 id="four-towns">Four Towns</h3>
<p>There are four towns, $a$, $b$, $c$ and $d$, with one-way roads between them. The numbers are hours. The direct road from $b$ to
$a$ takes $8$. Is there a faster way?</p>
<p>The first table knows only the direct roads. You start in the town of the row and go to the town of the column. Where it says
$\infty$ there is no road. Then $a$ is allowed as a stop, then $b$ as well, then $c$ and then $d$:</p>
<img src="img/matrices.svg" alt="four towns with the one-way roads a to b 3, a to d 7, b to a 8, b to c 2, c to a 5, c to d 1 and d to a 2, and five tables of all distances: without a stop, and with the stops a, then a and b, then a, b and c, then all; the row and the column of the new stop are blue and what gets better is red; from b to a it takes 8, 8, 8, 7 and at last 5 hours" style="display: block; width: 95%; margin: 2em auto;"/>
<p><b>How does a table change?</b> Look at the one where $a$ is allowed. From $d$ to $a$ it takes $2$ hours, and from $a$ to $b$ it takes
$3$. So you get from $d$ to $b$ in $5$ hours, and before there was no way at all. What gets better is red. You only ever add a number from the
blue column to one from the blue row.</p>
<p>In the last table every town has had its turn. From $b$ to $a$ it takes $5$ hours and not $8$.</p>

<h3 id="why-one-stop-at-a-time-is-enough">Why One Stop at a Time Is Enough</h3>
<p>The best way from $b$ to $a$ is $b, c, d, a$. It has two stops. How can you find it when you only try one at a time? Follow this
pair through the five tables:</p>
<table class="steps">
<thead><tr><th>stops</th><th>best way</th><th>hours</th></tr></thead>
<tbody>
<tr><td>none</td><td>b a</td><td>8</td></tr>
<tr><td>a</td><td>b a</td><td>8</td></tr>
<tr><td>a, b</td><td>b a</td><td>8</td></tr>
<tr><td>a, b, c</td><td>b c a</td><td>7</td></tr>
<tr><td>all</td><td>b c d a</td><td class="result">5</td></tr>
</tbody>
</table>
<p>When it is the turn of $d$, the table already knows that you get from $b$ to $d$ in $3$ hours. That this way goes through $c$ doesn't
matter any more. From $d$ to $a$ it takes $2$ hours, and $3 + 2 = 5$ is less than $7$.</p>
<p><b>No way is ever missed.</b> Take the best way between any two towns. One of its stops has its turn last. By then the
part before it and the part after it are in the table, because all of their stops have had their turn. Now the two are joined.</p>
<p><b>In general</b> number the places from $1$ to $V$. Let $D_k[i][j]$ be the length of the best way from $i$ to $j$ when only the first $k$
places are allowed as stops. Then
$$D_k[i][j] = \min\big(D_{k-1}[i][j],\; D_{k-1}[i][k] + D_{k-1}[k][j]\big).$$
You don't have to keep all of these tables. One is enough, and you write over it. In the turn of $k$ the row and the column of $k$ stay as they
are, because from $k$ to $k$ it takes $0$.</p>

<h3 id="the-order-of-the-loops">The Order of the Loops</h3>
<p>What if the stop is in the innermost loop? Then you take one pair after the other, and try all the stops for it at once.</p>
<p><b>Try it with $b$ and $a$.</b> This pair comes early. Through $c$ it takes $2 + 5 = 7$ hours. Through $d$ you can't tell, because
no way from $b$ to $d$ is known yet. So you write down $7$ and go on to the next pair. A moment later you find the way from $b$ to $d$, but
nobody asks for $b$ and $a$ again.</p>
<p>With the stop in the outermost loop, every pair is asked again for every stop.</p>

<h3 id="the-way-itself">The Way Itself</h3>
<p>The table says how long it takes, but not where to go. So keep a second table with the next town on the way. For $b$ to $a$ it
says $a$ at first. When the way through $d$ turns out to be faster, it begins like the way from $b$ to $d$. So copy what is written there,
which is $c$.</p>
<p>To read off a way, ask again and again. From $b$ to $a$, go to $c$. From $c$ to $a$, go to $d$. From $d$ to $a$, go to $a$.</p>

<h3 id="negative-weights">Negative Roads</h3>
<p>Now count how much of its battery an electric car uses, and not the hours. A road down a mountain gives something back, so its number is
negative. Nothing in the loops has to change for that.</p>
<p><b>But you must not win by driving in circles.</b> The way from a place to itself should cost $0$. If the table says less, there is a round
trip that pays. You could do it again and again, so no way that leads past it is ever the best. This is called a
negative cycle, and you find it on the diagonal of the table.</p>

<h3 id="what-it-costs">What It Costs</h3>
<p>With four towns there are $4 \cdot 4 \cdot 4 = 64$ questions. With $400$ there are $64$ million, and they take about a tenth of a second.
With $4{,}000$ it is a thousand times as much. In general it takes $O(V^3)$ steps, however many roads there are.</p>
<p><b>If there are few roads,</b> run <a href="../dijkstra/index.html">Dijkstra's Algorithm</a> from every place, and you are done sooner. It can't
deal with negative roads, but one run of <a href="../bellman-ford/index.html">Bellman-Ford</a> can change the numbers so that none is
negative and the best ways stay the same. This is Johnson's algorithm.</p>
<p>In the <a href="../chinese-postman/index.html">Chinese Postman Problem</a> you need exactly such a table, to see which streets are best
walked twice.</p>

<h3 id="the-same-loop-elsewhere">The Same Loop Elsewhere</h3>
<p>The loop joins two parts and keeps what is better. What "join" and "better" mean is up to you:</p>
<ul>
<li><b>Who can reach whom?</b> Write yes and no into the table. There is a way through a stop if both parts are a yes. A computer can do
$32$ of these at once, and then $2{,}000$ places take a fifth of a second.</li>
<li><b>How heavy may a truck be?</b> Every road has a bridge that carries so many tons. Two parts together carry as much as the weaker one, and
the better way is the one that carries more.</li>
<li><b>Which words lead from one state to another?</b> Now the table holds patterns, and to join two you write one behind the other. The
loop turns an automaton into a regular expression. This is Kleene's construction.</li>
</ul>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># D[i][j]: the direct road, 0 from i to i,
#          infinity if there is none
# next[i][j]: j, if there is a road
floyd_warshall(D, next) {
  # the stop comes first
  for k in 1..V
    for i in 1..V
      for j in 1..V
        if D[i][k] + D[k][j] < D[i][j] {
          D[i][j] <- D[i][k] + D[k][j]
          next[i][j] <- next[i][k]
        }
  # some D[i][i] < 0: a negative cycle
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the four towns. Click a number in the table to see the way, or write
down roads of your own.</p>
<p>Then <em>break it</em>: put the stop into the innermost loop. The three lines
are the same, only in another order. Will all of the table be wrong, or some of
it, or nothing?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let fwG = null, fwR = null, fwTrue = null, fwSel = null;
const fwWrong = (i, j) => fwR !== fwTrue && fwR.D[i][j] - fwTrue.D[i][j] > 1e-9;      // sums of decimals may differ in the last digit
function fwRun() {
    const { names, E } = gdParse(document.getElementById('fwedges').value, true), out = document.getElementById('fwout');
    if (!names.length || E.some(e => !isFinite(e[2]))) { out.textContent = 'Edges as "from to weight", separated by commas.'; return; }
    fwG = { names, E }; fwR = fwTrue = floydWarshall(names.length, E); fwSel = null;
    if (document.getElementById('fwbreak').checked && !fwTrue.negative) fwR = floydWarshallBroken(names.length, E);
    fwDraw();
}
function fwBreak() {                             // keep the chosen pair, but once broken go to the first wrong one
    const sel = fwSel; fwRun();
    if (!fwG) return;
    const all = fwG.names.flatMap((_, i) => fwG.names.map((_, j) => [i, j]));
    fwSel = all.find(([i, j]) => fwWrong(i, j)) || sel; fwDraw();
}
function fwPick(i, j) { fwSel = [i, j]; fwDraw(); }
function fwDraw() {
    const { names, E } = fwG, n = names.length, M = withMinusInfinity(n, E), nm = v => escapeHtml(names[v]), show = v => (v === Infinity ? '∞' : v === -Infinity ? '−∞' : v);
    let path = null; if (fwSel && !fwR.negative) path = fwPath(fwR.next, fwSel[0], fwSel[1]);
    const on = new Set(); if (path) for (let k = 1; k < path.length; k++) on.add(E.findIndex(([u, v, w]) => u === path[k - 1] && v === path[k] && w === Math.min(...E.filter(e => e[0] === u && e[1] === v).map(e => e[2]))));
    let tbl = '<table style="border-collapse: collapse; font-size: 0.85em;"><tr><td></td>' + names.map(x => '<td style="padding: 0 0.5em; color: gray;">' + escapeHtml(x) + '</td>').join('') + '</tr>';
    for (let i = 0; i < n; i++) tbl += '<tr><td style="color: gray; padding-right: 0.5em;">' + nm(i) + '</td>' + M[i].map((v, j) => '<td onclick="fwPick(' + i + ',' + j + ')" style="cursor: pointer; text-align: center; padding: 0 0.5em;' + (fwSel && fwSel[0] === i && fwSel[1] === j ? ' outline: 2px solid var(--link);' : '') + (v === -Infinity ? ' color: red;' : '') + '">' + (fwWrong(i, j) ? '<s>' + show(fwR.D[i][j]) + '</s> <b>' + show(v) + '</b>' : show(v)) + '</td>').join('') + '</tr>';
    tbl += '</table>';
    const broken = document.getElementById('fwbreak').checked, wrong = M.flatMap((r, i) => r.filter((_, j) => fwWrong(i, j))).length;
    const msg = fwTrue.negative ? 'Negative cycle: the red entries have no shortest path. ' + (broken ? 'There is nothing to compare then, so this is the right table. ' : '') :
        !broken ? '' : wrong ? '<b>' + wrong + ' of ' + n * n + ' entries ' + (wrong === 1 ? 'is' : 'are') + ' wrong</b>: struck out, with the right number beside ' + (wrong === 1 ? 'it' : 'them') + '. ' : 'No harm this time: every entry is right. ';
    document.getElementById('fwout').innerHTML = gdDraw(names, E, { directed: true, edgeLabel: i => E[i][2], edgeColor: i => on.has(i) ? 'red' : 'gray' }) + tbl +
        '<p>' + msg + (fwSel && fwWrong(fwSel[0], fwSel[1]) ? 'For ' + nm(fwSel[0]) + ' → ' + nm(fwSel[1]) + ' the table says ' + (path ? fwR.D[fwSel[0]][fwSel[1]] : 'that there is no way') +
            '. The best is ' + fwPath(fwTrue.next, fwSel[0], fwSel[1]).map(nm).join(' → ') + ', length ' + fwTrue.D[fwSel[0]][fwSel[1]] + '. This pair was finished before the parts of that way were known.' :
        fwSel ? (path ? 'Shortest path ' + nm(fwSel[0]) + ' → ' + nm(fwSel[1]) + ': ' + path.map(nm).join(' → ') + ', length ' + fwR.D[fwSel[0]][fwSel[1]] + '.' : fwR.negative ? '' : nm(fwSel[1]) + ' cannot be reached from ' + nm(fwSel[0]) + '.') : 'Click a number to see the way.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="fwedges" rows="3" cols="60">a b 3, b c 2, c d 1, d a 2, a d 7, b a 8, c a 5</textarea><br/>
  <button onClick="fwRun()">All pairs</button>
  <button onClick="document.getElementById('fwedges').value='a b 4, b c -2, c d -1, d b 2, a e 1, e d 3';fwRun()">With a negative cycle</button>
  BREAK_IT
  <div id="fwout"></div>
</div>'''.replace('BREAK_IT', break_it('fwbreak', 'fwBreak()', 'for k, for i, for j', 'for i, for j, for k'))
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/367766.368168">Algorithm 97: Shortest Path</a> - Floyd (1962).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321105.321107">A Theorem on Boolean Matrices</a> - Warshall (1962), the transitive closure.</li>',
]
page('floyd-warshall/index.html', 'Floyd-Warshall All-Pairs Shortest Paths', body, 'cores/floyd-warshall.js', demo_js, demo_html, 'fwRun(); fwPick(1, 0);', further)
