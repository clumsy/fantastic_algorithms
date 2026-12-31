import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have measured at a few places how much rain fell last night. Now somebody asks about a place in between. How much was it there?</p>
<p>The simplest way is to join the places into triangles. Then each place in between lies in one triangle, and you take a mixture of its three corners. But you can draw the triangles in very many ways. Which are the good ones?</p>
<p>Long thin triangles are bad. They join places that have little to do with each other. There is a rule that avoids them wherever possible. It has nothing to do with angles at first glance. It only speaks of circles.</p>
<p>Maps with mountains are made like that, and the shapes in films and games. Engineers who calculate whether a bridge will hold begin with such a net too.</p>
<p>I like it because one short sentence settles everything. No circle may contain a point.</p>

<h3 id="empty-circles">Four Rain Gauges</h3>
<p>Four gauges stand in a flat diamond. West and East are six kilometres apart, North and South only two. In the west and in the east there was hardly any rain, only $2$ and $4$ millimetres. In the north there were $20$ and in the south $18$. You can cut the diamond in two ways:</p>
<img src="img/diamond.svg" alt="the flat diamond twice; left it is cut from west to east, and the large circle through west, north and east contains the south; right it is cut from north to south, and the small circle through north, south and east contains no other point"/>
<table class="steps words">
<thead><tr><th></th><th>cut from west to east</th><th>from north to south</th></tr></thead>
<tbody>
<tr><td>rain in the middle</td><td>3 mm</td><td class="result">19 mm</td></tr>
<tr><td>gauges used for it</td><td>3 km away</td><td class="result">1 km away</td></tr>
<tr><td>smallest angle</td><td>18°</td><td class="result">37°</td></tr>
<tr><td>circle round a triangle</td><td>contains the fourth</td><td class="result">is empty</td></tr>
</tbody>
</table>
<p>The second is clearly better. The gauges next to the middle say $20$ and $18$, so $3$ would be nonsense. And you can tell by the circle. <b>Draw the circle through the three corners of a triangle. If there is another point in it, the triangle is bad.</b></p>
<p>Why does the circle know that? If a triangle is long and flat, its circle is huge. A huge circle nearly always catches somebody.</p>

<h3 id="many">Many Points</h3>
<p>With more points it is the same rule for every triangle. Here are fourteen. The circle of the blue triangle is empty, and so are all the others that aren't drawn:</p>
<img src="img/triangulation.svg" alt="fourteen points joined into triangles; the circle through the three blue points contains no other point"/>
<p>There is always such a net, and nearly always just one. You can't make a mistake by beginning in the wrong place.</p>

<h3 id="bowyer-watson">Another Gauge Comes</h3>
<p>How do you draw it? One point after the other. Suppose the net is finished, and now a new point is added. Which triangles become bad? Exactly those whose circle contains the new point. So:</p>
<ol>
<li>Look for all triangles with the new point in their circle.</li>
<li>Take them out. That leaves a hole with the new point in it.</li>
<li>Join the new point to every corner of the hole.</li>
</ol>
<p>That is all. The new triangles are good again, and the others you needn't even touch.</p>
<p>And how do you begin, with no triangle at all? Put one around everything that is so large that all points lie in it. At the end you take it away again.</p>

<h3 id="voronoi">Who Is Nearest?</h3>
<p>You get a second picture for nothing. Join the middles of the circles of any two triangles that have a side in common. These lines cut the land into areas, one for each gauge. In each area its own gauge is the nearest of all.</p>
<p>So you can see for every village which gauge is responsible for it, or which hospital, or which mobile phone mast. In the demo you can switch these lines on.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Points can be joined in many ways:</p>
<ul>
<li><b>You need values in between, or a net for a surface.</b> Take this.</li>
<li><b>You only want the outline.</b> See <a href="../convex-hull/index.html">a rubber band around the nails</a>.</li>
<li><b>All are to be connected with as little cable as possible.</b> See <a href="../minimum-spanning-tree/index.html">the cheapest net</a>. It is always hidden in this one.</li>
<li><b>Only the two that are closest.</b> See <a href="../closest-pair/index.html">ten thousand ships</a>.</li>
<li><b>The nearest point for one place after the other.</b> See <a href="../kd-tree/index.html">the tree of boxes</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Four points on one circle.</b> At the corners of a square, for example. Then both cuts are good, and you may choose. The program must only be sure to choose one.</p>
<p><b>The large triangle at the beginning.</b> Its corners have to be very far away. If they are only twenty times as far as the points, some triangles are missing at the edge. The demo puts them infinitely far away, and then it is always right.</p>
<p><b>Rounding.</b> If a point lies almost on the circle, the computer may decide wrongly. Two such mistakes together can tear the net.</p>
<p><b>Take the points in random order.</b> If you come from left to right, you get many long triangles in between and have to take them out again.</p>
<p>Boris Delaunay described the net in 1934. Adrian Bowyer and David Watson found the way with the hole in 1981, each on his own. The areas are called Voronoi cells.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>net(points) {
  T <- one huge triangle around all points
  for each point p, in random order {
    bad <- all triangles of T with p in their circle
    rim <- the sides that belong to
           only one triangle of bad
    take the bad ones out of T
    for each side on the rim
      put the triangle of this side and p into T
  }
  take out everything that touches the huge triangle
  return T
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the points, click to add one, or double-click to take one away. The net changes at once. Switch on the circles and look for one that contains a point. Then switch on the areas and move a point slowly. Whose area gets smaller?</p>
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
    let svg = '<svg viewBox="0 0 500 340" width="500" style="max-width: 100%; cursor: crosshair; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg" aria-label="points joined into triangles; drag them, or click to add one"><defs><clipPath id="dlclip"><rect width="500" height="340"/></clipPath></defs><g clip-path="url(#dlclip)">';
    if (vor) voronoiEdges(dlP, T).forEach(([a, b]) => svg += '<line x1="' + a[0] + '" y1="' + a[1] + '" x2="' + b[0] + '" y2="' + b[1] + '" stroke="blue" stroke-dasharray="4,3"/>');
    T.forEach(([a, b, c]) => {
        svg += '<polygon points="' + [a, b, c].map(i => dlP[i].join(',')).join(' ') + '" fill="none" stroke="black" stroke-width="1.2"/>';
        if (circles) { const cc = circumcircle(dlP[a], dlP[b], dlP[c]); svg += '<circle cx="' + cc.x + '" cy="' + cc.y + '" r="' + Math.sqrt(cc.r2) + '" fill="none" stroke="#999999" stroke-width="0.8"/>'; }
    });
    dlP.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="white" stroke="black" stroke-width="1.5" style="cursor: grab;"/>');
    document.getElementById('dlfig').innerHTML = svg + '</g></svg>';
    document.getElementById('dlnote').textContent = dlP.length + ' points and ' + T.length + ' triangle' + (T.length === 1 ? '' : 's') + '.';
}
function dlInit() {
    dlRandom(18);
    editable(document.getElementById('dlfig'), { points: dlP, add: true, remove: true, onChange: dlDraw });
}
function dlGrowth() {
    growthChart(document.getElementById('dlgrowth'), { sizes: [250, 1000, 4000],
        make: n => Array.from({ length: n }, () => [Math.random(), Math.random()]),
        methods: [{ name: 'point by point', run: P => delaunay(P).length, order: n => n * n },
                  { name: 'test every triangle', run: P => { let c = 0; const n = P.length; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) for (let k = j + 1; k < n; k++) { const cc = circumcircle(P[i], P[j], P[k]); let empty = true; for (let m = 0; m < n && empty; m++) if (m !== i && m !== j && m !== k && (P[m][0] - cc.x) ** 2 + (P[m][1] - cc.y) ** 2 < cc.r2) empty = false; if (empty) c++; } return c; }, order: n => n ** 4 }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="dlRandom(18)">Other points</button>
  <label><input type="checkbox" id="dlcc" onchange="dlDraw()" /> circles</label>
  <label><input type="checkbox" id="dlvor" onchange="dlDraw()" /> areas</label>
  <div id="dlfig"></div>
  <p id="dlnote"></p>
  <p>The chart compares it with looking at every three points and their circle.</p>
  <div id="dlgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/comjnl/24.2.162">Computing Dirichlet Tessellations</a> - Bowyer (1981).</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/comjnl/24.2.167">Computing the n-dimensional Delaunay Tessellation with Application to Voronoi Polytopes</a> - Watson (1981).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapter 9, the randomised incremental algorithm.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - the outline of the triangulation.</li>',
]
page('delaunay/index.html', 'Delaunay Triangulation', body, 'cores/delaunay.js', demo_js, demo_html, 'dlInit(); dlGrowth();', further)
