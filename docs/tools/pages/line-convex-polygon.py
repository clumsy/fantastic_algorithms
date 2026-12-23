import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A round table has a million corners, so finely is it cut. Where does a straight line
drawn across it meet the edge? Checking a million edges would work. But along the edge
everything goes up once and down once, and in something so orderly you can search by
halving. About $80$ looks are enough.</p>
<p>This post describes how to intersect a line with a convex polygon in $O(\log n)$ time: find the polygon's farthest vertex in a direction by binary
search, then the two edges the line crosses by two more. <a href="../point-in-convex-polygon/index.html">Point in a Convex Polygon in O(log n)</a> does
the same for a point.</p>
<p>Many queries against one big convex region ask this: ray casting against a convex hull, clipping lines to a convex window,
checking whether a line separates two convex objects, and the support function that collision detection algorithms such as GJK call over and over.</p>
<p>I like it because a convex polygon's corners, in order, behave like a sorted array in two different ways at once, and each search uses one of them.</p>

<h3 id="the-farthest-vertex">The Farthest Vertex</h3>
<p>Walk around a convex polygon and watch $d \cdot p$, the position of each corner along a direction $d$: it rises to one maximum, falls to one
minimum, and rises again. It is a cyclic sequence with one peak, so a binary search can find the peak, but it has to tell which side of the peak the
middle of the range is on without seeing the whole sequence. Compare the direction of the polygon's edge at the start of the range, rising or falling,
with the edge at the middle, and the positions of the two corners: together they say whether the peak lies in the first half. This is KACTL's
<code>extrVertex</code>, and the demo's code checks it against a scan for $20$ random directions on each of $1{,}500$ random polygons, with every
starting corner.</p>

<h3 id="crossing-the-line">Crossing the Line</h3>
<p>The line through $a$ and $b$ misses the polygon exactly when the farthest corners on both sides of it, in the two directions perpendicular to it,
are on the same side. Otherwise those two corners split the boundary into two chains, each going from one side of the line to the other, and on each
chain the sign of the cross product $(p - a) \times (b - a)$ changes exactly once. A binary search along each chain finds the edge where it changes:</p>
<img src="img/chains.svg" alt="a convex polygon of fourteen corners crossed by a dashed line; the two corners farthest from the line on either side are green; the two edges where the line enters and leaves are thick blue, and the chord between the crossings is red" style="display: block; width: 60%; margin: 2em auto;"/>
<p>The answer says which edges are crossed, which corner is touched if the line only grazes the polygon, or which side the line runs along, and the
crossing points follow from the edges. With integer coordinates every decision is the sign of an exact cross product. In the tests, $29{,}914$ lines
through random points, through corners and along sides gave the same chords as clipping the line against every edge, and $2{,}000$ queries against a
polygon of $100{,}000$ corners took about $20$ ms.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
dot(u, v) = u.x * v.x + u.y * v.y;  perp(v) = (-v.y, v.x)   # v turned a quarter turn left
extreme_vertex(P, d) = the corner of P with the largest dot(corner, d)   # binary search: The Farthest Vertex

line_hull(a, b, P) {                      # P convex, counter-clockwise
  A <- extreme_vertex(P, perp(a - b))      # farthest on one side of the line
  B <- extreme_vertex(P, perp(b - a))      # farthest on the other
  if A and B are on the same side of the line: return miss
  for each chain, from B to A and from A to B {
    binary search the chain for the last corner on B's side
    the edge after it crosses the line
  }
  return the two crossed edges (or the touched corner, or the side the line runs along)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the two points that define the line. The polygon's two extreme corners for the line's direction are green, the crossed edges blue, and the
chord red; the line below says what the line does to the polygon.</p>
'''
demo_js = ESC + r'''

let lhP = [], lhA = [60, 60], lhB = [420, 250], lhDrag = null;
function lhNew(n) {
    const pts = Array.from({ length: n }, () => { const a = Math.random() * 2 * Math.PI, r = 0.7 + 0.3 * Math.random(); return [Math.round(240 + 180 * r * Math.cos(a)), Math.round(160 + 120 * r * Math.sin(a))]; });
    const p = pts.sort((x, y) => x[0] - y[0] || x[1] - y[1]), lo = [], hi = [];
    for (const q of p) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of p.slice().reverse()) { while (hi.length >= 2 && cr(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); }
    lhP = [...lo.slice(0, -1), ...hi.slice(0, -1)]; lhDraw();
}
function lhDraw() {
    const P = lhP, n = P.length, h = lineHull(lhA, lhB, P), ch = chord(lhA, lhB, P), e1 = extremeVertex(P, [-(lhA[1] - lhB[1]), lhA[0] - lhB[0]]), e2 = extremeVertex(P, [-(lhB[1] - lhA[1]), lhB[0] - lhA[0]]);
    let svg = '<svg id="lhsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; touch-action: none;" xmlns="http://www.w3.org/2000/svg" aria-label="a line and a convex polygon">';
    svg += '<polygon points="' + P.map(p => p.join(',')).join(' ') + '" fill="#2962ff" fill-opacity="0.07" stroke="currentColor" stroke-width="1.5"/>';
    if (h[0] >= 0 && h[1] >= 0) for (const k of new Set(h)) { const p = P[k], q = P[(k + 1) % n]; svg += '<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke="#2962ff" stroke-width="4"/>'; }
    const dx = lhB[0] - lhA[0], dy = lhB[1] - lhA[1];
    svg += '<line x1="' + (lhA[0] - dx * 3) + '" y1="' + (lhA[1] - dy * 3) + '" x2="' + (lhB[0] + dx * 3) + '" y2="' + (lhB[1] + dy * 3) + '" stroke="gray" stroke-dasharray="5,4"/>';
    if (ch) svg += '<line x1="' + ch[0][0] + '" y1="' + ch[0][1] + '" x2="' + ch[1][0] + '" y2="' + ch[1][1] + '" stroke="#d63031" stroke-width="3"/>' + (ch[0][0] === ch[1][0] && ch[0][1] === ch[1][1] ? '<circle cx="' + ch[0][0] + '" cy="' + ch[0][1] + '" r="6" fill="#d63031"/>' : '');
    for (const e of [e1, e2]) svg += '<circle cx="' + P[e][0] + '" cy="' + P[e][1] + '" r="6" fill="darkgreen"/>';
    for (const [k, p] of [['a', lhA], ['b', lhB]]) svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="8" fill="darkorange" fill-opacity="0.85" style="cursor: grab;" data-k="' + k + '"/>';
    document.getElementById('lhfig').innerHTML = svg + '</svg>';
    document.getElementById('lhnote').textContent = n + ' corners. ' + (h[0] < 0 ? 'The line misses the polygon.' : h[1] < 0 ? 'The line touches corner ' + h[0] + ' only.' : h[0] === h[1] ? 'The line runs along side ' + h[0] + '.' : 'The line crosses sides ' + h[0] + ' and ' + h[1] + '; the chord is ' + Math.hypot(ch[1][0] - ch[0][0], ch[1][1] - ch[0][1]).toFixed(1) + ' long.');
}
function lhInit() {
    const f = document.getElementById('lhfig');
    f.addEventListener('pointerdown', ev => { const k = ev.target.getAttribute && ev.target.getAttribute('data-k'); if (k) { lhDrag = k; f.setPointerCapture(ev.pointerId); ev.preventDefault(); } });
    f.addEventListener('pointermove', ev => { if (!lhDrag) return; const r = document.getElementById('lhsvg').getBoundingClientRect(), p = [Math.round((ev.clientX - r.left) * 480 / r.width), Math.round((ev.clientY - r.top) * 320 / r.height)]; if (lhDrag === 'a') lhA = p; else lhB = p; if (lhA[0] !== lhB[0] || lhA[1] !== lhB[1]) lhDraw(); });
    f.addEventListener('pointerup', () => { lhDrag = null; });
    lhNew(30);
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="lhNew(10)">10 points</button> <button onClick="lhNew(30)">30 points</button> <button onClick="lhNew(300)">300 points</button>
  <div id="lhfig"></div>
  <p id="lhnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/geometry/LineHullIntersection.h">LineHullIntersection.h</a> - the KTH contest notebook\'s extrVertex and lineHull, which this code follows.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/7531.24036">Intersection of Convex Objects in Two and Three Dimensions</a> - Chazelle and Dobkin (1987), Journal of the ACM: logarithmic-time tests on convex polygons.</li>',
]
page('line-convex-polygon/index.html', 'Line Through a Convex Polygon in O(log n)', body, 'cores/line-convex-polygon.js', demo_js, demo_html, 'lhInit();', further)
