import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You stand $5$ metres from the middle of a round pond with a radius of $3$ metres. You stretch a string so that it just touches the edge. How long is it?</p>
<p>It is $4$ metres. Where the string touches the pond, it makes a right angle with the radius. And $3^2 + 4^2 = 5^2$.</p>
<p>Nearly everything about circles is this one triangle. Where does a line cut a circle? Where can you hear two radio stations? How long is the belt round two wheels? You find a right angle, and Pythagoras does the rest.</p>
<p>Programs need this for maps, for robots that must fit through a gap, and for belts and cables.</p>
<p>I like it because one picture answers so many questions, and you have known it since school.</p>

<h3 id="a-circle-and-a-line">A Line Through a Circle</h3>
<p>A path passes a pond with a radius of $5$ metres. Its nearest point is $3$ metres from the middle. How much of the path is under water?</p>
<p>Go from the middle to that nearest point. There you meet the path at a right angle. From there to the edge it is $\sqrt{5^2 - 3^2} = 4$ metres, to the left and to the right. So $8$ metres are under water.</p>
<p><b>That is the whole method.</b> Find the nearest point of the line. Then go the same way in both directions.</p>
<p><b>If the distance is larger than the radius</b>, there is no water on the path. If it is equal, the path only touches the pond.</p>
<p><b>How do you find the nearest point?</b> With the <a href="../dot-and-cross/index.html">dot product</a>. It tells you how far along the path you have to go until the middle is right beside you.</p>

<h3 id="two-circles">Two Radio Masts</h3>
<p>Two masts stand $14$ km apart. One reaches $13$ km, the other $15$ km. Where exactly do the two edges meet?</p>
<p>Draw a line from mast to mast. The two meeting points lie on both sides of it, at the same height. Call the way along the line $x$ and the height $h$. Then there are two right triangles:</p>
$$x^2 + h^2 = 13^2 \qquad (14 - x)^2 + h^2 = 15^2$$
<p>Subtract the first from the second. The $h^2$ disappears, and so does $x^2$. What is left is $196 - 28x = 56$, so $x = 5$. Then $h = \sqrt{169 - 25} = 12$.</p>
<p>So go $5$ km towards the other mast and $12$ km to either side.</p>
<p><b>First look whether they meet at all.</b> Compare the distance of the masts with the sum of the two radii. If it is larger, they are too far apart. Then compare it with the difference. If it is smaller, one circle lies inside the other.</p>

<h3 id="tangents">A Belt Round Two Wheels</h3>
<p>Two wheels have the radii $8$ and $3$, and their middles are $13$ apart. How long is the straight piece of the belt?</p>
<img src="img/tangents.svg" alt="two circles of different size with four lines that touch both: two blue outer ones, like a belt, and two red ones that cross between the circles; dashed radii meet each line at a right angle"/>
<p>There is a trick. Make both wheels smaller by $3$, at the same time. The small one becomes a point, and the large one has the radius $5$. The belt only moves a little to the side, and it stays just as long.</p>
<p>Now it is the string at the pond again. You stand $13$ from the middle, and the radius is $5$. So the string is $\sqrt{13^2 - 5^2} = 12$ long.</p>
<p><b>The red lines cross between the wheels.</b> With a belt like that, the second wheel turns the other way. Here you make the small wheel smaller and the large one <em>larger</em> by $3$. That gives $\sqrt{13^2 - 11^2} \approx 6.9$.</p>
<p>How many such lines are there? It depends on how the circles lie:</p>
<table class="steps words">
<thead><tr><th>the circles</th><th>lines that touch both</th></tr></thead>
<tbody>
<tr><td>apart</td><td>4</td></tr>
<tr><td>touch from outside</td><td>3</td></tr>
<tr><td>cross</td><td>2</td></tr>
<tr><td>touch from inside</td><td>1</td></tr>
<tr><td>one inside the other</td><td>0</td></tr>
</tbody>
</table>

<h3 id="shared-areas">How Much Do They Share?</h3>
<p>Back to the path and the pond with a radius of $5$. How large is the smaller part that the path cuts off?</p>
<p><b>Take a slice of cake and cut off the triangle.</b> The slice from the middle to the two ends of the path has an area of $23.2$. The triangle in it has $3 \cdot 4 = 12$. So $11.2$ square metres are left.</p>
<p>What two circles share is two such pieces, back to back. For the two masts it is about $239$ square kilometres.</p>
<p><b>A circle and a room.</b> A lamp shines $5$ metres in all directions, but there are walls. How much of the floor is lit? Go along the walls, and take one piece for each:</p>
<img src="img/pieces.svg" alt="a room with four walls and a circle round a point in it; the lit area is cut into four coloured pieces, one for each wall, that end at the circle or at the wall, whichever is nearer"/>
<p>Where the wall is farther away than the light reaches, the piece is a slice of cake. Where it is nearer, it is a triangle. If a wall runs the other way round, its piece counts as negative. With that it works for rooms of any shape, just as for the <a href="../polygon-area/index.html">area of a polygon</a>.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Compare squares, not roots.</b> To find out whether two circles meet, compare $14^2$ with $(13 + 15)^2$. With whole numbers that is exact. A root is rounded, and then circles that touch may seem to miss each other.</p>
<p><b>Touching is a knife edge.</b> When a line only just touches, a tiny error decides between no point, one and two. If your numbers come from measuring, allow a small margin.</p>
<p><b>Never take the root of a negative number.</b> Rounding can turn $0$ into $-0.0000001$. Test for that first and take $0$.</p>
<p><b>Two equal circles</b> in the same place have all points in common. Treat this case on its own.</p>
<p>In books a line that touches a circle is called a tangent, and what two circles share is a lens.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and arrows are pairs (x, y)
dot(u, v)  = u.x * v.x + u.y * v.y
side(v)    = (-v.y, v.x)          # a quarter turn

line_and_circle(c, r, a, d) {     # from a towards d
  f <- a + d * dot(c - a, d) / dot(d, d)
  h2 <- r^2 - dot(c - f, c - f)
  if h2 &lt; 0: return nothing
  k <- sqrt(h2 / dot(d, d))
  return f - k * d, f + k * d
}

two_circles(c1, r1, c2, r2) {
  v <- c2 - c1
  d2 <- dot(v, v)
  if d2 > (r1 + r2)^2: return nothing
  if d2 &lt; (r1 - r2)^2: return nothing
  x <- (d2 + r1^2 - r2^2) / (2 * d2)
  h <- sqrt(r1^2 / d2 - x^2)
  f <- c1 + x * v
  return f - h * side(v), f + h * side(v)
}

belts(c1, r1, c2, r2) {
  v <- c2 - c1
  for s in (+1, -1) {             # outside, crossed
    r <- r1 - s * r2
    h2 <- dot(v, v) - r^2
    if h2 &lt; 0: continue
    for t in (+1, -1) {
      n <- r * v + t * sqrt(h2) * side(v)
      n <- n / dot(v, v)
      output c1 + r1 * n, c2 + s * r2 * n
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the two circles, or the small handles on their right to make them larger. You see where they meet, all lines that touch both, and what they share. The straight line shows where it cuts each circle.</p>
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
    document.getElementById('cinote').innerHTML = escapeHtml(how + ' ' + nt + ' line' + (nt === 1 ? ' touches' : 's touch') + ' both (' + (nt - inner) + ' outside, ' + inner + ' crossed). They share an area of ' + lens.toFixed(0) + ', out of ' + (Math.PI * ciA.r * ciA.r).toFixed(0) + ' and ' + (Math.PI * ciB.r * ciB.r).toFixed(0) + '. The straight line cuts them in ' + segPts.map(P => P.length).join(' and ') + ' points.');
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
  <button onClick="ciPreset('nested')">One inside the other</button>
  <div id="cifig"></div>
  <p id="cinote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/geometry/circle-line-intersection.html">Circle-Line Intersection</a>, <a rel="external" href="https://cp-algorithms.com/geometry/circle-circle-intersection.html">Circle-Circle Intersection</a> and <a rel="external" href="https://cp-algorithms.com/geometry/tangents-to-two-circles.html">Common Tangents to Two Circles</a> - cp-algorithms (e-maxx).</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/tree/main/content/geometry">KACTL geometry</a> - CircleLine, CircleIntersection, CircleTangents and CirclePolygonIntersection in the KTH contest notebook.</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9780511804120">Computational Geometry in C</a> - O\'Rourke (1998).</li>',
]
page('circles/index.html', 'Circles: Intersections, Tangents and Shared Areas', body, 'cores/circles.js', demo_js, demo_html, 'ciInit();', further)
