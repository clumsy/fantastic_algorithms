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
<p>This post describes the Floyd-Warshall algorithm, which finds the
shortest paths between every pair of vertices in $O(V^3)$ time with three
nested loops and a $V \times V$ table. It allows negative edges and
detects negative cycles. Robert Floyd published it in 1962, and Stephen
Warshall's 1962 algorithm for the transitive closure, which pairs reach
each other, is the same loop over booleans. For dense graphs of a few
hundred or thousand vertices it is usually the fastest way to get all
distances, and the simplest. <a href="../chinese-postman/index.html">Chinese Postman Problem</a> uses it to price every pairing of odd vertices.</p>
<p>I like it
because the order of the loops is the whole idea: put the intermediate
vertex outermost and it works; put it anywhere else and it does not.</p>

<h3 id="allowing-one-more-stop">Allowing One More Stop</h3>
<p>Number the vertices $1$ to $V$. Let $D_k[i][j]$ be the length of the
shortest path from $i$ to $j$ whose intermediate vertices are all among
the first $k$. With no stops allowed, $D_0$ is the edge weights, $0$ on the
diagonal and $\infty$ where there is no edge. Allowing vertex $k$ as well
either does not help, or the best path goes through $k$ once and splits
there into two paths that only use the first $k - 1$:
$$D_k[i][j] = \min\big(D_{k-1}[i][j],\; D_{k-1}[i][k] + D_{k-1}[k][j]\big).$$
After $V$ steps every vertex is allowed and $D_V$ holds all shortest
distances. Step $k$ never changes row $k$ or column $k$, because
$D[k][k] = 0$, so one table can be updated in place:</p>
<img src="img/matrices.svg" alt="a four-vertex directed graph on a, b, c, d and its distance matrices D0 to D4; at each step the row and column of the newly allowed vertex are shaded and the entries that improve are red, ending with all distances, such as a to d 6 through b and c" style="display: block; width: 95%; margin: 2em auto;"/>
<p>To recover the paths, keep $\text{next}[i][j]$, the first step of a best
path from $i$ to $j$. Set it to $j$ for each edge, and when going through $k$
improves $i \to j$, set it to $\text{next}[i][k]$. A path is then read off
one step at a time, $O(\text{length})$ per query.</p>

<h3 id="negative-weights">Negative Weights</h3>
<p>Negative edges need no special care: the recurrence never assumed
otherwise. A negative cycle shows up as a negative entry on the diagonal,
$D[i][i] &lt; 0$. Every pair $i, j$ with some vertex $k$ on a negative cycle,
$i$ reaching $k$ and $k$ reaching $j$, has no shortest path, only
$-\infty$. With $V$ runs of <a href="../bellman-ford/index.html">Bellman-Ford and Negative Cycles</a>
the same answer costs $O(V^2 E)$, which for dense graphs is $O(V^4)$. On
sparse graphs Johnson's reweighting, one Bellman-Ford and then
Dijkstra from every vertex, beats both.</p>

<h3 id="the-same-loop-elsewhere">The Same Loop Elsewhere</h3>
<p>The proof only uses that "go through $k$" combines two halves and "keep
the better" compares alternatives. Replace $+$ and $\min$ by other
operations with the same algebra and the loop computes other things:</p>
<ul>
<li><em>Reachability</em>: "or" and "and" over booleans gives Warshall's
transitive closure. Stored as bitsets, row $i$ absorbs row $k$ with $V/32$
word operations, so a $2{,}000$-vertex closure took $0.2$ seconds.</li>
<li><em>Widest paths</em>: $\max$ and $\min$ over capacities gives, for every
pair, the path whose narrowest edge is as wide as possible, the most
bandwidth or the heaviest truck.</li>
<li><em>Counting and regular expressions</em>: with matrices of
probabilities it sums over paths, and with sets of strings it turns an
automaton into a regular expression, Kleene's construction.</li>
</ul>
<p>The demo's code matched Bellman-Ford from every vertex on $1{,}500$ random
graphs, including the $-\infty$ pairs of the $58$ graphs with negative
cycles. Every reconstructed path had the reported length, and the closure
and widest paths matched brute force. $400$ dense vertices took about $0.1$
seconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>floyd_warshall(D) {                 # D[i][j] = edge weight, 0 on the diagonal, infinity otherwise
  for k in 1..V                     # k outermost: the newly allowed stop
    for i in 1..V
      for j in 1..V
        if D[i][k] + D[k][j] < D[i][j] {
          D[i][j] <- D[i][k] + D[k][j]
          next[i][j] <- next[i][k]
        }
  negative cycle iff some D[i][i] < 0
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit a weighted directed graph, see the table of all
distances, and click a cell to draw its path.</p>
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
        '<p>' + msg + (fwSel && fwWrong(fwSel[0], fwSel[1]) ? 'For ' + nm(fwSel[0]) + ' → ' + nm(fwSel[1]) + ' it found ' + (path ? path.map(nm).join(' → ') + ', length ' + fwR.D[fwSel[0]][fwSel[1]] : 'no way at all') +
            ', and not ' + fwPath(fwTrue.next, fwSel[0], fwSel[1]).map(nm).join(' → ') + ', length ' + fwTrue.D[fwSel[0]][fwSel[1]] + '. This pair was finished before the parts of that way were known.' :
        fwSel ? (path ? 'Shortest path ' + nm(fwSel[0]) + ' → ' + nm(fwSel[1]) + ': ' + path.map(nm).join(' → ') + ', length ' + fwR.D[fwSel[0]][fwSel[1]] + '.' : fwR.negative ? '' : nm(fwSel[1]) + ' cannot be reached from ' + nm(fwSel[0]) + '.') : 'Click a cell for its path.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="fwedges" rows="3" cols="60">a b 3, a d 7, b a 8, b c 2, c a 5, c d 1, d a 2</textarea><br/>
  <button onClick="fwRun()">All pairs</button>
  <button onClick="document.getElementById('fwedges').value='a b 4, b c -2, c d -1, d b 2, a e 1, e d 3';fwRun()">With a negative cycle</button>
  BREAK_IT
  <div id="fwout"></div>
</div>'''.replace('BREAK_IT', break_it('fwbreak', 'fwBreak()', 'for k, for i, for j', 'for i, for j, for k'))
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/367766.368168">Algorithm 97: Shortest Path</a> - Floyd (1962).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321105.321107">A Theorem on Boolean Matrices</a> - Warshall (1962), the transitive closure.</li>',
]
page('floyd-warshall/index.html', 'Floyd-Warshall All-Pairs Shortest Paths', body, 'cores/floyd-warshall.js', demo_js, demo_html, 'fwRun(); fwPick(0, 3);', further)
