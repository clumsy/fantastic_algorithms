import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You stand $5$ metres from the centre of a round pond with a radius of $3$
metres, and stretch a string so that it just touches the edge. How long is it?
$4$ metres. The string meets the radius at a right angle, and
$3^2 + 4^2 = 5^2$. Almost everything about circles is this one triangle.</p>
<p>This post describes the circle computations that contest notebooks and geometry libraries carry next to
the line tests of <a href="../dot-and-cross/index.html">Dot and Cross Products: Lines and Segments</a>: where a circle
meets a line, where two circles meet, the tangent lines from a point and the common tangents of two circles,
and two areas, the lens two circles share and the part of a circle inside a polygon. Each one comes down to a
right triangle. Drop a perpendicular from the centre, and Pythagoras says how far the answer lies from its
foot.</p>
<p>These come up when finding the coverage of a sensor or antenna, routing a belt or a cable around pulleys,
which is what the common tangents give, and testing whether a robot of round shape fits through a gap.</p>
<p>I like
them because one picture, a radius meeting a line at a right angle, solves all of them.</p>

<h3 id="a-circle-and-a-line">A Circle and a Line</h3>
<p>Let the line pass through $a$ with direction $d$, and the circle have centre $c$ and radius $r$. The point
of the line nearest the centre is the foot $f = a + t\,d$ with $t = (c - a) \cdot d / |d|^2$, at distance
$h_c = |(c - a) \times d| / |d|$ from $c$. If $h_c > r$ the line misses the circle; if $h_c = r$ it touches at $f$; otherwise
it cuts the circle at $f \pm \sqrt{r^2 - h_c^2}\; d / |d|$. With integer input the case is decided exactly by the sign of
$r^2 |d|^2 - ((c - a) \times d)^2$, and only the two points themselves need a square root. The code returns them in
order along the line, which is what clipping a segment to a circle needs.</p>

<h3 id="two-circles">Two Circles</h3>
<p>Subtracting the equations of two circles, $|p - c_1|^2 = r_1^2$ and $|p - c_2|^2 = r_2^2$, cancels the
$|p|^2$ terms and leaves the equation of a line, the <em>radical axis</em>. Any common point lies on it, so
two circles meet where one of them meets that line. To find it, put $c_1$ at the origin and $c_2$ at $(d, 0)$,
with $d = |c_2 - c_1|$. The two circles are
$$x^2 + y^2 = r_1^2 \tag{1}$$
$$(x - d)^2 + y^2 = r_2^2 \tag{2}$$
Subtracting (2) from (1) cancels $x^2$ and $y^2$ and leaves $2 d x - d^2 = r_1^2 - r_2^2$, so the radical axis
is the vertical line
$$x = \frac{d^2 + r_1^2 - r_2^2}{2d}, \tag{3}$$
perpendicular to the line of centres at that distance from $c_1$. The two points are
$\sqrt{r_1^2 - x^2}$ either side of it. Which case applies is three comparisons of $d^2$ with $(r_1 + r_2)^2$
and $(r_1 - r_2)^2$: apart, touching outside, crossing, touching inside, or one inside the other. Two equal circles
with the same centre share every point, and the code reports that case separately.</p>

<h3 id="tangents">Tangents</h3>
<p>A tangent touches the circle where it is perpendicular to the radius. From a point $p$ at distance $d$
from the centre, the radius, the tangent and the segment to the centre form a right triangle with
hypotenuse $d$, so the touch points lie $r^2/d$ along the way to $p$ and $r\sqrt{d^2 - r^2}/d$ to either side.</p>
<p>A common tangent of two circles is a line at distance $r_1$ from $c_1$ and $r_2$ from $c_2$. With a unit
normal $n$, that means $n \cdot c_1 + e = \pm r_1$ and $n \cdot c_2 + e = \pm r_2$ for some offset $e$. Subtracting
gives $n \cdot (c_2 - c_1) = r_1 - r_2$ for the <em>outer</em> tangents, with both circles on the same side,
and $r_1 + r_2$ for the <em>inner</em> ones, which pass between them. Each is a unit vector with a prescribed
dot product with $c_2 - c_1$: two solutions, one, or none. So two circles apart have four common tangents,
three when they touch outside, two when they cross, one when they touch inside, and none when one holds the
other.</p>
<img src="img/tangents.svg" alt="two circles of different sizes with their four common tangents: two outer ones in blue that keep both centres on one side, two inner ones in red that cross between the circles; dashed radii meet each tangent at a right angle" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="shared-areas">Shared Areas</h3>
<p>The lens two crossing circles share is two circular segments, one cut from each circle by the common chord.
A segment of a circle of radius $r$ with half-angle $\alpha$ has area $r^2(\alpha - \sin\alpha\cos\alpha)$, and
the law of cosines gives $\cos\alpha_1 = (d^2 + r_1^2 - r_2^2)/(2 d r_1)$.</p>
<p>The part of a circle inside a polygon is a sum over the edges, like <a href="../polygon-area/index.html">Polygon Area and Point in Polygon</a>. The shoelace formula adds the signed area of the
triangle from the origin to each edge; here, put the origin at the centre and add the signed area the disc
shares with each triangle $(c, p, q)$. Edges entirely outside the circle contribute a sector,
$\tfrac12 r^2 \theta$ for the angle $\theta$ the edge spans. An edge that cuts the circle contributes a sector, then a
triangle up to the stretch of edge inside the circle, then another sector.</p>
<p>Pieces from edges seen
clockwise from the centre are negative and cancel what lies outside, so the method works for any simple polygon,
convex or not. The code matched counting the cells of a $600 \times 600$ grid for random circles and star-shaped
polygons, to within the grid's own error.</p>
<img src="img/pieces.svg" alt="a quadrilateral and a circle around a point inside it; the shared area is split into four coloured pieces, one per edge, each bounded by arcs of the circle where the edge lies outside it and by the edge where it lies inside" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
dot(u, v) = u.x * v.x + u.y * v.y;  |v| = sqrt(dot(v, v))
perp(v)   = (-v.y, v.x)                 # v turned a quarter turn left

circle_line(c, r, a, d) {                 # line a + t * d
  f <- a + d * dot(c - a, d) / dot(d, d)   # foot of the perpendicular from c
  h2 <- r^2 - |c - f|^2
  if h2 < 0: return none
  return f - d * sqrt(h2 / dot(d, d)), f + d * sqrt(h2 / dot(d, d))
}

circle_circle(c1, r1, c2, r2) {
  v <- c2 - c1; d2 <- dot(v, v)
  if d2 > (r1 + r2)^2 or d2 < (r1 - r2)^2: return none
  x <- (d2 + r1^2 - r2^2) / (2 * d2)         # along v, as a fraction of |v|
  f <- c1 + x * v
  h <- sqrt(r1^2 / d2 - x^2)
  return f - h * perp(v), f + h * perp(v)
}

common_tangents(c1, r1, c2, r2) {
  for s in (+1, -1) {                      # outer, inner
    d <- c2 - c1; dr <- r1 - s * r2; h2 <- dot(d, d) - dr^2
    if h2 < 0: continue
    for sign in (-1, +1) {
      n <- (d * dr + perp(d) * sqrt(h2) * sign) / dot(d, d)     # unit normal
      output the line through c1 + r1 * n and c2 + s * r2 * n
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the two centres, or the handles on the right of each circle to change its radius. The drawing shows
where the circles meet, their common tangents, and the shaded lens, and the line shows where the segment
$a b$ meets each circle.</p>
'''
demo_js = ESC + r'''

let ciA = { c: [150, 160], r: 90 }, ciB = { c: [270, 150], r: 60 }, ciSeg = [[40, 290], [460, 40]], ciDrag = null;
const CI_W = 480, CI_H = 320;
function ciDraw() {
    const f = v => v.toFixed(1), pt = p => '(' + f(p[0]) + ', ' + f(CI_H - p[1]) + ')';
    let svg = '<svg id="cisvg" viewBox="0 0 ' + CI_W + ' ' + CI_H + '" width="' + CI_W + '" style="max-width: 100%; touch-action: none;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="two circles with draggable centres and radii">';
    const T = commonTangents(ciA, ciB), X = circleCircle(ciA, ciB), lens = lensArea(ciA, ciB);
    if (X.kind === 'points' && X.points.length === 2) {
        const [p, q] = X.points, arcA = cross(sub(p, ciA.c), sub(q, ciA.c)) > 0 ? 1 : 0;
        const big = (K, o) => dot(sub(o.c, K.c), sub(o.c, K.c)) < Math.abs(K.r * K.r - o.r * o.r) && K.r < o.r ? 1 : 0;
        svg += '<path d="M' + p + ' A' + ciA.r + ',' + ciA.r + ' 0 ' + big(ciA, ciB) + ' ' + arcA + ' ' + q + ' A' + ciB.r + ',' + ciB.r + ' 0 ' + big(ciB, ciA) + ' ' + arcA + ' ' + p + ' Z" fill="darkorange" fill-opacity="0.25" stroke="none"/>';
    }
    T.forEach(({ p, q, inner }) => { const e = sub(q, p), L = Math.hypot(e[0], e[1]) || 1, k = 600 / L, u = L > 1e-9 ? e : perp(sub(p, ciA.c)); const kk = L > 1e-9 ? k : 600 / Math.hypot(u[0], u[1]);
        svg += '<line x1="' + f(p[0] - u[0] * kk) + '" y1="' + f(p[1] - u[1] * kk) + '" x2="' + f(p[0] + u[0] * kk) + '" y2="' + f(p[1] + u[1] * kk) + '" stroke="' + (inner ? 'red' : 'blue') + '" stroke-opacity="0.6"/>'; });
    for (const [K, col] of [[ciA, 'currentColor'], [ciB, 'currentColor']]) svg += '<circle cx="' + K.c[0] + '" cy="' + K.c[1] + '" r="' + K.r + '" fill="none" stroke="' + col + '" stroke-width="2"/>';
    svg += '<line x1="' + ciSeg[0][0] + '" y1="' + ciSeg[0][1] + '" x2="' + ciSeg[1][0] + '" y2="' + ciSeg[1][1] + '" stroke="darkgreen" stroke-width="2"/>';
    const segPts = [ciA, ciB].map(K => circleLine(K, ciSeg[0], ciSeg[1]).filter(p => dot(sub(p, ciSeg[0]), sub(p, ciSeg[1])) <= 0));
    segPts.flat().forEach(p => svg += '<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="4.5" fill="darkgreen"/>');
    if (X.points) X.points.forEach(p => svg += '<circle cx="' + f(p[0]) + '" cy="' + f(p[1]) + '" r="5" fill="darkorange"/>');
    const handles = { A: ciA.c, B: ciB.c, rA: [ciA.c[0] + ciA.r, ciA.c[1]], rB: [ciB.c[0] + ciB.r, ciB.c[1]], s0: ciSeg[0], s1: ciSeg[1] };
    for (const [k, p] of Object.entries(handles)) svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="' + (k[0] === 'r' ? 6 : 7) + '" fill="' + (k[0] === 's' ? 'darkgreen' : k[0] === 'r' ? 'gray' : 'currentColor') + '" fill-opacity="0.8" style="cursor: grab;" data-k="' + k + '"/>';
    document.getElementById('cifig').innerHTML = svg + '</svg>';
    const d = Math.hypot(ciB.c[0] - ciA.c[0], ciB.c[1] - ciA.c[1]);
    const how = X.kind === 'same' ? 'The circles are the same.' : X.points.length === 2 ? 'The circles cross at ' + X.points.map(pt).join(' and ') + '.' : X.points.length === 1 ? 'The circles touch at ' + pt(X.points[0]) + '.' : d > ciA.r + ciB.r ? 'The circles are apart.' : 'One circle is inside the other.';
    const nt = T.length, inner = T.filter(t => t.inner).length;
    document.getElementById('cinote').innerHTML = escapeHtml(how + ' ' + nt + ' common tangent' + (nt === 1 ? '' : 's') + ' (' + (nt - inner) + ' outer, ' + inner + ' inner). Shared area ' + lens.toFixed(0) + ' of ' + (Math.PI * ciA.r * ciA.r).toFixed(0) + ' and ' + (Math.PI * ciB.r * ciB.r).toFixed(0) + '. The segment meets the circles at ' + segPts.map(P => P.length).join(' and ') + ' points.');
}
function ciAt(ev) { const r = document.getElementById('cisvg').getBoundingClientRect(); return [Math.round(Math.max(0, Math.min(CI_W, (ev.clientX - r.left) * CI_W / r.width))), Math.round(Math.max(0, Math.min(CI_H, (ev.clientY - r.top) * CI_H / r.height)))]; }
function ciInit() {
    const fg = document.getElementById('cifig');
    fg.addEventListener('pointerdown', ev => { const k = ev.target.getAttribute && ev.target.getAttribute('data-k'); if (k) { ciDrag = k; fg.setPointerCapture(ev.pointerId); ev.preventDefault(); } });
    fg.addEventListener('pointermove', ev => {
        if (!ciDrag) return;
        const p = ciAt(ev);
        if (ciDrag === 'A') ciA.c = p; else if (ciDrag === 'B') ciB.c = p;
        else if (ciDrag === 'rA') ciA.r = Math.max(5, Math.round(Math.hypot(p[0] - ciA.c[0], p[1] - ciA.c[1])));
        else if (ciDrag === 'rB') ciB.r = Math.max(5, Math.round(Math.hypot(p[0] - ciB.c[0], p[1] - ciB.c[1])));
        else ciSeg[ciDrag === 's0' ? 0 : 1] = p;
        ciDraw();
    });
    fg.addEventListener('pointerup', () => { ciDrag = null; });
    ciDraw();
}
function ciPreset(name) {
    const P = { cross: [[150, 160, 90], [270, 150, 60]], apart: [[120, 160, 70], [370, 150, 50]], outside: [[150, 160, 90], [290, 160, 50]], inside: [[200, 160, 110], [250, 160, 60]], nested: [[220, 160, 120], [240, 170, 40]] }[name];
    ciA = { c: [P[0][0], P[0][1]], r: P[0][2] }; ciB = { c: [P[1][0], P[1][1]], r: P[1][2] };
    ciDraw();
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="ciPreset('cross')">Crossing</button> <button onClick="ciPreset('apart')">Apart</button>
  <button onClick="ciPreset('outside')">Touching outside</button> <button onClick="ciPreset('inside')">Touching inside</button>
  <button onClick="ciPreset('nested')">Nested</button>
  <div id="cifig"></div>
  <p id="cinote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/geometry/circle-line-intersection.html">Circle-Line Intersection</a>, <a rel="external" href="https://cp-algorithms.com/geometry/circle-circle-intersection.html">Circle-Circle Intersection</a> and <a rel="external" href="https://cp-algorithms.com/geometry/tangents-to-two-circles.html">Common Tangents to Two Circles</a> - cp-algorithms (e-maxx).</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/tree/main/content/geometry">KACTL geometry</a> - CircleLine, CircleIntersection, CircleTangents and CirclePolygonIntersection in the KTH contest notebook.</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9780511804120">Computational Geometry in C</a> - O\'Rourke (1998).</li>',
]
page('circles/index.html', 'Circles: Intersections, Tangents and Shared Areas', body, 'cores/circles.js', demo_js, demo_html, 'ciInit();', further)
