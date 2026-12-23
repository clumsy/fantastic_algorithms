import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You tap on a map, and your phone knows at once which country it is. It hasn't tried
all of them. It asked about twenty simple questions: left or right of this point? Above
or below this line? Where do such questions come from? From the order in which the lines
were drawn, as long as you shuffled them first.</p>
<p>This post describes the trapezoidal map, or vertical decomposition, of a set of segments that do not cross,
and the search structure built with it. From every endpoint, draw a vertical wall up and down until it hits a
segment or the bounding box. The walls and the segments cut the plane into trapezoids, $3n + 1$ of them for $n$
segments. Inserting the segments one at a time in random order builds the map and a search structure together,
in expected $O(n \log n)$ time and $O(n)$ memory, and the structure then finds the trapezoid holding any point
in expected $O(\log n)$ steps. That answers point location in a planar subdivision, such as which country or
which room a point is in, with linear memory, where
<a href="../planar-faces/index.html">Faces of a Planar Graph and Point Location</a> stores slabs that can take
quadratic memory.</p>
<p>Raimund Seidel published the method in 1991, and Ketan Mulmuley found a closely related one
around the same time. Seidel used the same decomposition to triangulate a simple polygon in expected
$O(n \log^* n)$ time, and robot motion planning uses it to split free space into cells.</p>
<p>I like it because a random
order, which costs nothing to choose, makes a simple insertion as good as a carefully balanced structure.</p>

<h3 id="the-map">The Map</h3>
<p>Assume that the segments do not touch and that no two endpoints share an $x$-coordinate; ties can be broken by a
symbolic shear of the plane. Every trapezoid then has a segment, or the box's edge, as its top and as its bottom, and
an endpoint on each side, its <em>left point</em> and <em>right point</em>, through which its vertical side passes.</p>
<p>Each new segment adds exactly three trapezoids. Say it crosses $k$ of them. Its left end splits the first into a
piece to the left and the part it runs through, and its right end does the same with the last. In between, the
segment crosses $k - 1$ walls, and each wall now stops at the segment, so it survives on one side only: the side
where its endpoint is. The pieces above the segment and the pieces below it are separated by those walls and by
nothing else, so together they number $(k - 1) + 2 = k + 1$. The segment removes $k$ trapezoids and creates
$k + 1 + 2 = k + 3$, a net gain of $3$, and starting from the box alone, $n$ segments make $3n + 1$.</p>
<img src="img/map.svg" alt="a bounding box with two segments: s1 rising from (2, 6) to (9, 8) and s2 from (4, 2) to (12, 5), and the dashed walls through their endpoints, cutting the box into seven lettered trapezoids A to G; trapezoid E below s2 runs under the right end of s1, whose wall downwards stops at s2" style="display: block; width: 70%; margin: 2em auto;"/>
<p>Here $s_1$ was inserted first, cutting the box into four trapezoids. Then $s_2$ starts below $s_1$ and crosses
$k = 2$ of them, through the wall under the right end of $s_1$. That right end is above $s_2$, so the wall stays
above $s_2$, between $D$ and $F$, and below $s_2$ it is gone: $E$ runs on under it. The two old trapezoids
become five new ones, $B, D, E, F, G$, so the map has $4 - 2 + 5 = 7 = 3 \cdot 2 + 1$.</p>

<h3 id="the-search-structure">The Search Structure</h3>
<p>The search structure is a directed acyclic graph whose leaves are the trapezoids. An inner node is an
<em>x-node</em>, holding an endpoint and asking whether the query point is to its left or right, or a
<em>y-node</em>, holding a segment and asking whether the point is above or below it. A y-node is only reached by
points whose $x$ lies within its segment, so the question always makes sense.</p>
<p>To insert a segment, find the
trapezoid of its left end by a query, then walk right along the segment from trapezoid to trapezoid, each
time finding the next one by a query for the point of the segment at the right point's $x$. Each crossed
trapezoid's leaf is then replaced by a small tree: at the left end an x-node for the left end, with the piece to
its left on one side and a y-node for the segment on the other, whose children are the pieces above and below;
in the middle, only the y-node; at the right end an x-node for the right end, with the piece to its right. The
merged pieces above or below the segment keep a single leaf, which several y-nodes now point to, so the structure
is a graph and not a tree. For the map above:</p>
<img src="img/dag.svg" alt="the search structure for s1 and then s2: the root is the x-node p1 with A to its left; to its right the x-node q1, whose left child is the y-node s1 with C above and, below, the x-node p2 with B to its left and to its right the y-node s2 with D above and E below; the right child of q1 is the x-node q2, with the y-node s2 to its left, F above and the same leaf E below, and G to its right" style="display: block; width: 42%; margin: 2em auto;"/>
<p>A point in $E$ left of $q_1$ takes five steps, through $p_1$, $q_1$, $s_1$, $p_2$ and the first y-node of $s_2$;
one right of $q_1$ takes four, through $p_1$, $q_1$, $q_2$ and the second. Both y-nodes of $s_2$ lead to the same
leaf $E$.</p>

<h3 id="why-the-order-is-random">Why the Order Is Random</h3>
<p>The analysis runs backwards. After $i$ insertions the map has $3i + 1$ trapezoids, and each of them is determined
by at most four segments: its top, its bottom and the segments of its left and right points. The last segment
inserted is a uniformly random one of the $i$, so a given trapezoid was created in the last step with probability
at most $4/i$. Summing over the trapezoids, the expected number created in step $i$ is at most
$4(3i + 1)/i \le 16$, a constant, and the nodes added to the search structure are proportional to it. That makes its
expected size $O(n)$.</p>
<p>For a fixed query point, its search path grows only in a step that creates the trapezoid
holding it, and then by at most $3$ nodes, which happens with probability at most $4/i$. The expected path length is
therefore at most
$$\sum_{i=1}^{n} 3 \cdot \frac{4}{i} = 12 H_n \approx 12 \ln n, \tag{1}$$
with $H_n = 1 + \frac12 + \dots + \frac1n$. Each insertion makes an expected $O(\log n)$ query plus $O(1)$ expected
steps across the map, each again a query, so the build takes expected $O(n \log n)$.</p>
<p>The demo's code builds maps of $1{,}000$ random segments: over $10{,}000$ random query points the search path
averages $18.8$ nodes and is at most $32$, where (1) allows $89.8$. A bad order makes queries linear. For $300$ segments stacked one above the other,
inserted from the bottom up, each new segment lies inside the trapezoid just above the previous one, which sits at
the end of the longest path, so the depth grows by $3$ each time, to $900$. Shuffled, the same segments give a depth of $26$.
So the order must be random, not merely arbitrary, which is the same lesson as building a binary search tree
from keys in random order, and the reason for the random priorities of <a href="../treap/index.html">Treaps</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points are (x, y); a segment s runs from its left end s.p to its right end s.q
# a trapezoid has top, bottom (segments), leftp, rightp (points) and its leaf in the DAG
above(c, s) = (s.q.x - s.p.x) * (c.y - s.p.y) - (s.q.y - s.p.y) * (c.x - s.p.x) > 0
locate(c) {                                    # c a point; walk the DAG from the root
  v <- root
  while v is not a leaf:
    if v is an x-node: v <- v.left if c.x < v.p.x else v.right     # equal x goes right
    else: v <- v.above if above(c, v.s) else v.below
  return the trapezoid of v
}
insert(s) {
  D <- [locate(s.p)]
  while s.q.x > last(D).rightp.x:
    D.append(locate(the point of s at x = last(D).rightp.x))
  u <- new trapezoid(top = D[0].top, bottom = s, leftp = s.p)       # the piece above s
  w <- new trapezoid(top = s, bottom = D[0].bottom, leftp = s.p)    # the piece below s
  for j in 0 .. len(D) - 1 {
    U[j] <- u; W[j] <- w
    if j < len(D) - 1:
      r <- D[j].rightp                         # the wall at r survives only on r's side of s
      if above(r, s): u.rightp <- r; u <- new trapezoid(D[j+1].top, s, leftp = r)
      else: w.rightp <- r; w <- new trapezoid(s, D[j+1].bottom, leftp = r)
  }
  u.rightp <- s.q; w.rightp <- s.q
  for j in 0 .. len(D) - 1 {                   # the old leaf becomes an inner node
    node <- y-node(s, above: U[j], below: W[j])
    if j = len(D) - 1: node <- x-node(s.q, left: node, right: trapezoid(D[j].top, D[j].bottom, s.q, D[j].rightp))
    if j = 0: node <- x-node(s.p, left: trapezoid(D[j].top, D[j].bottom, D[j].leftp, s.p), right: node)
    replace the leaf of D[j] by node
  }
}
build(segments) { root <- the leaf of the bounding box; insert each segment, in random order }
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can add segments one at a time, new trapezoids in red, and point at the drawing to locate a point:
its trapezoid turns blue and the length of its search path is shown. The stacked segments show what a bad
order does to the depth.</p>
'''
demo_js = ESC + r'''

let tmMap, tmAll, tmDone, tmNew = new Set(), tmQ = null;
function tmReset(kind) {
    const S = kind === 'random' ? randomSegments(10, 360, Math.random, 170, 270)
        : Array.from({ length: 14 }, (_, i) => [[20 + 4 * i, 20 + 17 * i], [340 - 4 * i, 26 + 17 * i]]);
    tmAll = S.map(([a, b]) => seg(a, b));
    if (kind !== 'stack') for (let i = tmAll.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [tmAll[i], tmAll[j]] = [tmAll[j], tmAll[i]]; }
    tmMap = startMap(-1, -1, 361, 281); tmDone = 0; tmNew = new Set(); tmDraw();
}
function tmAdd(all) {
    if (tmDone >= tmAll.length) return;
    const before = new Set(trapezoids(tmMap));
    do insert(tmMap, tmAll[tmDone++]); while (all && tmDone < tmAll.length);
    tmNew = new Set(trapezoids(tmMap).filter(t => !before.has(t)));
    tmDraw();
}
function tmDraw() {
    const X = x => 10 + x, Y = y => 290 - y, el = document.getElementById('tmfig'), T = trapezoids(tmMap);
    let path = [], hit = null;
    if (tmQ) hit = locate(tmMap, tmQ, path);
    let svg = '<svg viewBox="0 0 382 300" width="382" height="300" xmlns="http://www.w3.org/2000/svg" style="touch-action: none; cursor: crosshair;">';
    for (const t of T) {
        const c = corners(t), fill = t === hit ? '#dde6ff' : tmNew.has(t) ? '#ffe5e5' : 'none';
        svg += '<path d="M' + c.map(p => X(p[0]).toFixed(1) + ',' + Y(p[1]).toFixed(1)).join(' L') + ' Z" fill="' + fill + '" stroke="none"/>';
        if (t.leftp[0] > -1) svg += '<line x1="' + X(t.leftp[0]) + '" y1="' + Y(c[0][1]).toFixed(1) + '" x2="' + X(t.leftp[0]) + '" y2="' + Y(c[3][1]).toFixed(1) + '" stroke="gray" stroke-dasharray="4,3"/>';
    }
    svg += '<rect x="' + X(-1) + '" y="' + Y(281) + '" width="362" height="282" fill="none" stroke="black"/>';
    tmAll.forEach((s, i) => {
        const done = i < tmDone;
        svg += '<line x1="' + X(s.p[0]) + '" y1="' + Y(s.p[1]) + '" x2="' + X(s.q[0]) + '" y2="' + Y(s.q[1]) + '" stroke="' + (done ? 'black' : 'gray') + '" stroke-width="' + (done ? 2.5 : 1) + '"' + (done ? '' : ' stroke-dasharray="2,3"') + '/>';
        if (done) for (const c of [s.p, s.q]) svg += '<circle cx="' + X(c[0]) + '" cy="' + Y(c[1]) + '" r="3" fill="black"/>';
    });
    if (tmQ) svg += '<circle cx="' + X(tmQ[0]) + '" cy="' + Y(tmQ[1]) + '" r="4" fill="blue"/>';
    el.innerHTML = svg + '</svg>';
    document.getElementById('tmout').textContent = tmDone + ' of ' + tmAll.length + ' segments, ' + T.length + ' trapezoids (3n + 1 = ' + (3 * tmDone + 1) + '), ' +
        dagSize(tmMap) + ' nodes in the search structure, depth ' + depth(tmMap) + '.' + (tmQ ? ' The point was found in ' + path.length + ' steps.' : '');
    const s = el.querySelector('svg');
    s.onpointermove = ev => { const r = s.getBoundingClientRect(), x = (ev.clientX - r.left) * 382 / r.width - 10, y = 290 - (ev.clientY - r.top) * 300 / r.height;
        if (x > -1 && x < 361 && y > -1 && y < 281) { tmQ = [Math.floor(x) + 0.5, Math.floor(y) + 0.25]; tmDraw(); } };
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="tmAdd(false)">Add one</button>
  <button onClick="tmAdd(true)">Add all</button>
  <button onClick="tmReset('random')">Random segments</button>
  <button onClick="tmReset('stack')">Stacked, bottom up</button>
  <button onClick="tmReset('shuffled')">Stacked, shuffled</button></p>
  <div id="tmfig"></div>
  <p id="tmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0925-7721(91)90012-4">A Simple and Fast Incremental Randomized Algorithm for Computing Trapezoidal Decompositions and for Triangulating Polygons</a> - Seidel (1991), Computational Geometry: Theory and Applications 1(1).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapter 6, Point Location.</li>',
]
page('trapezoidal-map/index.html', 'Trapezoidal Map: Vertical Decomposition and Point Location', body, 'cores/trapezoidal-map.js', demo_js, demo_html, "tmReset('random'); tmAdd(true); tmNew.clear(); tmDraw();", further)
