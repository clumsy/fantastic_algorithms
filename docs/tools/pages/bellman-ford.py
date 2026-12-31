import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You change $100$ euros into dollars, those into yen, and the yen back into euros, and now you have $101$. Once more, and it is $102$. Whoever finds such a circle has
found free money. For a computer that looks for the cheapest way it is a trap, since going round once more always seems better. How do you notice it?</p>
<p>Such things happen as soon as a step can give you something back. An electric car charges its battery downhill. A delivery earns money on the way. Then
<a href="../dijkstra/index.html">Dijkstra's Algorithm</a> gives wrong answers, and you need a more patient one.</p>
<p>Lester Ford found it in 1956 and Richard Bellman in 1958. The first routers of the internet used it to find their way.</p>
<p>I like it because it does the same simple thing again and again, and one sentence tells you when to stop.</p>

<h3 id="rounds-of-relaxation">Three Roads and a Downhill</h3>
<p>An electric car wants to go from $s$ to $a$, $b$ and $c$. The numbers say how much battery each road takes. The road from $b$ to $a$ goes downhill and gives $3$
back:</p>
<img src="img/rounds.svg" alt="four places with one-way roads: s to a takes 4, s to b takes 5, b to a gives 3 back, a to c takes 2; the best ways from s in red go to b, then down to a, then to c, and the battery used is 5, 2 and 4" style="display: block; width: 70%; margin: 2em auto;"/>
<p>Write down for each place what you know so far, at first nothing. Then go through the list of all roads, and look at each whether it makes anything better. Do that again and again. The
list happens to be $a \to c$, $b \to a$, $s \to a$, $s \to b$:</p>
<table class="steps">
<thead><tr><th>round</th><th>a</th><th>b</th><th>c</th></tr></thead>
<tbody>
<tr><td>1</td><td>4</td><td>5</td><td></td></tr>
<tr><td>2</td><td class="result">2</td><td>5</td><td>6</td></tr>
<tr><td>3</td><td>2</td><td>5</td><td class="result">4</td></tr>
<tr><td>4</td><td>2</td><td>5</td><td>4</td></tr>
</tbody>
</table>
<p>In the first round you find the direct ways to $a$ and $b$. In the second you find out that it is better to go to $a$ through $b$, because $5 - 3 = 2$. In the third $c$ hears about it. In the
fourth nothing changes, so you are done.</p>
<p><b>Dijkstra's algorithm fails here.</b> It takes the nearest place first, $a$ with $4$, and never looks at it again.</p>

<h3 id="when-to-stop">When Can You Stop?</h3>
<p>As soon as a round changes nothing. But how long can that take?</p>
<p>After the first round every best way with one road is right. After the second, every best way with two roads is right, because its first part was right before. So it goes on. With four places a way has
at most three roads, or it would visit a place twice. So after three rounds everything is right. <b>In general $V$ places need at most $V - 1$ rounds.</b></p>
<p>The order of the list matters for the time but not for the result. If $s \to b$ came first, then $b \to a$ and then $a \to c$, one round would do.</p>
<p><b>You can skip most of the work.</b> A road can only help if the place where it starts has just become better. So keep a list of those places and look only at their
roads. On random maps that was $22\%$ of the work.</p>

<h3 id="negative-cycles">Free Money</h3>
<p>Now build one more road, from $c$ to $b$, that takes nothing. Go from $b$ down to $a$, on to $c$ and back to $b$. That is $-3 + 2 + 0 = -1$. Each time round you have more in the battery than
before.</p>
<p><b>Do one more round than you need.</b> If something still gets better in round $4$, there is such a circle. It is called a negative cycle. Then "the best way" makes no sense, because you can always
go round once more.</p>
<p><b>Where is it?</b> Remember for each place where you came from. Start at one that got better in the last round, and go back four times. By then you are surely in the circle. Go on until you
are at the same place again.</p>
<p><b>Changing money is the same thing.</b> There you multiply and don't add. The logarithm turns one into the other. Give every exchange the number
$-\log(\text{rate})$, and a circle that wins money is a negative cycle. In the demo you can look for one in a table of rates.</p>

<h3 id="appointments">Appointments</h3>
<p>The walls have to be up at least $3$ days before the roof is built, and the roof has to come at most $5$ days after the walls. Is there a plan that keeps to all such rules?</p>
<p>Each rule says how much later one thing may be than another. Make a road of it. "The roof at most $5$ days after the walls" is a road from the walls to the roof with $5$. "The
walls at least $3$ days before the roof" is one from the roof to the walls with $-3$. Then let the algorithm run.</p>
<p>If it finds a negative cycle, the rules contradict each other. The circle even shows you which ones. If not, the distances are a plan.</p>

<h3 id="potentials">Making Numbers Positive</h3>
<p>If you need the ways from every place to every other, run this algorithm once and a faster one after that. The trick is to change the numbers so that none is negative and the best ways stay the
same.</p>
<p><b>Think of height.</b> Give every place a height $h$, and give every road $h$ of its start on top and take away $h$ of its end. On a longer way everything in between cancels out. So all ways from $a$ to $b$ change by the same
amount, and the best one stays the best. If you take the distances of this algorithm as heights, no road is negative any more. Then use Dijkstra's algorithm.</p>
<p>This is Johnson's algorithm, from 1977. <a href="../min-cost-flow/index.html">Minimum-Cost Flow</a> does the same.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on your numbers:</p>
<ul>
<li><b>No number is negative:</b> <a href="../dijkstra/index.html">Dijkstra's Algorithm</a>. It looks at every road once, and this one up to $V - 1$ times. In general it takes
$O(V E)$ steps.</li>
<li><b>Some are negative,</b> or you want to know whether there is a circle: this one.</li>
<li><b>From everywhere to everywhere, and few places:</b> <a href="../floyd-warshall/index.html">Floyd-Warshall</a>. It can deal with negative numbers too.</li>
</ul>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bellman_ford(roads, s) {
  dist(v) <- infinity for all v
  dist(s) <- 0
  repeat V - 1 times {
    for each road u -> v of length w {
      if dist(u) + w &lt; dist(v) {
        dist(v) <- dist(u) + w
        parent(v) <- u
      }
    }
    if nothing has changed: return dist
  }
  # one more round
  if a road still makes dist(v) better {
    v <- go back from v by parent, V times
    # v is in a negative cycle now
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the car. The second button adds the road from $c$ to $b$. Under it you can look for free money in a table of exchange
rates.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function bfRun() {
    const { names, E } = gdParse(document.getElementById('bfedges').value, true), out = document.getElementById('bfout');
    if (!names.length || E.some(e => !isFinite(e[2]))) { out.textContent = 'Write roads as "from to number", with commas between them.'; return; }
    const s = Math.max(0, names.indexOf(document.getElementById('bfs').value.trim())), r = bellmanFord(names.length, E, s), mi = minusInfinity(names.length, E, s);
    const onCycle = new Set(), cyc = r.negativeCycle || [];
    for (let i = 0; i < cyc.length; i++) { const a = cyc[i], b = cyc[(i + 1) % cyc.length]; onCycle.add(E.findIndex(([u, v]) => u === a && v === b)); }
    const tree = new Set(); if (!r.negativeCycle) r.parent.forEach((p, v) => { if (p >= 0) tree.add(E.findIndex(([u, x, w]) => u === p && x === v && r.dist[p] + w === r.dist[v])); });
    const label = (x, v) => x + ' ' + (mi[v] === -Infinity ? '−∞' : mi[v] === Infinity ? '∞' : mi[v]);
    out.innerHTML = gdDraw(names.map(label), E, { directed: true, edgeLabel: i => E[i][2], edgeColor: i => onCycle.has(i) ? 'red' : tree.has(i) ? 'blue' : E[i][2] < 0 ? 'darkorange' : 'gray' }) +
        '<p>' + (r.negativeCycle ? 'There is a negative cycle: <b>' + cyc.map(v => escapeHtml(names[v])).join(' → ') + ' → ' + escapeHtml(names[cyc[0]]) + '</b>. Once round makes ' + cyc.reduce((a, v, i) => a + Math.min(...E.filter(([x, y]) => x === v && y === cyc[(i + 1) % cyc.length]).map(e => e[2])), 0) + ', so there is no best way to the places marked −∞.' : 'The best ways from ' + escapeHtml(names[s]) + ' are blue. It took ' + r.rounds + ' round' + (r.rounds === 1 ? '' : 's') + '. Roads that give something back are orange.') + '</p>';
}
function bfArb() {
    const rows = document.getElementById('bfrates').value.trim().split('\n').map(l => l.trim().split(/\s+/)), out = document.getElementById('bfaout');
    const names = rows[0], rates = rows.slice(1).map(r => r.slice(1).map(Number));
    if (rates.length !== names.length || rates.some(r => r.length !== names.length || r.some(x => !(x > 0)))) { out.textContent = 'In the first row the names of the currencies, then one row for each: its name, and what you get for one of it.'; return; }
    const a = findArbitrage(names, rates);
    out.textContent = a ? 'Yes: ' + a.cycle.join(' → ') + ' → ' + a.cycle[0] + ' turns 1 into ' + a.product.toFixed(4) + '.' : 'No. In every circle you lose something, or at best you get back what you had.';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bfedges" rows="3" cols="60">a c 2, b a -3, s a 4, s b 5</textarea><br/>
  <label>start <input id="bfs" size="4" value="s"/></label>
  <button onClick="bfRun()">Find the ways</button>
  <button onClick="document.getElementById('bfedges').value='a c 2, b a -3, s a 4, s b 5, c b 0';document.getElementById('bfs').value='s';bfRun()">One more road</button>
  <div id="bfout"></div>
  <textarea id="bfrates" rows="4" cols="40">USD EUR GBP JPY
USD 1 0.92 0.79 151
EUR 1.09 1 0.86 165
GBP 1.27 1.17 1 192
JPY 0.0066 0.0061 0.0052 1</textarea><br/>
  <button onClick="bfArb()">Is there free money?</button>
  <p id="bfaout"></p>
</div>'''
further = [
 '<li>On a Routing Problem - Bellman (1958), Quarterly of Applied Mathematics 16, pages 87-90.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321992.321993">Efficient Algorithms for Shortest Paths in Sparse Networks</a> - Johnson (1977), the reweighting.</li>',
]
page('bellman-ford/index.html', 'Bellman-Ford and Negative Cycles', body, 'cores/bellman-ford.js', demo_js, demo_html, 'bfRun(); bfArb();', further)
