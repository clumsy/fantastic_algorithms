import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have measured the height of the ground at a thousand points and
want to draw the land in between. Join the points into triangles, and
each triangle becomes a flat piece of the surface. But which triangles?
Long thin ones connect places that have little to do with each other.</p>
<p>The Delaunay triangulation avoids them. It is the triangulation in
which no point lies inside the circumcircle of any triangle. Among all triangulations it maximises the smallest angle, so
it avoids thin slivers, which is why meshes for finite-element
simulations, terrain models and interpolation start from it. Its dual is
the Voronoi diagram, which splits the plane into the regions closest to
each point. The Bowyer-Watson algorithm, published independently by
both in 1981, inserts the points one at a time and repairs the
triangulation around each. I'm fond of it because the repair step is a
hole cut out and filled in, with no case analysis at all.</p>

<h3 id="empty-circles">Empty Circles</h3>
<p>Through any three points not on a line there is exactly one circle.
A triangle of the point set is <em>Delaunay</em> if its circle contains
no other point. For points in general position, no four on a circle,
these triangles fit together into a triangulation of the convex hull,
and it is unique. It has $2n - 2 - h$ triangles for $n$ points of which
$h$ lie on the hull:</p>
<img src="img/triangulation.svg" alt="fourteen points with their Delaunay triangulation; the empty circumcircle of one triangle is drawn in blue, and the inner edges of the Voronoi diagram are dashed" style="display: block; width: 65%; margin: 2em auto;"/>
<p>Four points show what the rule does. Take the flat diamond
$(-3, 0), (3, 0), (0, 1), (0, -1)$. Cut it along its long diagonal, and
the circle through the upper three points has its centre at $(0, -4)$ and
radius $5$. The fourth point lies inside, so this cut is not allowed. Cut
it along the short diagonal, and each circle has radius $5/3$ and leaves
the fourth point out. The smallest angle has gone from $18°$ to
$37°$.</p>
<p>Joining the circumcentres of every two triangles that share an edge
gives the Voronoi diagram: a circumcentre is equally far from its three
points and closer to them than to any other, since the circle is
empty.</p>

<h3 id="bowyer-watson">Bowyer-Watson</h3>
<p>Start with one huge triangle around all the points and insert the
points one at a time. A new point $p$ lies inside the circumcircle of
some triangles. Those triangles are no longer Delaunay, and together
they form a star-shaped hole around $p$. Remove them, and join $p$ to
every edge of the hole's boundary. The new triangles are Delaunay, and
the rest were not affected. At the end, drop the triangles that use a
corner of the starting triangle.</p>
<p>Choosing the starting triangle is the subtle part. Far-away corners
seem to work, but a corner at a finite distance can lie inside a
circumcircle of real points and remove a hull triangle; with a corner
$20$ times the size of the input, the demo's tests found missing
triangles. The demo's code puts the three corners at infinity instead,
in three directions, and decides "inside the circle" for a triangle with
infinite corners exactly: its circle is then a half-plane. Each
insertion as written checks every triangle, so the algorithm is $O(n^2)$;
locating the point by walking through the triangulation, with the
points in random order, brings it to $O(n \log n)$ expected.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bowyer_watson(P) {
  T <- { a triangle containing all of P }
  for p in P {
    bad <- triangles of T whose circumcircle contains p
    boundary <- edges that belong to exactly one triangle of bad
    T <- T - bad + { (e, p) for each edge e of boundary }
  }
  return the triangles of T that use no corner of the first triangle
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the points, click to add one, or double-click to remove one.
The triangulation is recomputed as you go; tick the boxes to show the
circumcircles or the edges of the Voronoi diagram between neighbouring
triangles.</p>
'''
demo_js = ESC + r'''

let dlP = [];
function dlRandom(n) {
    dlP.length = 0;
    for (let i = 0; i < n; i++) dlP.push([20 + Math.round(Math.random() * 460), 20 + Math.round(Math.random() * 300)]);
    dlDraw();
}
function dlDraw() {
    const T = dlP.length >= 3 ? delaunay(dlP) : [], circles = document.getElementById('dlcc').checked, vor = document.getElementById('dlvor').checked;
    let svg = '<svg viewBox="0 0 500 340" width="500" style="max-width: 100%; cursor: crosshair; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg" aria-label="points and their Delaunay triangulation"><defs><clipPath id="dlclip"><rect width="500" height="340"/></clipPath></defs><g clip-path="url(#dlclip)">';
    if (vor) voronoiEdges(dlP, T).forEach(([a, b]) => svg += '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '" stroke="blue" stroke-dasharray="4,3"/>');
    T.forEach(([a, b, c]) => {
        svg += '<polygon points="' + [a, b, c].map(i => dlP[i].join(',')).join(' ') + '" fill="none" stroke="black" stroke-width="1.2"/>';
        if (circles) { const cc = circumcircle(dlP[a], dlP[b], dlP[c]); svg += '<circle cx="' + cc.x + '" cy="' + cc.y + '" r="' + Math.sqrt(cc.r2) + '" fill="none" stroke="#999999" stroke-width="0.8"/>'; }
    });
    dlP.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="white" stroke="black" stroke-width="1.5" style="cursor: grab;"/>');
    document.getElementById('dlfig').innerHTML = svg + '</g></svg>';
    document.getElementById('dlnote').textContent = dlP.length + ' points, ' + T.length + ' triangles.';
}
function dlInit() {
    dlRandom(18);
    editable(document.getElementById('dlfig'), { points: dlP, add: true, remove: true, onChange: dlDraw });
}
function dlGrowth() {
    growthChart(document.getElementById('dlgrowth'), { sizes: [250, 1000, 4000],
        make: n => Array.from({ length: n }, () => [Math.random(), Math.random()]),
        methods: [{ name: 'Bowyer-Watson', run: P => delaunay(P).length, order: n => n * n },
                  { name: 'test every triangle', run: P => { let c = 0; const n = P.length; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) { const cc = circumcircle(P[i], P[j], P[k]); let empty = true; for (let m = 0; m < n && empty; m++) if (m !== i && m !== j && m !== k && (P[m][0] - cc.x) ** 2 + (P[m][1] - cc.y) ** 2 < cc.r2) empty = false; if (empty) c++; } return c; }, order: n => n ** 4 }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="dlRandom(18)">Random points</button>
  <label><input type="checkbox" id="dlcc" onchange="dlDraw()" /> circumcircles</label>
  <label><input type="checkbox" id="dlvor" onchange="dlDraw()" /> Voronoi edges</label>
  <div id="dlfig"></div>
  <p id="dlnote"></p>
  <p>The growth chart triangulates $n$ random points with Bowyer-Watson, and by testing every triple of points for an empty circle, which is $O(n^4)$.</p>
  <div id="dlgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/comjnl/24.2.162">Computing Dirichlet Tessellations</a> - Bowyer (1981).</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/comjnl/24.2.167">Computing the n-dimensional Delaunay Tessellation with Application to Voronoi Polytopes</a> - Watson (1981).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapter 9, the randomised incremental algorithm.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - the outline of the triangulation.</li>',
]
page('delaunay/index.html', 'Delaunay Triangulation', body, 'cores/delaunay.js', demo_js, demo_html, 'dlInit(); dlGrowth();', further)
