import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Hammer some nails into a board and snap a rubber band around them. It
comes to rest on the outermost nails and ignores the rest. The shape it
takes is the convex hull: the smallest convex polygon containing all the
points.</p>
<p>A program has no rubber band. Andrew's monotone chain algorithm sorts the points and
then makes one pass in each direction with a stack, $O(n \log n)$ in
total, and handles collinear and duplicate points without special
cases. The hull is the first step of many geometric computations, such
as the farthest pair, found here with rotating calipers. I'm fond of it
because the whole test is the sign of one cross product.</p>

<h3 id="turning-left">Turning Left</h3>
<p>For three points $o$, $a$, $b$, the cross product $(a - o) \times (b
- o) = (a_x - o_x)(b_y - o_y) - (a_y - o_y)(b_x - o_x)$ is positive when
the path $o \to a \to b$ turns left, negative when it turns right, and
zero when the points are collinear. From $(0, 0)$ by way of $(2, 0)$ to
$(3, 1)$ it is $2 \cdot 1 - 0 \cdot 3 = 2$, a left turn.</p>
<p>Imagine driving along the bottom of the points from left to right.
You should only ever have to steer left. If you must steer right to
reach the next point, the last one was a detour into the inside. Drop
it, and look again.</p>
<p>Sort the points by $x$, breaking
ties by $y$. Walk them left to right, pushing each onto a stack; before
pushing, pop the top while the last two stack points and the new point
fail to turn left. What remains is the <em>lower hull</em> (blue). The
same walk right to left gives the <em>upper hull</em> (red). Step through
it below; you can also drag the points, click to add one, or double-click
one to remove it:</p>
<div id="hullfig"><img src="img/hull.svg" alt="sixteen points with their lower hull in blue and upper hull in red" style="display: block; width: 60%; margin: 2em auto;"/></div>
<p>Each point is pushed once and popped at most once per half, so after
sorting the work is linear. Using "at most zero" rather than "below
zero" as the popping test drops collinear points from the hull, keeping
only its corners.</p>

<h3 id="rotating-calipers">Rotating Calipers</h3>
<p>The farthest pair of points is a pair of hull vertices. Rotate a pair
of parallel lines around the hull, one touching each side: for each
hull edge in turn, advance a second pointer to the vertex farthest from
that edge, which only ever moves forward. Each such antipodal pair is a
candidate, and both pointers go around once, so the diameter costs
$O(h)$ for a hull of $h$ vertices. Of $10^6$ random points in a disk,
$336$ were on the hull, found in $0.65$ seconds in Node; in a square
only $35$, since the hull of random points in a polygon grows only
logarithmically. The same turning lines, or a turning
rectangle, give the width and the least bounding rectangle in
<a href="../rotating-calipers/index.html">Rotating Calipers: Width and Bounding Rectangles</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
cross(a, b, c) = (b.x - a.x) * (c.y - a.y) - (b.y - a.y) * (c.x - a.x)   # > 0: a, b, c turn left

convex_hull(points) {
  sort points by (x, y)
  lower <- []
  for p in points {
    while |lower| >= 2 and cross(lower[-2], lower[-1], p) <= 0: pop lower
    push p onto lower
  }
  upper <- the same over the points in reverse order
  return lower without its last point, then upper without its last point
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click to add points, or scatter random ones. The hull is blue and its
diameter red.</p>
'''
demo_js = ESC + r'''

const HULL_CODE = ['sort the points by (x, y)', 'for p in the points (then backwards, for the upper hull) {', '  while the last two stack points and p do not turn left: pop', '  push p', 'the hull: the lower half, then the upper half'];
const hullPts = [[46, 150], [46, 72], [98, 280], [150, 254], [150, 124], [228, 254], [228, 98], [254, 124], [332, 98], [358, 72], [358, 46], [436, 124], [436, 72], [488, 280], [488, 150], [514, 306]];
let hullPlayer = null;
function hullDrawStep(f) {
    const P = hullPts, W = 560, H = 380;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const chain = (idx, col) => idx.length > 1 ? '<polyline points="' + idx.map(i => P[i].join(',')).join(' ') + '" fill="none" stroke="' + col + '" stroke-width="2.5"/>' : '';
    svg += chain(f.lower, 'blue') + chain(f.upper, 'red');
    if (f.line === 4 && f.lower.length && f.upper.length) svg += chain([f.upper[f.upper.length - 1], f.lower[0]], 'red');
    if (f.popped !== undefined) { const [x, y] = P[f.popped]; svg += '<line x1="' + (x - 9) + '" y1="' + (y - 9) + '" x2="' + (x + 9) + '" y2="' + (y + 9) + '" stroke="gray" stroke-width="2"/><line x1="' + (x - 9) + '" y1="' + (y + 9) + '" x2="' + (x + 9) + '" y2="' + (y - 9) + '" stroke="gray" stroke-width="2"/>'; }
    const onHull = new Set(f.lower.concat(f.upper));
    P.forEach(([x, y], i) => {
        svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="7" fill="' + (onHull.has(i) ? 'black' : 'white') + '" stroke="' + (i === f.cur ? 'darkorange' : 'black') + '" stroke-width="' + (i === f.cur ? 3 : 1.5) + '" style="cursor: grab;"/>';
    });
    return svg + '</svg>';
}
// the question before a step (player.js)
function hullAsk(f, g) {
    if ((f.line !== 1 && f.line !== 2) || f[f.half].length < 2) return null;
    return { q: 'Walk over the last two points of the ' + f.half + ' hull and on to the orange one. Do you turn left at the last point?', a: ['yes, so it stays', 'no, so it goes'], right: g.line === 3 ? 0 : 1,
        why: 'Going round the hull you only ever turn left. ' + (g.line === 3 ? 'That is so here.' : 'Here you don’t, so the last point isn’t a corner.') };
}

function hullInit() {
    const host = document.getElementById('hullfig');
    hullPlayer = new Player(host, { code: HULL_CODE, frames: [], draw: hullDrawStep, ask: hullAsk });
    const steps = () => hullSteps(hullPts.map(([x, y]) => [x, 380 - y]));      // SVG y points down; the algorithm's points up
    const refresh = () => { const fr = steps(), at = hullPlayer.i; hullPlayer.load(fr); hullPlayer.go(at > 0 ? fr.length - 1 : 0); };
    editable(hullPlayer.view, { points: hullPts, add: true, remove: true, onChange: refresh });
    hullPlayer.load(steps());
}


let chP = [];
function chDraw(msg) {
    const st = { pops: 0 }, H = chP.length ? convexHull(chP, st) : [], D = H.length ? diameter(H) : null, S = 380;
    let svg = '<svg id="chsvg" viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg">';
    if (H.length > 1) svg += '<polygon points="' + H.map(p => p[0] * S + ',' + p[1] * S).join(' ') + '" fill="#eef2ff" stroke="blue" stroke-width="1.5"/>';
    if (D && D.d > 0) svg += '<line x1="' + D.pair[0][0] * S + '" y1="' + D.pair[0][1] * S + '" x2="' + D.pair[1][0] * S + '" y2="' + D.pair[1][1] * S + '" stroke="red" stroke-width="1.5" stroke-dasharray="4 3"/>';
    const small = chP.length > 2000;
    for (const p of chP) svg += '<circle cx="' + p[0] * S + '" cy="' + p[1] * S + '" r="' + (small ? 0.8 : 3) + '" fill="black"/>';
    document.getElementById('chout').innerHTML = svg + '</svg><p>' + escapeHtml(msg) + ' ' + chP.length.toLocaleString() + ' points, ' + H.length + ' on the hull, ' + st.pops.toLocaleString() + ' pops' + (D ? ', diameter ' + (D.d * S).toFixed(1) + ' px' : '') + '.</p>';
    document.getElementById('chsvg').addEventListener('click', ev => { const r = ev.currentTarget.getBoundingClientRect(); chP.push([(ev.clientX - r.left) / r.width, (ev.clientY - r.top) / r.height]); chDraw('Added a point.'); });
}
function chRandom(n, disk) {
    chP = Array.from({ length: n }, () => { if (!disk) return [0.05 + 0.9 * Math.random(), 0.05 + 0.9 * Math.random()]; const a = Math.random() * 2 * Math.PI, r = 0.45 * Math.sqrt(Math.random()); return [0.5 + r * Math.cos(a), 0.5 + r * Math.sin(a)]; });
    chDraw('Random points.');
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="chRandom(30, true)">30 in a disk</button>
  <button onClick="chRandom(100000, true)">100,000 in a disk</button>
  <button onClick="chRandom(100000, false)">100,000 in a square</button>
  <button onClick="chP = []; chDraw('Cleared.')">Clear</button>
  <div id="chout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(79)90072-3">Another Efficient Algorithm for Convex Hulls in Two Dimensions</a> - Andrew (1979), the monotone chain.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Rotating_calipers">Rotating calipers</a> - Wikipedia, with the diameter, width and minimum bounding box.</li>',
 '<li><a href="../welzl/index.html">Welzl\'s Smallest Enclosing Circle</a> - another shape wrapped around a point set.</li>',
]
page('convex-hull/index.html', 'Convex Hull by Monotone Chain', body, 'cores/convex-hull.js', demo_js, demo_html, 'chRandom(30, true); hullInit();', further)
