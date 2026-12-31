import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You walk from $(0, 0)$ towards $(3, 1)$, and there is a tree at $(1, 2)$. Is it on your left or on your right? Compute
$3 \cdot 2 - 1 \cdot 1 = 5$. It is positive, so the tree is on your left.</p>
<p>That is all, without angles and without roots. You can answer many questions in this way. Is something in front of you or behind you? Does
a fence block your way, and where do you hit it? How far is the tree from the path?</p>
<p>Games ask such questions in every frame, and maps, drawing programs and robots ask them too. The
<a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a>, <a href="../polygon-area/index.html">Polygon Area and Point in
Polygon</a> and <a href="../segment-intersection/index.html">Segment Intersection by Sweep</a> are built on them.</p>
<p>I like it because two lines of arithmetic replace all the trigonometry.</p>

<h3 id="left-or-right">Left or Right?</h3>
<p>Around you are a tree, a stone and a well. You look towards $(3, 1)$. To see on which side something is, multiply crosswise: $3$ times
its $y$, minus $1$ times its $x$:</p>
<table class="steps">
<thead><tr><th></th><th>at</th><th>3 · y</th><th>1 · x</th><th>minus</th><th></th></tr></thead>
<tbody>
<tr><td>tree</td><td>(1, 2)</td><td>6</td><td>1</td><td class="result">5</td><td>left</td></tr>
<tr><td>stone</td><td>(2, 0)</td><td>0</td><td>2</td><td class="result">−2</td><td>right</td></tr>
<tr><td>well</td><td>(6, 2)</td><td>6</td><td>6</td><td class="result">0</td><td>ahead</td></tr>
</tbody>
</table>
<p>More than $0$ is left, less than $0$ is right, and $0$ is exactly on your line:</p>
<img src="img/walk.svg" alt="a grid with you at (0, 0) looking along an arrow to (3, 1); the tree at (1, 2) is left of the line with the number 5, the stone at (2, 0) right of it with the number -2, and the well at (6, 2) lies on the line with the number 0" style="display: block; width: 85%; margin: 2em auto;"/>
<p><b>This is the cross product.</b> For two arrows $u$ and $v$ it is
$$u \times v = u_x v_y - u_y v_x.$$</p>
<p><b>And if you don't start at $(0, 0)$?</b> Take away the place where you stand. You stand at $(2, 1)$ and look to $(5, 2)$, and a tree
is at $(3, 3)$. Then the arrows are $(3, 1)$ and $(1, 2)$ again, and the tree is on your left. So for any three points $a$, $b$ and $c$ take
$(b - a) \times (c - a)$. Most programs call this $\text{orient}(a, b, c)$.</p>

<h3 id="two-products">In Front or Behind?</h3>
<p>Now multiply straight and add: $3$ times its $x$, plus $1$ times its $y$:</p>
<table class="steps">
<thead><tr><th></th><th>at</th><th>3 · x</th><th>1 · y</th><th>plus</th><th></th></tr></thead>
<tbody>
<tr><td>tree</td><td>(1, 2)</td><td>3</td><td>2</td><td class="result">5</td><td>in front</td></tr>
<tr><td>dog</td><td>(−1, 1)</td><td>−3</td><td>1</td><td class="result">−2</td><td>behind</td></tr>
<tr><td>lamp</td><td>(−1, 3)</td><td>−3</td><td>3</td><td class="result">0</td><td>beside</td></tr>
</tbody>
</table>
<p>At $0$ it stands at a right angle to your way. This is the dot product, $u \cdot v = u_x v_x + u_y v_y$.</p>
<p><b>Together they give the angle.</b> The tree has $5$ for the side and $5$ for the front. As much one as the other, so it stands at $45$
degrees to your left. A program gets this from $\operatorname{atan2}(5, 5)$.</p>
<p><b>What do the numbers measure?</b> The dot product is the length of $u$ times the shadow that $v$ throws on it. The cross product is an
area, that of the parallelogram between the two arrows:</p>
<img src="img/products.svg" alt="vectors u and v from one point; the blue shadow of v on u is the dot product divided by the length of u, and the shaded parallelogram spanned by u and v is the cross product" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="do-two-segments-intersect">Does the Fence Block Your Way?</h3>
<p>Between the tree and the stone is a fence. You walk from $(0, 0)$ to $(3, 1)$ and stop there. Do you run into it?</p>
<p><b>First question.</b> The tree has $5$ and the stone $-2$. One is on your left and the other on your right, so the fence crosses your
line. But perhaps you stop before you get there.</p>
<p><b>Second question.</b> Stand at the tree and look along the fence. The start of your walk is at $-4$, on the right. The end is at $3$, on the left.
So your walk crosses the line of the fence too, and you run into it.</p>
<p>You need both. In the right picture the ends of the fence $cd$ are on different sides of $ab$, but $a$ and $b$ are on the same side of the
fence:</p>
<img src="img/straddle.svg" alt="left: segments ab and cd cross, each one's endpoints on opposite sides of the other; right: c and d straddle the line ab, but a and b are both on one side of the line through c and d, so they do not cross" style="display: block; width: 85%; margin: 2em auto;"/>
<p><b>If one of the four numbers is $0$,</b> that point is exactly on the other line. Then they touch if it also lies between the two ends, and
for that you compare $x$ and $y$.</p>

<h3 id="where-two-lines-meet">Where Do You Hit It?</h3>
<p>You know this already. The tree is $5$ away from your line on one side, and the stone is $2$ away on the other. So your line cuts the fence in
the ratio of $5$ to $2$. Seen from the tree, that is after $\frac{5}{7}$ of the fence:</p>
<img src="img/fence.svg" alt="the walk from (0, 0) to (3, 1) and the fence from the tree at (1, 2) to the stone at (2, 0); the walk cuts the fence into a part of 5 on the side of the tree and a part of 2 on the side of the stone, at about (1.71, 0.57)" style="display: block; width: 70%; margin: 2em auto;"/>
<p>From the tree to the stone it is $1$ to the right and $2$ down. Go $\frac{5}{7}$ of that. You get to
$1 + \frac{5}{7} = \frac{12}{7}$ and $2 - \frac{10}{7} = \frac{4}{7}$, about $(1.71, 0.57)$.</p>
<p><b>In general</b> you walk from $a$ to $b$, and the fence goes from $c$ to $d$. Let $s$ and $t$ be the numbers of $c$ and $d$, here $5$ and
$-2$. The two lines meet at
$$c + \frac{s}{s - t}\,(d - c).$$
Up to here everything was adding and multiplying. This is the only place where you divide. If $s$ and $t$ are equal, there is nothing to divide
by, and the lines are parallel.</p>

<h3 id="distances">How Far Is It from the Path?</h3>
<p>The $5$ of the tree isn't a distance yet. It is an area, and its base is your arrow, $\sqrt{10} \approx 3.16$ long. Divide the area by the base,
and the tree is $1.58$ away from the path.</p>
<p><b>Which place on the path is nearest?</b> Take the dot product, $5$, and divide it by the square of the length, $10$. That is
$\frac{1}{2}$, so it is halfway, at $(1.5, 0.5)$.</p>
<p><b>Mind the ends.</b> If you get less than $0$, the nearest place is where you start, and if you get more than $1$, it is where you stop.
And if two fences don't meet, they are nearest at one of their four ends. Try all four, and take the smallest.</p>

<h3 id="sorting-by-angle">Sorting by Angle</h3>
<p>Turn round once, to the left. In which order do you see the things around you? You could compute their angles, but then you have to round.
The cross product compares two of them exactly. If the second one is on the left of the first, you see the first one earlier.</p>
<p><b>That only works for half a turn.</b> Something at $200$ degrees is to the right of where you look at the start. So sort the things of the
first half and those of the second half by themselves. <a href="../half-plane-intersection/index.html">Half-Plane Intersection</a> and
<a href="../minkowski-sum/index.html">Minkowski Sums of Convex Polygons</a> begin with this.</p>

<h3 id="what-goes-wrong">What Goes Wrong</h3>
<p>Look towards $(0.3, 0.1)$. The point $(0.9, 0.3)$ is exactly ahead. But a computer says $-0.000\,000\,000\,000\,000\,014$, so it is on the
right. If you turn $x$ and $y$ round, it says that the point is on the left. The computer rounds $0.1$ and $0.3$, and then $0$ isn't $0$ any more.</p>
<p><b>Use whole numbers if you can.</b> $(3, 1)$ and $(9, 3)$ give exactly $0$. In JavaScript this is safe as long as no coordinate is larger than
$33$ million. After that the products get too large, so take BigInt.</p>
<p><b>If it must be decimals,</b> there is a method by Jonathan Shewchuk that always finds the right side. It computes more digits only when the
result is too close to $0$. Don't ask the same question in two ways, because you may get two answers.</p>
<p><b>Test the special cases.</b> Fences that only touch, that are parallel, or that lie on top of each other are where programs fail. The code here
got $60{,}000$ random pairs right, $768$ of them on top of each other.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and arrows are (x, y)
dot(u, v)   = u.x * v.x + u.y * v.y
cross(u, v) = u.x * v.y - u.y * v.x

# more than 0: c is left of the way from a to b
side(a, b, c) = cross(b - a, c - a)

# p is on the way from a to b, ends included
touches(a, b, p) = side(a, b, p) = 0
    and p.x is between a.x and b.x
    and p.y is between a.y and b.y

segments_intersect(a, b, c, d) {
  if side(a, b, c) and side(a, b, d) have different signs
     and side(c, d, a) and side(c, d, b) too: return true
  return touches(a, b, c) or touches(a, b, d)
      or touches(c, d, a) or touches(c, d, b)
}

lines_meet(a, b, c, d) {
  s <- side(a, b, c)
  t <- side(a, b, d)
  if s = t: return "parallel"
  return c + s / (s - t) * (d - c)
}

distance_to_segment(a, b, p) {
  t <- dot(p - a, b - a) / dot(b - a, b - a)
  t <- 0 if t < 0, 1 if t > 1
  return length of p - (a + t * (b - a))
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the walk and the fence from above, four times as large. Drag the four points, and see what
changes. They snap to whole numbers, so you can also make them touch.</p>
'''
demo_js = ESC + r'''

let dcPts = { a: [3, 2], b: [15, 6], c: [7, 10], d: [11, 2] }, dcDrag = null;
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
    const sg = v => v > 0 ? 'on the left' : v < 0 ? 'on the right' : 'on the line', f = v => Number.isInteger(v) ? String(v) : v.toFixed(3), pt = p => '(' + f(p[0]) + ', ' + f(p[1]) + ')';
    const lines = [
        'From a to b, c is ' + sg(orient(a, b, c)) + ' (' + cross(r, sub(c, a)) + ') and d is ' + sg(orient(a, b, d)) + ' (' + cross(r, sub(d, a)) + '). From c to d, a is ' + sg(orient(c, d, a)) + ' (' + cross(s, sub(a, c)) + ') and b is ' + sg(orient(c, d, b)) + ' (' + cross(s, sub(b, c)) + ').',
        'The arrows are ' + pt(r) + ' and ' + pt(s) + '. Dot product ' + dot(r, s) + ', cross product ' + cross(r, s) + ((r[0] || r[1]) && (s[0] || s[1]) ? ', angle ' + (angle(r, s) * 180 / Math.PI).toFixed(1) + '°.' : '.'),
        X ? (X.kind === 'point' ? 'The segments meet at ' + pt(X.p) + '.' : 'The segments overlap from ' + pt(X.p) + ' to ' + pt(X.q) + '.')
          : 'The segments do not meet' + (L.kind === 'point' ? ', but their lines do, at ' + pt(L.p) : L.kind === 'parallel' ? '; their lines are parallel' : '; they lie on one line') + '. They are ' + segmentDistance(a, b, c, d).toFixed(3) + ' apart.'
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
    dcPts = { cross: { a: [3, 2], b: [15, 6], c: [7, 10], d: [11, 2] }, miss: { a: [2, 2], b: [16, 10], c: [3, 12], d: [8, 7] },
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
