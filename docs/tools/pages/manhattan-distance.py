import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You stand at the corner of $1$st Street and $1$st Avenue, and you want to go to $4$th Street and $5$th Avenue. You can't fly over the houses. So you walk three blocks one way and four the other, seven in all.</p>
<p>In which order you turn doesn't matter. It is always seven. This is how far things are apart in a city like Manhattan, and that is where the name comes from.</p>
<p>It is also the way in which wires run on a chip, how a warehouse robot drives between shelves, and how people compare long lists of numbers.</p>
<p>Now a question. Which two of a million corners are the farthest apart? You would think that you have to compare all pairs. But four numbers are enough.</p>
<p>I like it because you turn the city by $45°$, and the hard questions become easy ones.</p>

<h3 id="four-signs">Four Corners</h3>
<p>Take four corners. For each one, write down the sum and the difference of its two numbers:</p>
<table class="steps">
<thead><tr><th>corner</th><th>x</th><th>y</th><th>x + y</th><th>x &minus; y</th></tr></thead>
<tbody>
<tr><td>A</td><td>1</td><td>1</td><td>2</td><td>0</td></tr>
<tr><td>B</td><td>4</td><td>5</td><td>9</td><td>&minus;1</td></tr>
<tr><td>C</td><td>2</td><td>6</td><td>8</td><td class="result">&minus;4</td></tr>
<tr><td>D</td><td>6</td><td>2</td><td>8</td><td class="result">4</td></tr>
<tr><td>largest minus smallest</td><td></td><td></td><td>7</td><td class="result">8</td></tr>
</tbody>
</table>
<p>The larger of the two results is $8$. So the farthest pair is $C$ and $D$. Check it: from $2$ to $6$ and from $6$ to $2$, that is $4 + 4 = 8$.</p>
<p><b>You never compared two corners with each other.</b> You only looked for the largest and the smallest number in two columns. For a million corners that is one walk through the list.</p>

<h3 id="why-it-works">Why Two Columns Are Enough</h3>
<p>Suppose that you go to the right and up. Then the distance is just how much $x + y$ has grown. If you go to the right and down, it is how much $x - y$ has grown. The other two directions are the same, only backwards.</p>
<p>So one of the two columns gives you the distance. And the other one? It gives you less, because there one part is subtracted from the other. <b>That is why you may always take the larger one.</b></p>
<p>From $A$ to $B$, $x + y$ goes from $2$ to $9$, and $x - y$ goes from $0$ to $-1$. The larger change is $7$, and that is the walk from the beginning.</p>

<h3 id="turning-the-city">Turn the City</h3>
<p>Now draw every corner again, but with $x + y$ and $x - y$ as its new place. The city is turned by $45°$ and stretched a little:</p>
<img src="img/rotate.svg" alt="left: all places that are one unit away on foot form a diamond; right: after the turn they form a square with upright sides"/>
<p>All places that you can reach on foot in ten minutes form a diamond. After the turn they form a square. <b>And squares are easy.</b> Whether a place is in a square, you see with two comparisons.</p>
<p>So the question "how many cafés are at most $500$ metres away on foot?" becomes "how many points are in this square?" For that there are fast methods, such as <a href="../prefix-sums/index.html">prefix sums</a>.</p>

<h3 id="the-spanning-tree">Joining All Houses With Cable</h3>
<p>You want to join a thousand houses with cable, along the streets, and use as little as possible. That is a <a href="../minimum-spanning-tree/index.html">minimum spanning tree</a>. But there are half a million possible cables. Do you need to look at all of them?</p>
<p>No. Cut the world around each house into eight slices, like a cake. In each slice only the nearest house matters:</p>
<img src="img/octants.svg" alt="a blue house in the middle and eight slices around it, divided by dashed lines; a red line goes to the nearest house in each slice"/>
<p>Why? Say house $P$ is the nearest in this slice, and $Q$ is another house in it. Then it is never further from $P$ to $Q$ than from you to $Q$. So join yourself to $P$, and let $P$ care about $Q$.</p>
<p>Each house has at most eight such neighbours, and each cable is found from both ends. So a thousand houses have at most $4{,}000$ cables to look at, and not half a million. To find them you need no more than sorting and one sorted list.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>There are many shortest ways.</b> If you have to turn three times to the right and four times up, there are $35$ of them. Any program that draws the way must choose one.</p>
<p><b>One-way streets, rivers and parks</b> spoil everything. Then you need a real map and <a href="../dijkstra/index.html">Dijkstra</a>. But this distance is still a good first guess, because the real way is never shorter.</p>
<p><b>You may walk diagonally?</b> A king on a chessboard may. For him only the larger of the two numbers counts, and that is exactly the distance after the turn.</p>
<p><b>To turn back</b>, add the two new numbers and halve the result. That gives $x$ again. Half of the turned places have no corner in the old city, so check for that.</p>
<p>In books the distance is called $L_1$, and the king's is $L_\infty$ or the Chebyshev distance.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>farthest(corners) {
  a <- largest x + y, minus smallest x + y
  b <- largest x - y, minus smallest x - y
  return the larger of a and b
}

turn(x, y) = (x + y, x - y)

join_all(houses) {
  C <- no cables
  repeat 4 times {              # two slices each
    sort the houses by x + y
    waiting <- a list sorted by y
    for each house h in this order {
      each w in waiting that has h in its slice:
        add the cable w-h to C
        take w out of waiting
      put h into waiting
    }
    mirror the city, for the next slices
  }
  return the minimum spanning tree of C
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose how many houses there are. You see the shortest cable that joins them all, along the streets, and the two houses that are the farthest apart in red. The line below says how few cables the program had to look at.</p>
'''
demo_js = ESC + r'''

let mhP = [];
function mhDraw() {
    const P = mhP, M = manhattanMST(P), F = farthestPair(P), W = 480, H = 320;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="random points with their Manhattan spanning tree">';
    M.tree.forEach(([i, j]) => { const [a, b] = [P[i], P[j]]; svg += '<polyline points="' + a[0] + ',' + a[1] + ' ' + b[0] + ',' + a[1] + ' ' + b[0] + ',' + b[1] + '" fill="none" stroke="blue" stroke-width="1.6"/>'; });
    const [a, b] = [P[F.i], P[F.j]];
    svg += '<polyline points="' + a[0] + ',' + a[1] + ' ' + b[0] + ',' + a[1] + ' ' + b[0] + ',' + b[1] + '" fill="none" stroke="red" stroke-width="2" stroke-dasharray="6,4"/>';
    P.forEach(p => svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="3" fill="currentColor"/>');
    svg += '<circle cx="' + a[0] + '" cy="' + a[1] + '" r="5" fill="red"/><circle cx="' + b[0] + '" cy="' + b[1] + '" r="5" fill="red"/>';
    document.getElementById('mhfig').innerHTML = svg + '</svg>';
    document.getElementById('mhnote').textContent = P.length + ' houses need ' + M.weight.toLocaleString('en-US') + ' of cable. The program looked at ' + M.candidates.toLocaleString('en-US') + ' cables, out of ' + (P.length * (P.length - 1) / 2).toLocaleString('en-US') + '. The two red houses are ' + F.d + ' apart.';
}
function mhNew(n) { mhP = Array.from({ length: n }, () => [10 + Math.floor(Math.random() * 460), 10 + Math.floor(Math.random() * 300)]); mhDraw(); }
function mhGrowth() {
    growthChart(document.getElementById('mhgrowth'), { sizes: [500, 1000, 2000],
        make: n => Array.from({ length: n }, () => [Math.floor(Math.random() * 1e6), Math.floor(Math.random() * 1e6)]),
        methods: [{ name: 'octant sweep', run: P => manhattanMST(P).weight, order: n => n * Math.log2(n) },
                  { name: 'Prim on all pairs', run: P => manhattanMSTPrim(P), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="mhNew(20)">20 houses</button> <button onClick="mhNew(80)">80 houses</button> <button onClick="mhNew(300)">300 houses</button>
  <div id="mhfig"></div>
  <p id="mhnote"></p>
  <div id="mhgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/geometry/manhattan-distance.html">Manhattan Distance</a> - cp-algorithms (e-maxx): the farthest pair, the rotation and the spanning tree.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/geometry/ManhattanMST.h">ManhattanMST.h</a> - the KTH contest notebook\'s octant sweep, which this code follows.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(83)90045-5">On Computing All North-East Nearest Neighbors in the L1 Metric</a> - Guibas and Stolfi (1983), Information Processing Letters: the octant sweep.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0020-0190(01)00232-0">Efficient Minimum Spanning Tree Construction without Delaunay Triangulation</a> - Zhou, Shenoy and Nicholls (2002), Information Processing Letters.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0130013">On Steiner Minimal Trees with Rectilinear Distance</a> - Hwang (1976), SIAM Journal on Applied Mathematics: the spanning tree is within 3/2 of the rectilinear Steiner tree.</li>',
]
page('manhattan-distance/index.html', 'Manhattan Distance: Farthest Pairs and Spanning Trees', body, 'cores/manhattan-distance.js', demo_js, demo_html, 'mhNew(80); mhGrowth();', further)
