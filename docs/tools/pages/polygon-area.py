import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You click on a map, and the program knows which country you meant. How
large is that country, and how does the program know that the click was
inside, when a border is nothing but a list of corners? One loop over
the corners answers either question.</p>
<p>This post describes three small polygon formulas: the
<em>shoelace formula</em> for the area of any simple polygon from its
vertices, <em>Pick's theorem</em> relating the area of a polygon on a
grid to the grid points it contains, and the <em>crossing-number
test</em> for whether a point lies inside. Each is a single loop over
the edges. Surveyors used the shoelace formula on plots of land long
before computers, and the point test is how a map decides which region a
click falls in. I'm fond of them because they turn geometry into
bookkeeping.</p>

<h3 id="the-shoelace-formula">The Shoelace Formula</h3>
<p>For vertices $(x_1, y_1), \ldots, (x_n, y_n)$ in order,
$$ A = \frac{1}{2} \sum_{i=1}^{n} (x_i\, y_{i+1} - x_{i+1}\, y_i), $$
with $(x_{n+1}, y_{n+1}) = (x_1, y_1)$. Each term is twice the signed
area of the triangle from the origin to one edge. Triangles over the
polygon count positively, the parts outside cancel, and the sign of $A$
tells the orientation: positive for counter-clockwise vertices. The
cross products written out in a column look like the lacing of a shoe,
hence the name.</p>
<p>Take the triangle $(1, 1), (4, 1), (1, 3)$. The three terms are
$1 \cdot 1 - 4 \cdot 1 = -3$, then $4 \cdot 3 - 1 \cdot 1 = 11$, and
$1 \cdot 1 - 1 \cdot 3 = -2$. They add up to $6$, and half of that is
$3$, as it should be for legs of $3$ and $2$. The negative terms took
away what lies between the triangle and the origin.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>The shoelace formula can also be read with trapezoids instead of
triangles. Drop each edge straight down to the $x$-axis and it outlines a
trapezoid of area $(x_1 - x_2)(y_1 + y_2)/2$, with a sign. Walking round
anticlockwise, the edges along the top run leftwards and their trapezoids
count as positive. The edges along the bottom run rightwards and theirs
count as negative. What the top edges cover minus what the bottom edges
cover is the polygon. Multiplying out one trapezoid gives
$(x_1 - x_2)(y_1 + y_2) = x_1 y_1 - x_2 y_2 + (x_1 y_2 - x_2 y_1)$. Round the loop every vertex is the end of one
edge and the start of the next, so each $x_i y_i$ appears once with each sign and cancels, and what is left is
the shoelace sum term by term.
Surveyors used this form to compute the area of a field from the offsets of
its corners from a straight base line:</p>
<img src="img/trapezoids.svg" alt="the example hexagon twice: on the left the trapezoids under its top edges, total 54.5, in blue; on the right the trapezoids under its bottom edges, total 17.5, in red; 54.5 minus 17.5 = 37 is the area" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="picks-theorem">Pick's Theorem</h3>
<p>If every vertex has integer coordinates, the area is determined by
counting grid points: with $I$ points strictly inside and $B$ on the
boundary,
$$ A = I + \frac{B}{2} - 1. $$
An edge from $(x_1, y_1)$ to $(x_2, y_2)$ passes through $\gcd(|x_2 -
x_1|, |y_2 - y_1|)$ grid points, not counting one end, so $B$ is a sum
of gcds, and $I$ follows from the area without visiting a single
interior point:</p>
<div id="pgfig"><img src="img/lattice.svg" alt="a lattice hexagon with 34 interior points and 8 boundary points, area 37" style="display: block; width: 50%; margin: 2em auto;"/></div>
<p>Step through the shoelace sum: each edge adds the signed area of
the triangle it makes with the origin, shaded blue when added and red
when subtracted. Drag the corners, click to add one, double-click to
remove one.</p>

<h3 id="picks-theorem-by-angles">Alternative Intuition for Pick's Theorem</h3>
<p>Pick's formula comes from counting angles. Give every lattice point of
the polygon the fraction of a full turn that the polygon fills around it:
$1$ for a point inside, $\frac12$ for a point in the middle of an edge,
and the corner's angle divided by $360°$ at a corner. These weights add up
when two polygons are glued along an edge, just like areas. A lattice
triangle with no other lattice points has angles adding up to $180°$, so
weight $\frac12$. It also has area $\frac12$, because two copies of it form a
parallelogram that tiles the plane with one lattice point per tile. Cut
any lattice polygon into such triangles and its area equals its total
weight. The $n$ corners of a polygon have angles that add up to
$(n - 2) \cdot 180°$, so with $B$ boundary points the total is
$I + \frac{B - n}{2} + \frac{n - 2}{2} = I + \frac{B}{2} - 1$:</p>
<img src="img/angles.svg" alt="the lattice hexagon with each lattice point's share of a full turn drawn as a wedge: 34 interior points with full circles in blue, 2 points on edges with half circles in orange, and the 6 corners with their angles in red, adding up to 4 times 180 degrees; 34 + 2/2 + 4/2 = 37, the area" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="in-three-dimensions">In Three Dimensions</h3>
<p>The same sum gives the volume of a polyhedron. Cut each face into triangles $a, b, c$, ordered
counter-clockwise as seen from outside, and join each triangle to the origin. That makes a tetrahedron of signed
volume $a \cdot (b \times c) / 6$, positive when the triangle faces away from the origin, so
$$ V = \frac{1}{6} \sum_{\text{triangles } (a, b, c)} a \cdot (b \times c). \tag{1} $$
As with the triangles of the shoelace formula, the tetrahedra outside the solid cancel. For the box
$[0, 2] \times [0, 3] \times [0, 4]$ the three faces through the origin give flat tetrahedra, and each of the
other three faces is the base of a pyramid with its tip at the origin. The face $x = 2$ is a $3 \times 4$
rectangle at height $2$, a pyramid of volume $12 \cdot 2 / 3 = 8$. The faces $y = 3$ and $z = 4$ give $8$ each,
and $8 + 8 + 8 = 24 = 2 \cdot 3 \cdot 4$. Pick's theorem has no such extension. Reeve's tetrahedra, with corners
$(0, 0, 0)$, $(1, 0, 0)$, $(0, 1, 0)$ and $(1, 1, r)$, have no lattice points besides their corners for any
$r \ge 1$, yet their volume is $r / 6$ by (1). So no count of the points inside and on the boundary gives the
volume of a lattice polyhedron. The demo's code checks (1) on random boxes, moved anywhere in space, and on
Reeve's tetrahedra.</p>

<h3 id="inside-or-outside">Inside or Outside</h3>
<p>Stand in a field and walk straight ahead, counting the fences you
climb. Far away you are certainly outside, and every fence takes you
from inside to outside or back. An odd number of fences means that you
started inside.</p>
<p>So to test a point, cast a ray from it to the right and count how many
edges cross it: odd means inside, even means outside. Counting an edge
only when one end is strictly above the ray and the other is not makes
the count right when the ray passes exactly through a vertex. Points on
the boundary are reported separately, by checking whether they lie on an
edge. The test works for any simple polygon, convex or not, in $O(n)$
time. The demo's test checks Pick's count against the crossing test at
every grid point of $300$ random polygons.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>area(P) = 1/2 * sum over edges (a, b) of (a.x * b.y - b.x * a.y)
volume(faces) = 1/6 * sum over triangles (a, b, c) of a . (b x c)   # faces seen counter-clockwise from outside

inside(P, p) {
  c <- false
  for each edge (a, b) {
    if p lies on segment ab then return "on the boundary"
    if (a.y > p.y) != (b.y > p.y) and p.x < x where the edge meets the line y = p.y:
      c <- not c
  }
  return c
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click grid points to add vertices in order. The polygon closes
itself; interior points are blue and boundary points red.</p>
'''
demo_js = ESC + r'''

const PG_CODE = ['A <- 0', 'for each edge (a, b): A <- A + (a.x * b.y - b.x * a.y) / 2', 'Pick: I = |A| - B/2 + 1, with B a sum of gcds'];
const pgFigV = [[1, 2], [8, 3], [9, 7], [5, 6], [3, 9], [0, 6]];
let pgPlayer = null;
function pgFigDraw(f) {
    const V = pgFigV, N = 10, S = 34, X = x => 30 + x * S, Y = y => 360 - y * S, W = 390, H = 380;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" aria-label="a lattice polygon and the shoelace sum">';
    for (let x = 0; x <= N; x++) for (let y = 0; y <= N; y++) {
        const r = f.line === 2 && V.length >= 3 ? pointInPolygon(V, [x, y]) : -1;
        svg += '<circle cx="' + X(x) + '" cy="' + Y(y) + '" r="' + (r === -1 ? 1.5 : 3.5) + '" fill="' + (r === 1 ? 'blue' : r === 0 ? 'red' : '#cccccc') + '"/>';
    }
    if (f.edge >= 0) {
        const a = V[f.edge], b = V[(f.edge + 1) % V.length];
        svg += '<polygon points="' + X(0) + ',' + Y(0) + ' ' + X(a[0]) + ',' + Y(a[1]) + ' ' + X(b[0]) + ',' + Y(b[1]) + '" fill="' + (f.term >= 0 ? '#dde6ff' : '#ffe2d9') + '" stroke="' + (f.term >= 0 ? 'blue' : 'red') + '" stroke-width="1"/>';
    }
    if (V.length >= 3) svg += '<polygon points="' + V.map(([x, y]) => X(x) + ',' + Y(y)).join(' ') + '" fill="none" stroke="black" stroke-width="1.5"/>';
    if (f.edge >= 0) { const a = V[f.edge], b = V[(f.edge + 1) % V.length]; svg += '<line x1="' + X(a[0]) + '" y1="' + Y(a[1]) + '" x2="' + X(b[0]) + '" y2="' + Y(b[1]) + '" stroke="darkorange" stroke-width="4"/>'; }
    V.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + X(x) + '" cy="' + Y(y) + '" r="7" fill="white" stroke="black" stroke-width="1.5" style="cursor: grab;"/>');
    return svg + '</svg>';
}
function pgFigInit() {
    pgPlayer = new Player(document.getElementById('pgfig'), { code: PG_CODE, frames: [], draw: pgFigDraw });
    const clamp = v => Math.max(0, Math.min(10, v));
    const refresh = () => { const fr = shoelaceSteps(pgFigV), at = pgPlayer.i; pgPlayer.load(fr); pgPlayer.go(at > 0 ? fr.length - 1 : 0); };
    editable(pgPlayer.view, { points: pgFigV, add: true, remove: true, snap: 1, toData: ([x, y]) => [clamp((x - 30) / 34), clamp((360 - y) / 34)], onChange: refresh });
    pgPlayer.load(shoelaceSteps(pgFigV));
}

let pgV = [[2, 2], [12, 3], [13, 9], [7, 7], [4, 11], [1, 7]];
function pgDraw() {
    const N = 16, S = 24, W = (N + 1) * S;
    let svg = '<svg id="pgsvg" viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" style="max-width: 100%; border: 1px solid #ccc; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg">';
    const X = x => S / 2 + x * S, Y = y => W - S / 2 - y * S;
    if (pgV.length >= 3) svg += '<polygon points="' + pgV.map(([x, y]) => X(x) + ',' + Y(y)).join(' ') + '" fill="#eef2ff" stroke="black" stroke-width="1.5"/>';
    else if (pgV.length === 2) svg += '<line x1="' + X(pgV[0][0]) + '" y1="' + Y(pgV[0][1]) + '" x2="' + X(pgV[1][0]) + '" y2="' + Y(pgV[1][1]) + '" stroke="black"/>';
    let I = 0, B = 0;
    for (let x = 0; x <= N; x++) for (let y = 0; y <= N; y++) {
        const r = pgV.length >= 3 ? pointInPolygon(pgV, [x, y]) : -1;
        if (r === 1) I++; if (r === 0) B++;
        svg += '<circle cx="' + X(x) + '" cy="' + Y(y) + '" r="' + (r === -1 ? 1.5 : 3) + '" fill="' + (r === 1 ? 'blue' : r === 0 ? 'red' : '#bbb') + '"/>';
    }
    let info = 'Click to add vertices.';
    if (pgV.length >= 3) {
        const a = signedArea(pgV), L = latticeCounts(pgV);
        info = 'Signed area ' + a + ' (' + (a > 0 ? 'counter-clockwise' : a < 0 ? 'clockwise' : 'degenerate') + '). Counted: I = ' + I + ', B = ' + B + '. Pick predicts I = ' + L.interior + ' from the area and B = ' + L.boundary + ' from gcds' + (I === L.interior && B === L.boundary ? '.' : ', which differ: the polygon crosses itself, and the formulas need a simple polygon.');
    }
    document.getElementById('pgout').innerHTML = svg + '</svg><p>' + info + '</p>';
    document.getElementById('pgsvg').addEventListener('click', ev => {
        const r = ev.currentTarget.getBoundingClientRect(), sx = (ev.clientX - r.left) / r.width * W, sy = (ev.clientY - r.top) / r.height * W;
        pgV.push([Math.round((sx - S / 2) / S), Math.round((W - S / 2 - sy) / S)]); pgDraw();
    });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="pgV = []; pgDraw()">Clear</button>
  <button onClick="pgV.pop(); pgDraw()">Undo</button>
  <div id="pgout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Shoelace_formula">Shoelace formula</a> - Wikipedia.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Pick%27s_theorem">Pick\'s theorem</a> - Wikipedia, with proofs.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Point_in_polygon">Point in polygon</a> - Wikipedia, comparing the crossing number with the winding number.</li>',
]
page('polygon-area/index.html', 'Polygon Area and Point in Polygon', body, 'cores/polygon-area.js', demo_js, demo_html, 'pgDraw(); pgFigInit();', further)
