import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Will the sofa fit through the door? You turn it this way and that. Infinitely many
positions are possible, but the narrowest is always one where a side of the sofa lies flat
against the door frame. So you need to try only as many positions as the sofa has
sides.</p>
<p>This post describes rotating calipers on a convex polygon: turn two parallel lines, or a rectangle, around the
polygon, always touching it, and read off the narrowest strip that holds it, its width, and the bounding rectangle
of least area or least perimeter. Each takes $O(h)$ time for a polygon of $h$ corners, after
<a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> reduces a set of points to its hull in
$O(n \log n)$.</p>
<p>Michael Shamos described the method in 1978 for the diameter, which that post computes, and Godfried
Toussaint named it in 1983 and showed how many problems it solves. The smallest box around a part decides how it is
packed or cut, the width of a shape is the narrowest gap it fits through, and collision checks often start with
an oriented bounding rectangle.</p>
<p>I like it because a continuous rotation, which seems to need infinitely many
positions, comes down to one position per edge.</p>

<h3 id="flush-with-an-edge">Flush with an Edge</h3>
<p>Turn a pair of parallel lines around a convex polygon, each line touching it. As long as both lines touch the
polygon at a single corner each, the distance between them changes smoothly with the angle, as
$d(\theta) = |q - p| \cdot |\sin(\theta - \phi)|$ for the two touching corners $p$ and $q$ and the direction $\phi$
from one to the other. That is a concave function of $\theta$ on the interval in which the same two corners touch,
so its minimum over the interval is at an end, where one of the lines lies along an edge. The width is therefore
the smallest, over the edges, of the distance from the edge to the corner farthest from it.</p>
<p>Freeman and Shapira
showed in 1975 that the least-area bounding rectangle also has a side along an edge, and the same holds for the
least perimeter. So every edge needs only three numbers: the corner farthest from its line, and the corners
farthest forward and backward along it.</p>
<img src="img/calipers.svg" alt="a convex hexagon twice: on the left, the narrowest strip between two parallel lines, flush with the edge from (3, 3) to (8, 2) and touching the corner (7, 9) opposite, width 6.67; on the right, the least-area bounding rectangle, flush with the edge from (11, 7) to (7, 9), area 70.4" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="the-pointers">The Pointers</h3>
<p>For the edge from corner $a_i$ to $a_{i+1}$, with direction $e = a_{i+1} - a_i$, the distance of a corner $p$
from the edge's line is $e \times (p - a_i) / |e|$, and its position along the edge is $e \cdot (p - a_i) / |e|$.
As $i$ goes round the polygon, $e$ turns steadily one way, and the corner that maximises each of these moves round
the polygon the same way: it never has to go back.</p>
<p>So keep three pointers, the top corner and the rightmost and
leftmost corners along the edge, and for each edge advance each pointer while the next corner does better. Each
pointer goes round the polygon once, so all the edges together cost $O(h)$, and each edge gives a strip as wide
as the top corner's height, and a rectangle of that height times the spread between the leftmost and rightmost
corners. The demo's code
checks every edge's three numbers against scanning all the corners, on $1{,}500$ random hulls.</p>
<p>For the hexagon above the width is $6.67$, against the edge from $(3, 3)$ to $(8, 2)$, and the best rectangle,
$70.4$, lies against a different edge, from $(11, 7)$ to $(7, 9)$. The axis-parallel box of the same hexagon is
$11 \times 7 = 77$. The best rectangle is never more than twice the polygon's area, and the axis-parallel box
can be twice the best one, as for a square turned by $45°$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
dot(u, v) = u.x * v.x + u.y * v.y
cross(u, v) = u.x * v.y - u.y * v.x
calipers(a[0..h-1]) {                # a convex polygon, counter-clockwise
  top <- 1; right <- 1; left <- 1
  for i in 0 .. h - 1 {
    e <- a[i+1] - a[i]               # indices mod h
    while cross(e, a[top+1] - a[i]) > cross(e, a[top] - a[i]): top <- top + 1
    while dot(e, a[right+1] - a[i]) > dot(e, a[right] - a[i]): right <- right + 1
    if i = 0: left <- top
    while dot(e, a[left+1] - a[i]) < dot(e, a[left] - a[i]): left <- left + 1
    height <- cross(e, a[top] - a[i]) / |e|
    length <- (dot(e, a[right] - a[i]) - dot(e, a[left] - a[i])) / |e|
    report edge i: strip height, rectangle height * length, perimeter 2 * (height + length)
  }
}
width = the smallest height; least-area rectangle = the smallest height * length
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can drag the points around, add one with a click, and see the width, the least-area and the
least-perimeter rectangles of their hull, each with the edge it lies flush against drawn thick.</p>
'''
demo_js = ESC + r'''

let rcP = [[60, 210], [120, 90], [250, 60], [330, 150], [280, 250], [150, 270], [200, 160], [90, 150]];
let rcDrag = -1, rcMode = 'area';
function rcDraw() {
    const H = convexHull(rcP), S = 380, el = document.getElementById('rcfig');
    let svg = '<svg viewBox="0 0 ' + S + ' 320" width="' + S + '" height="320" xmlns="http://www.w3.org/2000/svg" style="touch-action: none; cursor: crosshair;">';
    let note = '';
    if (H.length >= 3) {
        const R = minRectangle(H, rcMode === 'width' ? 'height' : rcMode), W = width(H);
        if (rcMode === 'width') {
            const a = H[W.edge], b = H[(W.edge + 1) % H.length], e = sub(b, a), L = Math.hypot(e[0], e[1]), u = [e[0] / L, e[1] / L], n = [-u[1], u[0]];
            for (const t of [0, W.height]) { const p = [a[0] - 400 * u[0] + t * n[0], a[1] - 400 * u[1] + t * n[1]], q = [a[0] + 400 * u[0] + t * n[0], a[1] + 400 * u[1] + t * n[1]];
                svg += '<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke="blue" stroke-dasharray="5,3"/>'; }
            note = 'Width ' + W.height.toFixed(1) + ', flush with the thick edge.';
        } else {
            svg += '<path d="M' + R.corners.map(p => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' L') + ' Z" fill="none" stroke="red" stroke-dasharray="5,3"/>';
            note = 'Least ' + rcMode + ': ' + (rcMode === 'area' ? R.area.toFixed(0) : R.perimeter.toFixed(1)) + ', flush with the thick edge.';
        }
        svg += '<path d="M' + H.map(p => p.join(',')).join(' L') + ' Z" fill="#eef2ff" fill-opacity="0.6" stroke="black" stroke-width="2"/>';
        const k = rcMode === 'width' ? W.edge : R.edge, ea = H[k], eb = H[(k + 1) % H.length];
        svg += '<line x1="' + ea[0] + '" y1="' + ea[1] + '" x2="' + eb[0] + '" y2="' + eb[1] + '" stroke="' + (rcMode === 'width' ? 'blue' : 'red') + '" stroke-width="4"/>';
    }
    rcP.forEach((p, i) => svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="6" fill="black" data-i="' + i + '"/>');
    el.innerHTML = svg + '</svg>';
    document.getElementById('rcout').textContent = rcP.length + ' points, ' + H.length + ' on the hull. ' + note;
    const s = el.querySelector('svg'), at = ev => { const r = s.getBoundingClientRect(); return [(ev.clientX - r.left) * S / r.width, (ev.clientY - r.top) * 320 / r.height]; };
    s.onpointerdown = ev => { const q = at(ev), i = rcP.findIndex(p => Math.hypot(p[0] - q[0], p[1] - q[1]) < 12); if (i >= 0) rcDrag = i; else { rcP.push(q.map(Math.round)); rcDraw(); } };
    s.onpointermove = ev => { if (rcDrag >= 0) { rcP[rcDrag] = at(ev).map(Math.round); rcDraw(); } };
    s.onpointerup = () => { rcDrag = -1; };
}
function rcSet(m) { rcMode = m; rcDraw(); }
function rcRandom() { rcP = Array.from({ length: 12 }, () => [30 + Math.round(Math.random() * 320), 30 + Math.round(Math.random() * 260)]); rcDraw(); }
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="rcSet('width')">Width</button>
  <button onClick="rcSet('area')">Least area</button>
  <button onClick="rcSet('perimeter')">Least perimeter</button>
  <button onClick="rcRandom()">Random points</button></p>
  <div id="rcfig"></div>
  <p id="rcout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://www-cgrl.cs.mcgill.ca/~godfried/publications/calipers.pdf">Solving Geometric Problems with the Rotating Calipers</a> - Toussaint (1983), Proceedings of IEEE MELECON.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/360881.360919">Determining the Minimum-Area Encasing Rectangle for an Arbitrary Closed Curve</a> - Freeman and Shapira (1975), Communications of the ACM 18(7).</li>',
 '<li>Computational Geometry - Shamos (1978), PhD thesis, Yale University, the diameter by antipodal pairs.</li>',
]
page('rotating-calipers/index.html', 'Rotating Calipers: Width and Bounding Rectangles', body, 'cores/rotating-calipers.js', demo_js, demo_html, 'rcDraw();', further)
