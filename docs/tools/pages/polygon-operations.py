import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Cut the outline of your country out of cardboard and balance it on the tip
of a pencil. The point where it stays level is the centre of the country. A
computer finds it from the list of corners alone, in one walk around the
border.</p>
<p>This post describes three operations on polygons that contest notebooks keep next to <a href="../polygon-area/index.html">Polygon Area and Point in Polygon</a>, each one pass over the edges with cross products:
cutting a polygon by a line, finding its centroid, and the area of a union of overlapping polygons. Cutting
is the step inside clipping a drawing to a window and inside the simple $O(n^2)$ way to intersect
half-planes.</p>
<p>The centroid is the balance point of a flat plate, where a crane would lift it. The union area
answers how much of a map a set of overlapping zones covers.</p>
<p>I like the union method most: it never builds
the union's outline as a polygon, yet it finds the area exactly by adding up only the pieces of edges that
nothing covers.</p>

<h3 id="cutting-by-a-line">Cutting by a Line</h3>
<p>Walk around the polygon and keep the corners on the left of the directed line $s \to e$, the sign of
$(e - s) \times (p - s)$. Whenever an edge crosses the line, add the crossing point, at the fraction
$t = a / (a - b)$ along the edge where $a$ and $b$ are the cross products at its ends. This is one step of
Sutherland and Hodgman's clipping algorithm.</p>
<p>A convex polygon stays convex and in one piece. A concave one
may fall apart into several pieces, which come back as one polygon joined along the line by edges of zero
width, so its area is still right. Intersecting $m$ half-planes this way, cutting a large box by each in turn,
takes $O(m^2)$ time, a simple alternative to the $O(m \log m)$
<a href="../half-plane-intersection/index.html">Half-Plane Intersection</a>.</p>
<img src="img/cut-union.svg" alt="left: a polygon with a deep notch cut by a red directed line, the part above the line shaded as one polygon of two lobes; right: three overlapping polygons with the stretches of their edges that no other polygon covers drawn thick in orange" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="the-centroid">The Centroid</h3>
<p>Split the polygon into the triangles from the origin to each edge, as the shoelace formula does. Each
triangle $0\,p\,q$ has signed area $\tfrac12\, p \times q$ and its centroid at $(p + q)/3$, and the polygon's
centroid is their average weighted by area. With $a_i = p_i \times p_{i+1}$, twice the area at edge $i$,
$$c = \frac{\sum_i a_i\,(p_i + p_{i+1})}{3 \sum_i a_i}.$$
Triangles of the wrong orientation get negative weight and cancel what lies outside, exactly as in the area.
This is the centroid of the plate, not the average of the corners, which a polygon with many corners
bunched on one side would pull towards them.</p>

<h3 id="area-of-a-union">Area of a Union</h3>
<p>The boundary of the union consists of the stretches of the polygons' edges that lie inside no other
polygon. The shoelace sum over that boundary is the union's area, and each stretch from $a + t_0 (b - a)$ to
$a + t_1 (b - a)$ of an edge $a b$ contributes $(t_1 - t_0)\, a \times b$, because $(a + t_0 d) \times (a + t_1 d) = (t_1 - t_0)\, a \times d$ for $d = b - a$, and $a \times d = a \times b$.
</p>
<p>So for every edge, find where the other polygons' edges cross it, mark each crossing as entering or leaving
that polygon, sort the crossings along the edge, and add the fraction that no polygon covers. Edges that lie
on top of each other along one line, as when two polygons share a side, are counted once, for the polygon
that comes first. With $N$ edges in all this is $O(N^2 \log N)$. On random overlapping polygons, with
duplicate polygons and shared sides added, the demo's code matched counting the cells of a fine grid.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points and vectors are (x, y); +, - and t * v act on each coordinate
cross(u, v) = u.x * v.y - u.y * v.x       # a point p as a vector from the origin

cut(P, s, e) {                           # the part of P left of s -> e
  for each edge (prev, cur) of P {
    a <- cross(e - s, cur - s); b <- cross(e - s, prev - s)
    if a and b have different signs: output cur + (prev - cur) * a / (a - b)
    if a >= 0: output cur
  }
}

centroid(P) = sum (p_i + p_i+1) * cross(p_i, p_i+1) / (3 * sum cross(p_i, p_i+1))

union_area(polygons) {
  total <- 0
  for each edge a b of each polygon i {
    events <- crossings of a b with the edges of the other polygons, as (t, +1 entering or -1 leaving)
    sort events by t; free <- the total length of [0, 1] where the count of open polygons is 0
    total <- total + free * cross(a, b)
  }
  return total / 2
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The polygons below are random. The first button cuts the first polygon by a random line and shows the
part on the left of it, the second marks every polygon's centroid, and the third shades the union and draws
the uncovered edge stretches that its area is computed from.</p>
'''
demo_js = ESC + r'''

let poP = [], poMode = 'union', poLine = null;
function poStar(cx, cy, n, s) {
    for (;;) {
        const ang = Array.from({ length: n }, (_, i) => (i + Math.random() * 0.7) * 2 * Math.PI / n);
        const P = ang.map(a => { const r = 45 + Math.random() * s; return [Math.round(cx + r * Math.cos(a)), Math.round(cy + r * Math.sin(a))]; });
        if (signedArea(P) > 0) return P;
    }
}
function poNew() { poP = [poStar(180, 175, 8, 80), poStar(300, 170, 7, 75), poStar(240, 120, 6, 60)]; poLine = null; poDraw(); }
function poDraw() {
    const H = 320, f = p => p[0].toFixed(1) + ',' + (H - p[1]).toFixed(1);
    let svg = '<svg viewBox="0 0 480 ' + H + '" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="random polygons">';
    const cols = ['#2962ff', '#e67e22', '#2e7d32'];
    poP.forEach((P, k) => svg += '<polygon points="' + P.map(f).join(' ') + '" fill="' + cols[k] + '" fill-opacity="' + (poMode === 'union' ? 0.12 : 0.18) + '" stroke="' + cols[k] + '" stroke-width="1.2" stroke-dasharray="' + (poMode === 'union' ? '4,3' : '') + '"/>');
    let note = '';
    if (poMode === 'cut') {
        if (!poLine) { const a = Math.random() * Math.PI, c = [240 + Math.random() * 60 - 30, 160 + Math.random() * 60 - 30]; poLine = [[c[0] - 300 * Math.cos(a), c[1] - 300 * Math.sin(a)], [c[0] + 300 * Math.cos(a), c[1] + 300 * Math.sin(a)]]; }
        const L = polygonCut(poP[0], poLine[0], poLine[1]);
        if (L.length) svg += '<polygon points="' + L.map(f).join(' ') + '" fill="' + cols[0] + '" fill-opacity="0.45" stroke="' + cols[0] + '" stroke-width="2.5"/>';
        svg += '<line x1="' + poLine[0][0] + '" y1="' + (H - poLine[0][1]) + '" x2="' + poLine[1][0] + '" y2="' + (H - poLine[1][1]) + '" stroke="red" stroke-width="2"/>';
        note = 'The part of the blue polygon left of the red line has area ' + (L.length ? signedArea(L) : 0).toFixed(0) + ' of ' + signedArea(poP[0]).toFixed(0) + '.';
    } else if (poMode === 'centroid') {
        poP.forEach((P, k) => { const c = centroid(P); svg += '<circle cx="' + c[0].toFixed(1) + '" cy="' + (H - c[1]).toFixed(1) + '" r="5" fill="' + cols[k] + '"/>'; });
        note = 'Centroids: ' + poP.map(P => centroid(P).map(v => v.toFixed(1)).join(', ')).map(s => '(' + s + ')').join(', ') + '.';
    } else {
        const inside = (P, q) => { let w = false; for (let i = 0, j = P.length - 1; i < P.length; j = i++) { const a = P[i], b = P[j]; if ((a[1] > q[1]) !== (b[1] > q[1]) && q[0] < a[0] + (b[0] - a[0]) * (q[1] - a[1]) / (b[1] - a[1])) w = !w; } return w; };
        poP.forEach((P, k) => P.forEach((a, i) => {
            const b = P[(i + 1) % P.length]; let run = null;
            for (let t = 0; t <= 100; t++) {
                const p = [a[0] + (b[0] - a[0]) * t / 100, a[1] + (b[1] - a[1]) * t / 100], free = !poP.some((Q, j) => j !== k && inside(Q, p));
                if (free && !run) run = p;
                if ((!free || t === 100) && run) { svg += '<line x1="' + run[0].toFixed(1) + '" y1="' + (H - run[1]).toFixed(1) + '" x2="' + p[0].toFixed(1) + '" y2="' + (H - p[1]).toFixed(1) + '" stroke="darkorange" stroke-width="3.5"/>'; run = null; }
            }
        }));
        const U = polygonUnionArea(poP), S = poP.reduce((s, P) => s + signedArea(P), 0);
        note = 'Union area ' + U.toFixed(0) + ', against ' + S.toFixed(0) + ' for the sum of the three areas.';
    }
    document.getElementById('pofig').innerHTML = svg + '</svg>';
    document.getElementById('ponote').textContent = note;
}
function poShow(m) { if (m === 'cut') poLine = null; poMode = m; poDraw(); }
'''
demo_html = r'''
<div id="demo">
  <button onClick="poNew()">New polygons</button> <button onClick="poShow('cut')">Cut by a line</button>
  <button onClick="poShow('centroid')">Centroids</button> <button onClick="poShow('union')">Union</button>
  <div id="pofig"></div>
  <p id="ponote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360767.360802">Reentrant Polygon Clipping</a> - Sutherland and Hodgman (1974), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/tree/main/content/geometry">KACTL geometry</a> - PolygonCut, PolygonCenter and PolygonUnion in the KTH contest notebook, which this code follows.</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9780511804120">Computational Geometry in C</a> - O\'Rourke (1998), chapter 1 on areas and centroids.</li>',
]
page('polygon-operations/index.html', 'Polygon Cuts, Centroids and Unions', body, 'cores/polygon-operations.js', demo_js, demo_html, 'poNew();', further)
