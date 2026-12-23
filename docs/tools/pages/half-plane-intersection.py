import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A guard is to stand in a gallery with crooked walls. Is there a spot
from which every wall can be seen? Each wall makes one demand: stand on my
inner side. The spots that meet all the demands form a region, and it may
be empty.</p>
<p>Finding it is half-plane intersection: given $n$ constraints of
the form "the point lies on the left of this directed line", find the
region that satisfies all of them. It is always convex, possibly empty or
unbounded, and the sort-and-deque algorithm finds it in $O(n \log n)$.</p>
<p>Linear programming in two variables is the special case where you then
pick the best corner; the <em>kernel</em> of a polygon, the set of points
from which a guard sees every wall, is the intersection of the
half-planes of its edges; robot motion planning, the feasible positions
of a moving object and Voronoi cells (each the intersection of $n - 1$
half-planes) are others.</p>
<p>Shamos and Hoey described the problem in 1976,
with a divide and conquer solution; the sort-and-deque version here is
the one usually written in practice.</p>
<p>I like it because a region nobody describes directly falls out of
checking corners at the two ends of a list.</p>

<h3 id="sorting-by-angle">Sorting by Angle</h3>
<p>Represent each half-plane by a directed line, with the allowed side on
its left, and sort the lines by the angle of their direction. Around the
boundary of the final convex region the edges appear in exactly this
angular order, so the region can be built by scanning the sorted lines
and keeping a deque of the ones that bound the region so far. Of two
lines with the same direction, only the tighter one matters.</p>
<p>When a new line $H$ arrives, look at the corner where the last two
lines in the deque meet. If that corner lies outside $H$, the last line
no longer contributes an edge, and it is popped; repeat. Since the lines
wrap around the full circle of angles, $H$ can also cut off the corner at
the front of the deque, so the same check is applied there. Then $H$ is
pushed. After the scan, the lines at the back may still cut off the front
and the other way round, which one final pass at each end fixes. The
corners between consecutive lines of the deque are the vertices of the
region. Each line is pushed and popped at most once, so the scan is
$O(n)$ after the $O(n \log n)$ sort.</p>
<p>Say the deque ends with the rules $y \ge 0$ and $x \le 4$, which meet
at $(4, 0)$. Now $x + y \le 3$ arrives. The corner breaks it, since
$4 + 0 > 3$, so $x \le 4$ is dropped. Nothing is lost: with $y \ge 0$ and
$x + y \le 3$, $x$ can't be more than $3$ anyway.</p>
<img src="img/regions.svg" alt="left: seven lines with ticks on their excluded sides and the convex seven-sided region inside all of them; right: a six-pointed star polygon with its kernel, the twelve-sided convex region at its centre from which every wall is visible" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="unbounded-and-empty">Unbounded and Empty Regions</h3>
<p>If the region is unbounded, the deque does not close up; the simplest
fix, used here, is to add the four sides of a large bounding box. If the
region is empty, the deque shrinks to fewer than three lines, or two
opposite lines face away from each other, and the result is reported
empty. Numerically, the checks are cross products of coordinates, so
they are exact with integer inputs up to about $10^7$ in floating point,
and the tests compare the region's area with a brute-force computation
from every pairwise intersection point on $2000$ random inputs, about a
third of them empty.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>half_plane_intersection(lines) {        # each line: allowed side on its left
  add the four sides of a big box; sort lines by direction angle
  dq <- empty deque
  for H in lines {
    if H is parallel to back(dq) and the same way: keep the tighter of the two; continue if H is looser
    while |dq| >= 2 and corner(back two of dq) is outside H: pop_back
    while |dq| >= 2 and corner(front two of dq) is outside H: pop_front
    push_back H
  }
  while |dq| >= 3 and corner(back two) is outside front(dq): pop_back
  while |dq| >= 3 and corner(front two) is outside back(dq): pop_front
  return the corners of consecutive lines in dq, or empty if |dq| < 3
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the corners of the polygon, click to add a corner, double-click a
corner to remove it. Its kernel, the intersection of the
half-planes of its edges, is shaded in blue: from any point there, the
whole polygon is visible. Keep the corners in counter-clockwise order on
screen, and the kernel disappears as soon as no single point can see
every wall.</p>
'''
demo_js = ESC + r'''

let hpP = [];
function hpDraw() {
    const toMath = ([x, y]) => [x, -y];           // screen y points down: flip so the order is counter-clockwise in maths coordinates
    const K = kernel(hpP.map(toMath)).map(toMath);
    let svg = '<svg viewBox="0 0 480 320" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a polygon and its kernel; drag the corners">';
    svg += '<polygon points="' + hpP.map(p => p.join(',')).join(' ') + '" fill="none" stroke="black" stroke-width="1.5"/>';
    if (K.length) svg += '<polygon points="' + K.map(p => p.map(v => v.toFixed(1)).join(',')).join(' ') + '" fill="#dde6ff" stroke="blue" stroke-width="2"/>';
    hpP.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="white" stroke="black" stroke-width="1.5" style="cursor: grab;"/>');
    document.getElementById('hpfig').innerHTML = svg + '</svg>';
    const area = polygonArea(hpP), kArea = K.length ? polygonArea(K) : 0;
    document.getElementById('hpnote').textContent = hpP.length + ' corners. ' + (K.length ? 'The kernel has ' + K.length + ' corners and ' + (100 * kArea / area).toFixed(0) + '% of the area: a guard anywhere in it sees every wall.' : 'The kernel is empty: no single point sees every wall.');
}
function hpStar(k, r1, r2) { hpP.length = 0; for (let i = 0; i < 2 * k; i++) { const r = i % 2 ? r2 : r1, a = -Math.PI / 2 - Math.PI * i / k; hpP.push([240 + r * Math.cos(a), 160 + r * Math.sin(a)]); } hpDraw(); }
function hpInit() {
    hpStar(5, 140, 70);
    editable(document.getElementById('hpfig'), { points: hpP, add: true, remove: true, onChange: hpDraw });
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="hpStar(5, 140, 70)">Fat star</button>
  <button onClick="hpStar(5, 140, 35)">Thin star</button>
  <button onClick="hpStar(8, 140, 100)">Eight points</button>
  <div id="hpfig"></div>
  <p id="hpnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1976.16">Geometric Intersection Problems</a> - Shamos and Hoey (1976).</li>',
 '<li><a href="../simplex/index.html">Simplex Method</a> - linear programs in any dimension, of which this is the two-variable feasible region.</li>',
]
page('half-plane-intersection/index.html', 'Half-Plane Intersection', body, 'cores/half-plane-intersection.js', demo_js, demo_html, 'hpInit();', further)
