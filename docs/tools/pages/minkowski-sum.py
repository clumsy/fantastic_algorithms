import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A round robot has to find its way between tables. Thinking about its
whole body at every step is tiresome. So make each table larger by the
robot's radius all round, and shrink the robot to a dot. Now only the dot
has to stay out of the enlarged tables.</p>
<p>Enlarging one shape by another is their Minkowski sum. For two convex
polygons it is $P \oplus Q = \{p + q : p \in P, q \in Q\}$: every point of $P$ moved by
every point of $Q$, or $Q$'s shape swept around $P$.</p>
<p>For convex polygons
with $n$ and $m$ corners it is a convex polygon with at most $n + m$
corners, and it takes $O(n + m)$ to build by merging the two lists of
edges like two sorted lists.</p>
<p>Robot motion planning grows obstacles by the
robot's shape so the robot can be treated as a point; collision detection
(the GJK algorithm in physics engines) asks whether two shapes overlap by
asking whether the origin is in $P \oplus (-Q)$; the distance between two
convex shapes is the distance from the origin to that sum; and buffering
a map region by a disc is a Minkowski sum.</p>
<p>I like it because adding two
shapes turns out to be the same as merging two sorted lists.</p>

<h3 id="merging-edges">Merging Edges</h3>
<p>Walk around a convex polygon counter-clockwise and its edge directions
turn steadily, once round the circle. The boundary of $P \oplus Q$ is made
of exactly the edges of $P$ and of $Q$, each once, in order of their
direction: where an edge of $P$ points in some direction, the sum's
boundary in that direction is that edge moved by $Q$'s extreme corner in
that direction. So start both polygons at their lowest corner (smallest
$y$, then $x$), whose sum is the sum's lowest corner. Then repeatedly
take whichever next edge, of $P$ or of $Q$, turns less, comparing them
with a cross product, and append it. Parallel edges are taken together.
Every step is $O(1)$.</p>
<p>Two boxes make it easy to check. A box of $3 \times 1$ and one of
$1 \times 2$ have edges pointing right, up, left and down. Taken together
in pairs these have lengths $4$, $3$, $4$ and $3$: the sum is a box of
$4 \times 3$.</p>
<img src="img/sum.svg" alt="a triangle P and a square Q, and their Minkowski sum, a seven-sided convex polygon whose edges are the three edges of P in blue and the four edges of Q in red, in order of direction; copies of Q at the corners of P are dashed" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="collisions">Collisions</h3>
<p>$P$ and $Q$ share a point exactly when some $p - q = 0$, that is when
the origin lies in $P \oplus (-Q)$, where $-Q$ is $Q$ turned half a turn
about the origin (still convex and counter-clockwise). One sum and one
point-in-polygon test answer the question, and the distance from the
origin to the sum is the distance between the shapes, with the
direction to push them apart. The tests compare the sum with the convex
hull of all $nm$ pairwise sums of corners, and the collision test with a
brute-force check of contained corners and crossing edges, on $2000$
random pairs.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
cross(u, v) = u.x * v.y - u.y * v.x       # > 0: v turns left from u

minkowski(P, Q) {                 # convex, counter-clockwise
  rotate P and Q to start at their lowest corner
  i <- 0; j <- 0
  while i < |P| or j < |Q| {
    output P[i] + Q[j]
    c <- cross(edge P[i] -> P[i+1], edge Q[j] -> Q[j+1])
    if c >= 0: i <- i + 1          # P's edge turns less (or they are parallel)
    if c <= 0: j <- j + 1
  }
}
collide(P, Q) = origin inside minkowski(P, -Q)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the corners of $P$ (blue) and $Q$ (red); each is the convex hull of
its four points. The right panel shows $P \oplus (-Q)$ with the origin
marked: the shapes overlap exactly when the origin is inside.</p>
'''
demo_js = ESC + r'''

let mkPts = [];
function mkDraw() {
    const P = convexHull(mkPts.slice(0, 4)), Q = convexHull(mkPts.slice(4)), poly = (A, col, fill, f = p => p) => '<polygon points="' + A.map(p => f(p).map(v => v.toFixed(1)).join(',')).join(' ') + '" fill="' + fill + '" fill-opacity="0.25" stroke="' + col + '" stroke-width="2"/>';
    const hit = P.length > 2 && Q.length > 2 && collide(P, Q);
    let svg = '<svg viewBox="0 0 480 280" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="two polygons and their difference; drag the corners">';
    svg += '<rect x="0" y="0" width="260" height="280" fill="none" stroke="#999999" stroke-opacity="0.3"/>';
    if (P.length > 2) svg += poly(P, 'blue', 'blue');
    if (Q.length > 2) svg += poly(Q, 'red', 'red');
    // the difference, scaled by a half around the right panel's centre (screen y is down, so negate both axes the same way)
    if (P.length > 2 && Q.length > 2) {
        const D = minkowski(P, negate(Q)), f = ([x, y]) => [370 + x / 2, 140 + y / 2];
        svg += poly(D, hit ? 'red' : 'gray', hit ? 'red' : 'gray', f);
    }
    svg += '<circle cx="370" cy="140" r="4" fill="black"/><text x="376" y="136" font-size="11" fill="gray">origin</text>';
    svg += '<text x="370" y="270" text-anchor="middle" font-size="11" fill="gray">P + (-Q), half size</text>';
    mkPts.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="white" stroke="' + (i < 4 ? 'blue' : 'red') + '" stroke-width="1.5" style="cursor: grab;"/>');
    document.getElementById('mkfig').innerHTML = svg + '</svg>';
    document.getElementById('mknote').textContent = 'P has ' + P.length + ' corners, Q has ' + Q.length + '; P + (-Q) has ' + (P.length > 2 && Q.length > 2 ? minkowski(P, negate(Q)).length : 0) + '. ' + (hit ? 'The origin is inside: P and Q overlap.' : 'The origin is outside: P and Q do not touch.');
}
function mkInit() {
    mkPts.push([40, 60], [150, 50], [120, 150], [60, 140], [150, 160], [230, 170], [220, 250], [140, 240]);
    editable(document.getElementById('mkfig'), { points: mkPts, onChange: mkDraw });
    mkDraw();
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<div id="demo">
  <div id="mkfig"></div>
  <p id="mknote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/56.2083">A Fast Procedure for Computing the Distance Between Complex Objects in Three-Dimensional Space</a> - Gilbert, Johnson and Keerthi (1988), GJK, which searches the Minkowski difference.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - the hull of the sum of all pairs, which the merge computes directly.</li>',
]
page('minkowski-sum/index.html', 'Minkowski Sums of Convex Polygons', body, 'cores/minkowski-sum.js', demo_js, demo_html, 'mkInit();', further)
