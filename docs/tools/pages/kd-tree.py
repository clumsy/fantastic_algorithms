import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are looking for the nearest café. You have found one $200$ metres away, and
the river is $300$ metres away. Do you have to look at the cafés on the other
side? No, all of them are further than $300$ metres, and one look at the river has
ruled out half of the city.</p>
<p>This post describes the $k$-d tree of Jon Bentley (1975), a binary tree over points in $k$ dimensions that answers nearest-neighbour and
box queries by skipping most of the points. Each level splits space at the median of one coordinate, cycling through the coordinates, so
the tree cuts space into cells that each hold one point.</p>
<p>Finding the nearest restaurant on a map, matching colours to a palette, looking up
the closest stars, and the neighbour searches inside point-cloud registration and many machine-learning methods all ask this.</p>
<p>I like it
because the search is ordinary recursion plus one inequality, and that inequality also explains exactly why it stops working in high
dimensions.</p>

<h3 id="splitting-at-medians">Splitting at Medians</h3>
<p>Sort the points by $x$, put the median at the root, and build the left subtree from the points to its left and the right subtree from the
points to its right, this time splitting by $y$, then by $z$, and around again. Every split halves the points, so the tree has depth
$\lceil \log_2 (n + 1) \rceil$, and building it takes $O(n \log^2 n)$ with sorting at every level, or $O(n \log n)$ with a linear-time
median.</p>

<h3 id="the-search">The Search</h3>
<p>To find the nearest point to $q$, go down the tree as for an insertion, to the side of each split that contains $q$, and remember the
closest point seen. Then, coming back up, consider the other side of each split: it can only hold a closer point if the splitting line is
closer to $q$ than the best distance so far, and otherwise the whole subtree is skipped.</p>
<p>The $k$ nearest points work the same way, with
the $k$-th best distance as the bound, and a box query visits a subtree only if the box reaches its side of the split:</p>
<img src="img/splits.svg" alt="a k-d tree of 150 points in a square, with vertical and horizontal splitting lines at the medians of the cells; the search for the red query point visits 10 nodes, ends with the blue point as the nearest, and the circle through it crosses only a couple of cells" style="display: block; width: 45%; margin: 2em auto;"/>
<p>For random points in the plane a query visits a few dozen nodes, about $22$ on $20{,}000$ points in the demo's tests, and Friedman,
Bentley and Finkel showed in 1977 that the expected cost is logarithmic in $n$ for any fixed dimension. A point inserted after the tree is
built goes down to a leaf, which keeps the tree correct but unbalances it; trees that change a lot are rebuilt now and then.</p>

<h3 id="the-curse-of-dimensionality">The Curse of Dimensionality</h3>
<p>The pruning test compares the distance to a splitting plane with the distance to the best point. In high dimensions, random points are all
at nearly the same distance from each other, and almost every plane is closer than the nearest neighbour, so almost no subtree is skipped.
On $20{,}000$ uniform points the demo's query visited $22$ nodes in $2$ dimensions, $72$ in $4$, $903$ in $8$, and $19{,}371$ in $16$, which
is nearly all of them. A rule of thumb is that a $k$-d tree helps when $n$ is much larger than $2^k$. Beyond about $20$ dimensions,
embeddings and image descriptors are searched approximately instead, with graphs of near neighbours, quantised cells from <a href="../k-means/index.html">k-means and k-means++</a>, or locality-sensitive hashing, after reducing the dimension where possible.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(points, depth) {
  axis <- depth mod k
  m <- the median of points by coordinate axis
  return node(m, build(points before m, depth + 1), build(points after m, depth + 1))
}

nearest(node, q) {                       # best: the closest point so far
  if node is empty: return
  update best with node.point
  d <- q[axis] - node.point[axis]
  nearest(d < 0 ? node.left : node.right, q)
  if d^2 < |best - q|^2: nearest(d < 0 ? node.right : node.left, q)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the mouse over the points, or click, to search for the nearest one. The tree's splitting lines are grey, the nodes the search visits
are blue, and the line below counts them against the number of points.</p>
'''
demo_js = ESC + r'''

let kdP = [], kdT = null, kdQ = [240, 160];
function kdNew(n) { kdP = Array.from({ length: n }, () => [10 + Math.random() * 460, 10 + Math.random() * 300]); kdT = kdBuild(kdP); kdDraw(); }
function kdDraw() {
    const visited = new Set(), res = kdNearestTrace(kdP, kdT, kdQ, visited);
    let svg = '<svg id="kdsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" aria-label="points with their k-d tree">';
    const lines = (node, x0, x1, y0, y1) => { if (!node) return; const p = kdP[node.i]; if (node.axis === 0) { svg += '<line x1="' + p[0] + '" y1="' + y0 + '" x2="' + p[0] + '" y2="' + y1 + '" stroke="#bbbbbb"/>'; lines(node.left, x0, p[0], y0, y1); lines(node.right, p[0], x1, y0, y1); } else { svg += '<line x1="' + x0 + '" y1="' + p[1] + '" x2="' + x1 + '" y2="' + p[1] + '" stroke="#bbbbbb"/>'; lines(node.left, x0, x1, y0, p[1]); lines(node.right, x0, x1, p[1], y1); } };
    lines(kdT, 0, 480, 0, 320);
    kdP.forEach((p, i) => svg += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (i === res[0] ? 5 : 2.5) + '" fill="' + (i === res[0] ? 'red' : visited.has(i) ? '#2962ff' : 'currentColor') + '"/>');
    svg += '<circle cx="' + kdQ[0] + '" cy="' + kdQ[1] + '" r="' + Math.sqrt(res[1]).toFixed(1) + '" fill="none" stroke="red" stroke-dasharray="3,3"/><circle cx="' + kdQ[0] + '" cy="' + kdQ[1] + '" r="4" fill="darkorange"/>';
    document.getElementById('kdfig').innerHTML = svg + '</svg>';
    document.getElementById('kdnote').textContent = 'The search visited ' + visited.size + ' of ' + kdP.length + ' points; the tree has depth ' + kdDepth(kdT) + '.';
}
// the same search as kdNearest, also recording which nodes it visits
function kdNearestTrace(P, root, q, visited) {
    let best = -1, bd = Infinity;
    const go = node => { if (!node) return; visited.add(node.i); const d = sqd(P[node.i], q); if (d < bd) { bd = d; best = node.i; } const diff = q[node.axis] - P[node.i][node.axis]; go(diff < 0 ? node.left : node.right); if (diff * diff < bd) go(diff < 0 ? node.right : node.left); };
    go(root); return [best, bd];
}
function kdMove(ev) { const svg = document.getElementById('kdsvg'); if (!svg) return; const r = svg.getBoundingClientRect(); kdQ = [(ev.clientX - r.left) * 480 / r.width, (ev.clientY - r.top) * 320 / r.height]; kdDraw(); }
function kdInit() { const f = document.getElementById('kdfig'); f.addEventListener('click', kdMove); f.addEventListener('pointermove', ev => { if (ev.pointerType === 'mouse') kdMove(ev); }); kdNew(300); }
'''
demo_html = r'''
<div id="demo">
  <button onClick="kdNew(50)">50 points</button> <button onClick="kdNew(300)">300 points</button> <button onClick="kdNew(3000)">3,000 points</button>
  <div id="kdfig"></div>
  <p id="kdnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/361002.361007">Multidimensional Binary Search Trees Used for Associative Searching</a> - Bentley (1975), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/355744.355745">An Algorithm for Finding Best Matches in Logarithmic Expected Time</a> - Friedman, Bentley and Finkel (1977), ACM Transactions on Mathematical Software.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-49257-7_15">When Is "Nearest Neighbor" Meaningful?</a> - Beyer, Goldstein, Ramakrishnan and Shaft (1999), ICDT.</li>',
]
page('kd-tree/index.html', 'k-d Trees', body, 'cores/kd-tree.js', demo_js, demo_html, 'kdInit();', further)
