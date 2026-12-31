import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>It has snowed. Four villages are joined by five roads, and the snow plough hasn't got much time. It should clear only as many roads as are needed so that everybody can get everywhere. For four villages that is three roads. How many ways are there to choose them?</p>
<p>With five roads you can write them all down. With forty villages there are more ways than anybody could ever write. And yet you can find out how many there are, with a small table and a little arithmetic.</p>
<p>What is it good for? For example, to know how many ways a net of cables can fail and still hold together. Or how important a single road is. Is it in every one of these plans, or only in a few?</p>
<p>I like it because you count something without looking at a single one.</p>

<h3 id="four-villages">Four Villages</h3>
<p>They are called A, B, C and D. The roads go once around, and one more goes across from A to C. There are ten ways to choose three of five roads. Two of them don't work, because the three roads form a triangle and leave one village out. So there are <b>eight</b> plans:</p>
<img src="img/diamond.svg" alt="four villages A, B, C and D in a square with a road across from A to C, and below it the eight plans with three blue roads each"/>
<p>Now the same with a table. In each row stands a village. Where it meets itself, write how many roads it has. Where two villages have a road between them, write $-1$. Everywhere else is a $0$:</p>
<table class="steps">
<thead><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th></tr></thead>
<tbody>
<tr><td>A</td><td>3</td><td>−1</td><td>−1</td><td>−1</td></tr>
<tr><td>B</td><td>−1</td><td>2</td><td>−1</td><td>0</td></tr>
<tr><td>C</td><td>−1</td><td>−1</td><td>3</td><td>−1</td></tr>
<tr><td>D</td><td>−1</td><td>0</td><td>−1</td><td>2</td></tr>
</tbody>
</table>
<p>Then strike out one village, say A, with its row and its column. What is left is a table with three rows.</p>

<h3 id="calculate">Work It Out by Hand</h3>
<p>Bring the table into the shape of stairs, as when you <a href="../gauss-jordan/index.html">solve equations</a>. Take the row of B and add half of it to the row of C. Then the $-1$ at the front of C disappears, and the $3$ becomes $2.5$. With C and D you do the same:</p>
<table class="steps">
<thead><tr><th></th><th>B</th><th>C</th><th>D</th></tr></thead>
<tbody>
<tr><td>B</td><td class="result">2</td><td>−1</td><td>0</td></tr>
<tr><td>C</td><td>0</td><td class="result">2.5</td><td>−1</td></tr>
<tr><td>D</td><td>0</td><td>0</td><td class="result">1.6</td></tr>
</tbody>
</table>
<p>For D it was $2 - \frac{1}{2.5} = 1.6$. Now multiply the numbers on the stairs:</p>
<p>$$2 \cdot 2.5 \cdot 1.6 = 8.$$</p>
<p>That is the right number. It also comes out if you strike out B, C or D. For forty villages it is about twenty thousand small sums, and a computer does them at once.</p>

<h3 id="the-theorem">Why Does It Work?</h3>
<p>Take the road from A to B. In every plan it is either cleared or not. So the plans fall into two piles.</p>
<ul>
<li><b>It isn't cleared.</b> Then act as if it weren't there. In the table B now has one road less, $1$ in place of $2$. That gives $3$ plans.</li>
<li><b>It is cleared.</b> Then A and B belong together, like a single village. So B is struck out as well. What is left is $3 \cdot 2 - 1 = 5$ plans.</li>
</ul>
<p>And $3 + 5 = 8$. So the number of plans falls into two parts. The number from the table does just the same. If you make the $2$ in it out of $1$ and $1$, the result falls into the same two parts. And in both of them there is one road or one village less.</p>
<p>So you can go on like this until there is hardly anything left, and there it is easy to see. That is why the table and the counting always agree.</p>

<h3 id="variants">What Else It Can Tell You</h3>
<p>With small changes you learn more:</p>
<ul>
<li><b>How important is a road?</b> Of the eight plans five use the road from A to B. If a road is in all of them, it is a bridge, and without it the net falls apart.</li>
<li><b>Two roads between the same villages.</b> Then write $-2$, and count both of them. It still works.</li>
<li><b>One-way streets.</b> Count only the roads that arrive at a village, and strike out the one where the plough begins.</li>
</ul>
<p>There is also a surprise. If each road is a wire with the same resistance, the whole net has a resistance of $\frac58$ between A and B. That is exactly the share of the plans that use this road.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know about the plans:</p>
<ul>
<li><b>How many are there?</b> Take this.</li>
<li><b>Which is the shortest or the cheapest?</b> Then you don't have to count. See <a href="../minimum-spanning-tree/index.html">the cheapest net</a>.</li>
<li><b>Give me one of them at random, each with the same chance.</b> For that there is a <a href="../wilson/index.html">walk without a goal</a>.</li>
<li><b>Everybody is joined with everybody.</b> Then you don't need a table. With $n$ villages there are $n^{n-2}$, and a <a href="../prufer-code/index.html">short code</a> shows why.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't forget to strike one out.</b> In the full table each row adds up to $0$. Then $0$ always comes out, and that tells you nothing.</p>
<p><b>The numbers get huge.</b> With thirty villages that are all joined, there are $30^{28}$ plans. Decimal numbers can't hold that exactly. Calculate with fractions, with very long whole numbers or with remainders.</p>
<p><b>A road from a village to itself</b> is never needed. Leave it out.</p>
<p><b>If the result is 0,</b> the villages don't hang together at all.</p>
<p>Gustav Kirchhoff found it in 1847, when he was working out how electric current spreads in a net of wires. In books such a plan is called a spanning tree, and the number from the table is a determinant.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>how_many_plans(villages, roads) {
  T <- table full of zeros
  for each road between u and v {
    T[u][u] <- T[u][u] + 1
    T[v][v] <- T[v][v] + 1
    T[u][v] <- T[u][v] - 1
    T[v][u] <- T[v][u] - 1
  }
  strike out one village, row and column
  bring T into the shape of stairs
  return the numbers on the stairs, multiplied
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each pair of letters is a road. The number on a road says in what share of the plans it is, and the thicker it is drawn, the more there are. Take out the road <code>a c</code>. How many plans are left? Then hang a village on with a single road. Why does it say 1.00 there?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function mtRandom() {
    const n = 9, out = new Set();
    for (let v = 1; v < n; v++) out.add(Math.floor(Math.random() * v) + ' ' + v);
    for (let i = 0; i < 7; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(Math.min(u, v) + ' ' + Math.max(u, v)); }
    document.getElementById('mtedges').value = [...out].join(', ');
    mtRun();
}
function mtRun() {
    const { names, E } = gdParse(document.getElementById('mtedges').value, true), out = document.getElementById('mtout'), n = names.length;
    if (n > 40) { out.textContent = 'At most 40 villages, please.'; return; }
    if (E.some(e => !Number.isInteger(e[2]) || e[2] < 0)) { out.textContent = 'The third number says how many roads there are, so it must be a whole number, 0 or more.'; return; }
    const total = countSpanningTrees(n, E), mod = countSpanningTreesMod(n, E), share = E.length <= 60 ? edgeShares(n, E) : null;
    out.innerHTML = gdDraw(names, E, {
        edgeColor: i => share && share[i] > 0 ? 'blue' : 'gray',
        edgeLabel: i => share ? (E[i][0] === E[i][1] ? '' : share[i].toFixed(2)) : (E[i][2] !== 1 ? E[i][2] : ''),
    }) +
        '<p>' + (total === 0n ? 'The villages don’t hang together, so there is no plan.' : (total === 1n ? 'There is only one plan.' : 'There are ' + total.toLocaleString('en-US') + ' plans.') + (total > 1000000n ? ' Divided by ' + P.toLocaleString('en-US') + ' that leaves ' + mod.toLocaleString('en-US') + '.' : '')) + '</p>';
    if (share) {                                  // thickness by share
        const paths = out.querySelectorAll('svg > path');
        let k = 0;
        // loops are drawn as circles, not paths, so they take no path index
        E.forEach((e, i) => { if (e[0] === e[1]) return; const p = paths[k++]; if (p && share[i] > 0) { p.setAttribute('stroke-width', (1 + 4 * share[i]).toFixed(2)); p.setAttribute('stroke-opacity', (0.35 + 0.65 * share[i]).toFixed(2)); } });
    }
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mtedges" rows="3" cols="40" style="max-width: 100%;" aria-label="the roads">a b, b c, c d, d a, a c</textarea><br/>
  <button onClick="mtRun()">Count</button>
  <button onClick="mtRandom()">Other villages</button>
  <div id="mtout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/andp.18471481202">Ueber die Auflösung der Gleichungen, auf welche man bei der Untersuchung der linearen Vertheilung galvanischer Ströme geführt wird</a> - Kirchhoff (1847).</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/S030500410002449X">The Dissection of Equilateral Triangles into Equilateral Triangles</a> - Tutte (1948), with the directed version.</li>',
]
page('matrix-tree/index.html', 'Matrix-Tree Theorem', body, 'cores/matrix-tree.js', demo_js, demo_html, 'mtRun();', further)
