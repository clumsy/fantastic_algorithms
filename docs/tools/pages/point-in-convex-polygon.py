import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A field is fenced by a hundred thousand posts, and it has no dents. Is
the sheep inside? You could check every stretch of the fence. Or you stand
at one post, look towards the sheep, and find the single stretch that lies
in that direction.</p>
<p>That takes $O(\log n)$ time for a convex polygon with $n$ corners, and
no preprocessing beyond having them in counter-clockwise order. The general test for any polygon,
counting how often a ray crosses the edges as in <a href="../polygon-area/index.html">Polygon Area and Point in Polygon</a>, looks at every
edge. A convex polygon is a fan of triangles around any one corner, and
the wedges of the fan are sorted by angle, so a binary search finds the
one wedge that could contain the point and a single cross product
decides. Many queries against one big convex region, such as a convex
hull built once, the feasible region of a small linear program, or a
Minkowski difference in collision detection, all ask this. I like it
because convexity turns a geometric question into a binary search
over an array.</p>

<h3 id="a-fan-of-wedges">A Fan of Wedges</h3>
<p>Fix the first corner $P_0$. The rays from $P_0$ through the other
corners $P_1, \dots, P_{n-1}$ turn counter-clockwise in order, since the
polygon is convex, and cut it into the triangles
$P_0 P_i P_{i+1}$. A point $q$ outside the angle between the first ray
and the last is outside. Otherwise, the sign of the cross product
$(P_i - P_0) \times (q - P_0)$ says whether $q$ is left or right of the ray
through $P_i$, and it changes sign only once along the sequence: so
binary search for the last ray with $q$ on its left. That leaves one
wedge $P_0 P_i P_{i+1}$, and $q$ is inside the polygon exactly when it is
on the inner side of the edge $P_i P_{i+1}$.</p>
<img src="img/fan.svg" alt="an eleven-sided convex polygon cut into a fan of triangles from corner P0; three rays tried by the binary search are drawn red and numbered, and the wedge containing the query point q is shaded, with its far edge in blue" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="the-boundary">The Boundary</h3>
<p>With integer coordinates every test is an exact cross product, and
points on the boundary need care: on the far edge of the wedge the final
cross product is zero, and on the two edges at $P_0$ the first and last
rays' products are zero. The code returns $1$ inside, $0$ on the boundary
and $-1$ outside, and the tests compare all three against the
edge-by-edge test on $3000$ random polygons with points placed on
corners and edges as well as at random. A polygon with $100{,}000$
corners takes at most $18$ comparisons.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
cross(a, b, c) = (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x)   # > 0: c left of a -> b

locate(P[0..n-1], q) {              # P convex, counter-clockwise
  if q is right of ray P0 P1 or left of ray P0 P(n-1): outside
  lo <- 1; hi <- n - 1
  while hi - lo > 1 {
    mid <- (lo + hi) / 2
    if q is left of (or on) ray P0 P(mid): lo <- mid else hi <- mid
  }
  c <- cross(P(lo), P(lo+1), q)
  return inside if c > 0, boundary if c = 0 (or on the edges at P0), outside if c < 0
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the mouse over the polygon or click to place the query point; the
fan, the rays the binary search tries, and the answer update. The growth
chart answers $n$ queries against a polygon with $n$ corners, by binary
search and by checking every edge.</p>
'''
demo_js = ESC + r'''

let pcP = [], pcQ = [240, 160];
function pcDraw() {
    const P = pcP, o = P[0], flip = ([x, y]) => [x, -y], Pm = P.map(flip), qm = flip(pcQ), tried = [];
    const res = locate(Pm, qm, s => { if (s.mid >= 0) tried.push(s.mid); });
    let lo = 1, hi = P.length - 1;
    while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (cross(Pm[0], Pm[mid], qm) >= 0) lo = mid; else hi = mid; }
    const inFan = !(cross(Pm[0], Pm[1], qm) < 0 || cross(Pm[0], Pm[P.length - 1], qm) > 0);
    let svg = '<svg id="pcsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a convex polygon; click to place the point">';
    for (let i = 1; i + 1 < P.length; i++) svg += '<polygon points="' + [o, P[i], P[i + 1]].map(p => p.join(',')).join(' ') + '" fill="' + (inFan && i === lo ? '#dde6ff' : 'none') + '" stroke="#999999" stroke-opacity="0.5" stroke-width="0.7"/>';
    tried.forEach((m, k) => svg += '<line x1="' + o[0] + '" y1="' + o[1] + '" x2="' + P[m][0] + '" y2="' + P[m][1] + '" stroke="red" stroke-dasharray="4,3"/>');
    svg += '<polygon points="' + P.map(p => p.join(',')).join(' ') + '" fill="none" stroke="currentColor" stroke-width="2"/>';
    if (inFan) svg += '<line x1="' + P[lo][0] + '" y1="' + P[lo][1] + '" x2="' + P[lo + 1][0] + '" y2="' + P[lo + 1][1] + '" stroke="blue" stroke-width="3"/>';
    svg += '<circle cx="' + o[0] + '" cy="' + o[1] + '" r="4" fill="currentColor"/>';
    svg += '<circle cx="' + pcQ[0] + '" cy="' + pcQ[1] + '" r="5" fill="' + (res > 0 ? 'blue' : res === 0 ? 'darkorange' : 'red') + '"/>';
    document.getElementById('pcfig').innerHTML = svg + '</svg>';
    document.getElementById('pcnote').textContent = P.length + ' corners; the binary search tried ' + tried.length + ' rays. The point is ' + (res > 0 ? 'inside.' : res === 0 ? 'on the boundary.' : 'outside.');
}
function pcNew(n) {
    const a0 = Math.random() * 2 * Math.PI, angles = Array.from({ length: n }, () => Math.random() * 2 * Math.PI).sort((a, b) => a - b);
    const pts = angles.map(a => [Math.round(240 + 200 * Math.cos(a + a0)), Math.round(160 + 140 * Math.sin(a + a0))]);
    // keep the convex hull, counter-clockwise in maths coordinates (clockwise on screen)
    const m = pts.map(([x, y]) => [x, -y]).sort((a, b) => a[0] - b[0] || a[1] - b[1]), lo = [], hi = [];
    for (const q of m) { while (lo.length >= 2 && cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of m.slice().reverse()) { while (hi.length >= 2 && cross(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); }
    pcP = [...lo.slice(0, -1), ...hi.slice(0, -1)].map(([x, y]) => [x, -y]);
    pcDraw();
}
function pcMove(ev) {
    const svg = document.getElementById('pcsvg'); if (!svg) return;
    const r = svg.getBoundingClientRect(); pcQ = [Math.round((ev.clientX - r.left) * 480 / r.width), Math.round((ev.clientY - r.top) * 320 / r.height)];
    pcDraw();
}
function pcInit() { const f = document.getElementById('pcfig'); f.addEventListener('click', pcMove); f.addEventListener('pointermove', ev => { if (ev.pointerType === 'mouse') pcMove(ev); }); pcNew(16); }
function pcGrowth() {
    growthChart(document.getElementById('pcgrowth'), { sizes: [1000, 4000, 16000],
        make: n => ({ P: parabolaPolygon(n), Q: Array.from({ length: n }, () => { const x = Math.floor(Math.random() * (n + 10)) - 5; return [x, x * x + Math.floor(Math.random() * 2 * n) - n]; }) }),
        methods: [{ name: 'binary search', run: d => d.Q.reduce((s, q) => s + locate(d.P, q), 0), order: n => n * Math.log2(n) },
                  { name: 'every edge', run: d => d.Q.reduce((s, q) => s + locateLinear(d.P, q), 0), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  The hull of <button onClick="pcNew(8)">8</button> <button onClick="pcNew(16)">16</button> <button onClick="pcNew(40)">40</button> random points:
  <div id="pcfig"></div>
  <p id="pcnote"></p>
  <p>The growth chart uses polygons with integer corners on the parabola $y = x^2$, which stay strictly convex at any size.</p>
  <div id="pcgrowth"></div>
</div>'''
further = [
 '<li>Computational Geometry: An Introduction - Preparata and Shamos (1985), point location in convex polygons.</li>',
]
page('point-in-convex-polygon/index.html', 'Point in a Convex Polygon in O(log n)', body, 'cores/point-in-convex-polygon.js', demo_js, demo_html, 'pcInit(); pcGrowth();', further)
