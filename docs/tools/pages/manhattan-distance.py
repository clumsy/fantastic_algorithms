import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>From the corner of $1$st Street and $1$st Avenue you want to get to $4$th
Street and $5$th Avenue. You can't fly over the houses, so you walk three
blocks one way and four the other, seven in all. Which two of a million
corners are furthest apart? You don't have to compare them all. Four numbers
are enough.</p>
<p>This post describes three tricks for the Manhattan distance $|x_1 - x_2| + |y_1 - y_2|$, the distance
along a street grid: the farthest pair of $n$ points in $O(n)$, a rotation by $45°$ that turns it into the
Chebyshev distance $\max(|dx|, |dy|)$, and the minimum spanning tree of $n$ points under it in $O(n \log n)$,
from at most $4n$ candidate edges instead of all $n(n-1)/2$.</p>
<p>Manhattan distance measures travel along a
street grid and the length of wires on a chip, where wires run only horizontally and vertically. The
spanning tree is the first step in approximating the rectilinear Steiner tree that routes a net of pins.</p>
<p>I
like these because the absolute values, which look like they make everything harder, split into a handful
of linear cases.</p>

<h3 id="four-signs">Four Signs</h3>
<p>For any numbers, $|a| + |b| = \max(a + b,\ a - b,\ -a + b,\ -a - b)$. So the Manhattan distance between $p$ and $q$
is the largest of $\pm(s_p - s_q)$ and $\pm(t_p - t_q)$, where $s = x + y$ and $t = x - y$. The farthest pair
is therefore the larger of two spreads: the largest $s$ minus the smallest $s$, and the same for $t$. Four
passes, or one, over the points, instead of comparing every pair. For
$(1, 1)$ and $(4, 5)$, $s$ goes from $2$ to $9$ and $t$ from $0$ to $-1$. The
larger change is $7$, the distance. The same identity works in $d$ dimensions
with $2^{d-1}$ sign patterns.</p>
<p>It also says that the map $(x, y) \mapsto (x + y,\ x - y)$ turns Manhattan distance into Chebyshev
distance: $|dx| + |dy| = \max(|ds|, |dt|)$. The points within distance $r$ of a centre, a diamond, become
an axis-parallel square. Questions about diamonds become questions about boxes, which sorting and
<a href="../prefix-sums/index.html">Prefix Sums and Difference Arrays</a> handle. For example, counting the points within Manhattan
distance $r$ of a query is a rectangle count after the rotation.</p>
<img src="img/rotate.svg" alt="left: the points at Manhattan distance 1 from a centre form a diamond; right: after the map to x + y, x minus y they form an axis-parallel square, the points at Chebyshev distance 1" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="the-spanning-tree">The Spanning Tree</h3>
<p>Split the plane around a point $p$ into eight octants, by the two axes and the two diagonals. Within one
octant, any two points $q$ and $q'$ satisfy $|q - q'| \le \max(|p - q|, |p - q'|)$, with Manhattan
distance. So if $q$ is the nearest point to $p$ in that octant, the edge from $p$ to any other point $q'$ of the
octant is the longest edge of the triangle $p\,q\,q'$, and the cycle property of
<a href="../minimum-spanning-tree/index.html">Minimum Spanning Trees: Kruskal, Prim and Borůvka</a> lets it be dropped. Only the nearest
neighbour in each octant can be needed: at most $8n$ edges, and $4n$ by symmetry, since the edge from $p$ to
its neighbour in one octant is the edge from that neighbour to $p$ in the opposite octant.</p>
<img src="img/octants.svg" alt="a blue point with the plane around it split into eight octants by dashed lines along the axes and diagonals; a red edge goes to the nearest other point in each octant" style="display: block; width: 55%; margin: 2em auto;"/>
<p>One sweep finds, for every point, its nearest neighbour in the octant between the positive $x$ axis
and the diagonal $y = x$.</p>
<p>Visit the points in increasing order of $x + y$.
For $i$ in that octant of $j$, both $dx$ and $dy$ are non-negative, so their distance is
$(x_i + y_i) - (x_j + y_j)$, and the first point to arrive in $j$'s octant is its nearest one there. Keep, in a
map ordered by $y$, the points still looking for that neighbour. Each new point $i$ is the nearest such neighbour of every waiting point $j$ that
lies below it with $y_i - y_j \le x_i - x_j$, which puts $i$ in that octant of $j$. Those are consecutive in the map, so they are removed and
their edges recorded, and $i$ joins the map. Reflecting the points between sweeps covers the other three octant
pairs. Kruskal's algorithm on the candidates finishes the tree. The demo's code matched Prim's algorithm on all
pairs for $1{,}500$ random point sets, many with ties and repeated points, with at most $3.87n$ candidates.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>farthest_pair(P) {
  return max(max(x + y) - min(x + y), max(x - y) - min(x - y))
}

manhattan_mst(P) {
  E <- empty
  repeat 4 times {
    sort the points by x + y
    S <- empty map from -y to a point
    for each point i in that order {
      for j in S from key -y_i upwards {
        if y_i - y_j > x_i - x_j: stop
        add edge (i, j) with weight |dx| + |dy| to E; remove j from S
      }
      S[-y_i] <- i
    }
    reflect every point: swap x and y, or negate x, alternately
  }
  return <a href="../minimum-spanning-tree/index.html">kruskal</a>(E)                        # |E| <= 4n
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a number of random points. The drawing shows the Manhattan spanning tree, drawn with right-angled
edges as a router would lay them, and the farthest pair in red.</p>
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
    document.getElementById('mhnote').textContent = P.length + ' points: the tree has total length ' + M.weight.toLocaleString('en-US') + ', found from ' + M.candidates.toLocaleString('en-US') + ' candidate edges instead of ' + (P.length * (P.length - 1) / 2).toLocaleString('en-US') + '. The farthest pair is ' + F.d + ' apart.';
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
  <button onClick="mhNew(20)">20 points</button> <button onClick="mhNew(80)">80 points</button> <button onClick="mhNew(300)">300 points</button>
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
