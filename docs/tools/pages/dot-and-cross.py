import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You walk from $(0, 0)$ towards $(3, 1)$, and there is a tree at $(1, 2)$.
Is it on your left or on your right? Compute
$3 \cdot 2 - 1 \cdot 1 = 5$. It is positive, so the tree is on your left. That
one little calculation, no angles and no roots, is behind nearly all of
geometry on a computer.</p>
<p>This post describes the two products of vectors that almost all plane geometry code is built from, and the
basic tests they give: which side of a line a point is on, where two lines meet, whether two segments
intersect and where, how far a point is from a segment, and how to sort directions by angle.</p>
<p>The
<em>dot product</em> $u \cdot v = u_x v_x + u_y v_y$ measures how far $v$ goes along $u$. The
<em>cross product</em> $u \times v = u_x v_y - u_y v_x$ is the signed area of the parallelogram they span. Both
use only multiplications and additions, so with integer coordinates every test below is exact, and no
angle, square root or division is needed until an actual intersection point has to be written down. <a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a>, <a href="../polygon-area/index.html">Polygon Area and Point in Polygon</a> and
<a href="../segment-intersection/index.html">Segment Intersection by Sweep</a> posts all use these tests.</p>
<p>I like them because two
lines of arithmetic replace all the trigonometry, and the special cases that make geometry code fragile come
out as plain sign checks.</p>

<h3 id="two-products">Two Products</h3>
<p>With $\theta$ the angle from $u$ to $v$, $u \cdot v = |u||v| \cos\theta$ and
$u \times v = |u||v| \sin\theta$. The dot product is $|u|$ times the length of $v$'s shadow on $u$: positive
when $v$ points forward along $u$, zero when they are perpendicular, negative when backward. The cross
product is the area of the parallelogram with sides $u$ and $v$, positive when $v$ is counter-clockwise from
$u$, zero when they are parallel, negative when clockwise.</p>
<p>Together they give the angle without any
inverse cosine: $\theta = \operatorname{atan2}(u \times v,\ u \cdot v)$, which stays accurate where
$\arccos$ of a dot product near $\pm 1$ does not. They also satisfy
$(u \times v)^2 + (u \cdot v)^2 = |u|^2 |v|^2$.</p>
<img src="img/products.svg" alt="vectors u and v from one point; the blue shadow of v on u is the dot product divided by the length of u, and the shaded parallelogram spanned by u and v is the cross product" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="left-or-right">Left or Right</h3>
<p>For three points, $\text{orient}(a, b, c) = (b - a) \times (c - a)$ is positive if $c$ lies left of the
directed line from $a$ to $b$, negative if right, and zero if the three are collinear. It is twice the
signed area of triangle $abc$, so summing it around a polygon gives <a href="../polygon-area/index.html">Polygon Area and Point in Polygon</a>. The same sign says whether a path turns left or
right at $b$, which is the whole test inside the monotone-chain convex hull.</p>
<p>With integer coordinates the sign is exact as long as the products fit. JavaScript numbers hold integers
exactly up to $2^{53}$, and $|\text{orient}| \le 2D^2$ for coordinate differences up to $D$, so
coordinates within $\pm 3.3 \times 10^7$ are safe; beyond that, BigInt or 128-bit integers keep the test exact.
With floating-point coordinates the sign of a nearly zero product can be wrong, and an algorithm that asks the
same question twice can get two different answers. Shewchuk's adaptive predicates compute the sign exactly,
doing extra work only when the quick estimate is too close to zero to trust.</p>

<h3 id="where-two-lines-meet">Where Two Lines Meet</h3>
<p>Write the lines as $p + t\,r$ and $q + u\,s$. At their intersection
$$p + t\,r = q + u\,s. \tag{1}$$
Taking the cross product of both sides of (1) with $s$ removes $u$, because $s \times s = 0$:
$p \times s + t\,(r \times s) = q \times s$, so $t = (q - p) \times s / (r \times s)$. Crossing (1) with $r$ instead
removes $t$: $p \times r = q \times r + u\,(s \times r)$, and since $s \times r = -(r \times s)$,
$$t = \frac{(q - p) \times s}{r \times s}, \qquad u = \frac{(q - p) \times r}{r \times s}.$$
When $r \times s = 0$ the lines are parallel, and they are the same line if, in addition, $(q - p) \times r = 0$.
The parameters say more than the point: the intersection lies on the first segment exactly when $0 \le t \le 1$,
and on the second when $0 \le u \le 1$. A line can also be stored as $a x + b y = c$, with the normal
$(a, b) = (q_y - p_y,\ p_x - q_x)$ and $c = a p_x + b p_y$. That form is convenient for half-planes, and
it gives the same intersection by Cramer's rule.</p>

<h3 id="do-two-segments-intersect">Do Two Segments Intersect?</h3>
<p>Segments $ab$ and $cd$ cross at an interior point exactly when $c$ and $d$ are on opposite sides of the
line through $a b$, and $a$ and $b$ are on opposite sides of the line through $c d$. Both conditions are
needed: one alone allows the second segment to pass the first's line beyond its end. So the test is four
orientations, with no division:</p>
<img src="img/straddle.svg" alt="left: segments ab and cd cross, each one's endpoints on opposite sides of the other; right: c and d straddle the line ab, but a and b are both on one side of the line through c and d, so they do not cross" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The rest are the touching cases, where some orientation is zero: an endpoint of one segment lies on the
other, which is a collinearity test plus a bounding-box check. Two collinear segments may overlap along a
stretch. Then the common part runs from the later of the two starts to the earlier of the two ends, ordered
along the line. The code returns no intersection, one point, or that stretch. On $60{,}000$ random pairs with
small coordinates, a fifth of them forced to be collinear, it agreed with a separate test that compares $t$
and $u$ with $0$ and $1$ in integers. That covered $768$ overlapping pairs and $5{,}753$ parallel ones.</p>

<h3 id="distances">Distances</h3>
<p>The dot product projects. The point of the line through $a$ and $b$ closest to $p$ is $a + t\,(b - a)$ with
$t = (p - a) \cdot (b - a) / |b - a|^2$. For the segment, clamp $t$ to $[0, 1]$: below $0$ the closest
point is $a$, above $1$ it is $b$. The distance from $p$ to the whole line needs no projection at all. It is
the parallelogram's area divided by its base, $|(b - a) \times (p - a)| / |b - a|$. Two segments that do not
meet are closest at an endpoint of one of them, so their distance is the smallest of four point-to-segment
distances.</p>

<h3 id="sorting-by-angle">Sorting by Angle</h3>
<p>Sorting directions around a point is the first step of the angular sweep in
<a href="../half-plane-intersection/index.html">Half-Plane Intersection</a>, of
<a href="../minkowski-sum/index.html">Minkowski Sums of Convex Polygons</a> and of Graham's hull. $\operatorname{atan2}$ works,
but it rounds, and two nearly equal angles can come out in either order. The exact comparison splits the
plane in two halves first: directions with angle in $[0, \pi)$, that is $y > 0$, or $y = 0$ and $x > 0$, come
before the rest. Within one half, $u$ comes before $v$ exactly when $u \times v > 0$. Comparing across
halves would be wrong, because the cross product only says which way is shorter to turn, not which angle is
smaller.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
dot(u, v)   = u.x * v.x + u.y * v.y
cross(u, v) = u.x * v.y - u.y * v.x
orient(a, b, c) = sign(cross(b - a, c - a))        # +1 left, -1 right, 0 collinear
on_segment(a, b, p) = orient(a, b, p) = 0 and min(a.x, b.x) <= p.x <= max(a.x, b.x)
                                         and min(a.y, b.y) <= p.y <= max(a.y, b.y)
clamp(v, lo, hi) = min(max(v, lo), hi)

line_intersection(p, r, q, s) {                    # lines p + t * r and q + u * s
  d <- cross(r, s)
  if d = 0: parallel (the same line if cross(q - p, r) = 0)
  t <- cross(q - p, s) / d
  return p + t * r
}

segments_intersect(a, b, c, d) {
  o1 <- orient(a, b, c); o2 <- orient(a, b, d)
  o3 <- orient(c, d, a); o4 <- orient(c, d, b)
  if o1 * o2 < 0 and o3 * o4 < 0: return true          # a proper crossing
  return on_segment(a, b, c) or on_segment(a, b, d)
      or on_segment(c, d, a) or on_segment(c, d, b)
}

dist_to_segment(a, b, p) {
  t <- clamp(dot(p - a, b - a) / dot(b - a, b - a), 0, 1)
  return |p - (a + t * (b - a))|
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the four points. The panel shows the orientations, both products of the two directions, whether
the segments meet and where, and the distance between them. Points snap to whole numbers, so collinear
and touching positions are easy to reach.</p>
'''
demo_js = ESC + r'''

let dcPts = { a: [3, 3], b: [16, 11], c: [5, 12], d: [14, 2] }, dcDrag = null;
const DC_W = 480, DC_H = 330, DC_S = 22;
const dcX = x => 20 + x * DC_S, dcY = y => DC_H - 20 - y * DC_S;
function dcDraw() {
    const { a, b, c, d } = dcPts, r = sub(b, a), s = sub(d, c), X = segmentIntersection(a, b, c, d), L = lineIntersection(a, b, c, d);
    let svg = '<svg id="dcsvg" viewBox="0 0 ' + DC_W + ' ' + DC_H + '" width="' + DC_W + '" style="max-width: 100%; touch-action: none;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="two segments with draggable endpoints">';
    for (let i = 0; i <= 20; i++) svg += '<line x1="' + dcX(i) + '" y1="' + dcY(0) + '" x2="' + dcX(i) + '" y2="' + dcY(13) + '" stroke="#999999" stroke-opacity="0.25"/>';
    for (let j = 0; j <= 13; j++) svg += '<line x1="' + dcX(0) + '" y1="' + dcY(j) + '" x2="' + dcX(20) + '" y2="' + dcY(j) + '" stroke="#999999" stroke-opacity="0.25"/>';
    const ext = (p, q, col) => { const e = sub(q, p), k = 40 / Math.max(1e-9, Math.hypot(e[0], e[1])); return '<line x1="' + dcX(p[0] - e[0] * k) + '" y1="' + dcY(p[1] - e[1] * k) + '" x2="' + dcX(q[0] + e[0] * k) + '" y2="' + dcY(q[1] + e[1] * k) + '" stroke="' + col + '" stroke-opacity="0.35" stroke-dasharray="4,4"/>'; };
    if (r[0] || r[1]) svg += ext(a, b, 'blue');
    if (s[0] || s[1]) svg += ext(c, d, 'red');
    svg += '<line x1="' + dcX(a[0]) + '" y1="' + dcY(a[1]) + '" x2="' + dcX(b[0]) + '" y2="' + dcY(b[1]) + '" stroke="blue" stroke-width="3"/>';
    svg += '<line x1="' + dcX(c[0]) + '" y1="' + dcY(c[1]) + '" x2="' + dcX(d[0]) + '" y2="' + dcY(d[1]) + '" stroke="red" stroke-width="3"/>';
    if (L.kind === 'point' && !X) svg += '<circle cx="' + dcX(L.p[0]) + '" cy="' + dcY(L.p[1]) + '" r="5" fill="none" stroke="gray" stroke-dasharray="2,2"/>';
    if (X && X.kind === 'segment') svg += '<line x1="' + dcX(X.p[0]) + '" y1="' + dcY(X.p[1]) + '" x2="' + dcX(X.q[0]) + '" y2="' + dcY(X.q[1]) + '" stroke="darkorange" stroke-width="7" stroke-opacity="0.7"/>';
    if (X && X.kind === 'point') svg += '<circle cx="' + dcX(X.p[0]) + '" cy="' + dcY(X.p[1]) + '" r="6" fill="darkorange"/>';
    for (const [k, p] of Object.entries(dcPts)) svg += '<circle cx="' + dcX(p[0]) + '" cy="' + dcY(p[1]) + '" r="8" fill="' + (k < 'c' ? 'blue' : 'red') + '" fill-opacity="0.85" style="cursor: grab;" data-k="' + k + '"/><text x="' + (dcX(p[0]) + 11) + '" y="' + (dcY(p[1]) - 9) + '" font-size="16" font-style="italic" fill="' + (k < 'c' ? 'blue' : 'red') + '">' + k + '</text>';
    document.getElementById('dcfig').innerHTML = svg + '</svg>';
    const sg = v => v > 0 ? 'left' : v < 0 ? 'right' : 'on the line', f = v => Number.isInteger(v) ? String(v) : v.toFixed(3), pt = p => '(' + f(p[0]) + ', ' + f(p[1]) + ')';
    const lines = [
        'c is ' + sg(orient(a, b, c)) + ' of a→b and d is ' + sg(orient(a, b, d)) + '; a is ' + sg(orient(c, d, a)) + ' of c→d and b is ' + sg(orient(c, d, b)) + '.',
        'Directions u = b − a = ' + pt(r) + ', v = d − c = ' + pt(s) + ': u · v = ' + dot(r, s) + ', u × v = ' + cross(r, s) + ((r[0] || r[1]) && (s[0] || s[1]) ? ', angle ' + (angle(r, s) * 180 / Math.PI).toFixed(1) + '°.' : '.'),
        X ? (X.kind === 'point' ? 'The segments meet at ' + pt(X.p) + '.' : 'The segments overlap from ' + pt(X.p) + ' to ' + pt(X.q) + '.')
          : 'The segments do not meet' + (L.kind === 'point' ? '; their lines cross at ' + pt(L.p) + ' (t = ' + L.t.toFixed(3) + ', u = ' + L.u.toFixed(3) + ')' : L.kind === 'parallel' ? '; their lines are parallel' : '; they lie on one line') + '. Distance ' + segmentDistance(a, b, c, d).toFixed(3) + '.'
    ];
    document.getElementById('dcnote').innerHTML = lines.map(escapeHtml).join('<br/>');
}
function dcAt(ev) {
    const r = document.getElementById('dcsvg').getBoundingClientRect(), x = (ev.clientX - r.left) * DC_W / r.width, y = (ev.clientY - r.top) * DC_H / r.height;
    return [Math.max(0, Math.min(20, Math.round((x - 20) / DC_S))), Math.max(0, Math.min(13, Math.round((DC_H - 20 - y) / DC_S)))];
}
function dcInit() {
    const f = document.getElementById('dcfig');
    f.addEventListener('pointerdown', ev => { const k = ev.target.getAttribute && ev.target.getAttribute('data-k'); if (k) { dcDrag = k; f.setPointerCapture(ev.pointerId); ev.preventDefault(); } });
    f.addEventListener('pointermove', ev => { if (!dcDrag) return; const p = dcAt(ev); if (p[0] !== dcPts[dcDrag][0] || p[1] !== dcPts[dcDrag][1]) { dcPts[dcDrag] = p; dcDraw(); } });
    f.addEventListener('pointerup', () => { dcDrag = null; });
    dcDraw();
}
function dcPreset(name) {
    dcPts = { cross: { a: [3, 3], b: [16, 11], c: [5, 12], d: [14, 2] }, miss: { a: [2, 2], b: [16, 10], c: [3, 12], d: [8, 7] },
              touch: { a: [2, 2], b: [14, 8], c: [8, 5], d: [12, 12] }, overlap: { a: [1, 1], b: [13, 7], c: [7, 4], d: [19, 10] },
              parallel: { a: [2, 2], b: [14, 8], c: [2, 6], d: [14, 12] } }[name];
    dcDraw();
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="dcPreset('cross')">Crossing</button> <button onClick="dcPreset('miss')">Missing</button>
  <button onClick="dcPreset('touch')">Touching</button> <button onClick="dcPreset('overlap')">Overlapping</button>
  <button onClick="dcPreset('parallel')">Parallel</button>
  <div id="dcfig"></div>
  <p id="dcnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/geometry/basic-geometry.html">Basic Geometry</a>, <a rel="external" href="https://cp-algorithms.com/geometry/lines-intersection.html">Intersection Point of Lines</a> and <a rel="external" href="https://cp-algorithms.com/geometry/check-segments-intersection.html">Check if Two Segments Intersect</a> - cp-algorithms (e-maxx).</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/tree/main/content/geometry">KACTL geometry</a> - the KTH contest notebook: Point, sideOf, lineIntersection, SegmentIntersection, SegmentDistance, Angle.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/PL00009321">Adaptive Precision Floating-Point Arithmetic and Fast Robust Geometric Predicates</a> - Shewchuk (1997), Discrete and Computational Geometry.</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9780511804120">Computational Geometry in C</a> - O\'Rourke (1998), chapter 1 on area and segment intersection.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008).</li>',
]
page('dot-and-cross/index.html', 'Dot and Cross Products: Lines and Segments', body, 'cores/dot-and-cross.js', demo_js, demo_html, 'dcInit();', further)
