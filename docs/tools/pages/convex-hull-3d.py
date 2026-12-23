import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Hold a lamp near a block of cut glass. Some of its faces are lit and the others are
dark, and the border between the two is one closed line. If the lamp were a new corner
of the block, the lit faces would have to go, and new ones would run from that border to
the lamp. Do this for every point, and you have wrapped them all.</p>
<p>This post describes the convex hull in three dimensions, the smallest convex polyhedron around a set of points, built incrementally:
start with a tetrahedron, and add the points one by one, each time cutting away the faces the new point can see and joining it to the edge of
the hole.</p>
<p><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> has a simple sweep; in three dimensions the incremental method is the
standard, and with the points in random order it takes $O(n \log n)$ expected time. Collision detection wraps objects in hulls, meshing tools
use them, and the 3D hull of points lifted onto a paraboloid is the <a href="../delaunay/index.html">Delaunay Triangulation</a> of the originals.</p>
<p>I like the method because one orientation test, the sign of a $3 \times 3$ determinant, decides everything, and the structure stays a closed
surface at every step.</p>

<h3 id="which-faces-a-point-sees">Which Faces a Point Sees</h3>
<p>Store each face as a triangle $a, b, c$ ordered counter-clockwise as seen from outside, so that its normal $(b - a) \times (c - a)$ points outwards.
The point $p$ sees the face exactly when it is on the outer side of its plane, when
$$\big((b - a) \times (c - a)\big) \cdot (p - a) > 0,$$
six times the signed volume of the tetrahedron $a b c p$, which is exact with integer coordinates. A point that sees no face is inside the hull and
changes nothing. Otherwise the faces it sees form one connected patch, because the hull is convex, and the patch's boundary is a closed loop of
edges, the <em>horizon</em>:</p>
<img src="img/horizon.svg" alt="a convex polyhedron seen in perspective with a new red point outside it; the faces the point sees are shaded red, their boundary, the horizon, is drawn thick in blue, and dashed lines join the new point to the horizon's vertices" style="display: block; width: 60%; margin: 2em auto;"/>
<p>Delete the visible faces and add one triangle from each horizon edge to $p$, keeping the edge's direction so the new triangle is also counter-clockwise
from outside. A horizon edge is one that a visible face uses and whose reverse no visible face uses, which finds the loop without any geometry. The
surface stays closed: every edge appears once in each direction, and $V - E + F = 2$ throughout.</p>

<h3 id="cost-and-degeneracies">Cost and Degeneracies</h3>
<p>Checking every face for every point, as the demo's code does, takes $O(n^2)$ time, since the hull has at most $2n - 4$ faces. Clarkson and Shor's
randomised version keeps, for every face, the points that can still see it and for every point one face it sees, a <em>conflict graph</em>, and
updates it as faces are replaced; with the points in random order the expected total work is $O(n \log n)$. Quickhull, by Barber, Dobkin and Huhdanpaa,
adds the farthest point of a face first, which works well in practice.</p>
<p>The demo's code assumes that no four points are coplanar. With coplanar points a face is not a triangle, a point on a face's plane sees it neither
in front nor behind, and robust implementations either merge coplanar triangles or perturb the points symbolically. The tests compare the faces with
a brute-force search over all triples, on $300$ random sets without coplanar quadruples, and compute volumes as a sum of signed tetrahedra from the
origin, the three-dimensional shoelace formula.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># points are (x, y, z); a face f = (a, b, c) is counter-clockwise seen from outside
cross3(u, v) = (u.y * v.z - u.z * v.y, u.z * v.x - u.x * v.z, u.x * v.y - u.y * v.x)
orient(f, p) = dot(cross3(f.b - f.a, f.c - f.a), p - f.a)   # > 0: p is in front of f

hull3d(P) {
  F <- the four faces of a tetrahedron of four non-coplanar points, oriented outwards
  for each other point p {
    V <- the faces f of F with orient(f, p) > 0         # visible from p
    if V is empty: continue                             # p is inside
    E <- the directed edges of the faces in V
    remove V from F
    for each edge (u, v) in E whose reverse (v, u) is not in E:
      add the face (u, v, p) to F                        # the horizon, joined to p
  }
  return F
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag to rotate. The hull of random points in a ball, a cube, or on a sphere; the line below gives its numbers of vertices, edges and faces,
and its volume against the ball's or the cube's.</p>
'''
demo_js = ESC + r'''

let h3P = [], h3F = [], h3Yaw = 0.6, h3Pitch = 0.3, h3Drag = null, h3Kind = 'ball';
function h3New(kind, n = 60) {
    h3Kind = kind; h3P = [];
    while (h3P.length < n) {
        const v = [0, 1, 2].map(() => Math.round((Math.random() * 2 - 1) * 1000));
        if (kind === 'ball' && Math.hypot(...v) > 1000) continue;
        if (kind === 'sphere') { const r = Math.hypot(...v); if (r < 100) continue; for (let i = 0; i < 3; i++) v[i] = Math.round(v[i] * 1000 / r); }
        h3P.push(v);
    }
    h3F = hull3d(h3P) || []; h3Draw();
}
function h3Draw() {
    const W = 420, H = 320, cy = Math.cos(h3Yaw), sy = Math.sin(h3Yaw), cp = Math.cos(h3Pitch), sp = Math.sin(h3Pitch);
    const proj = ([x, y, z]) => { const x1 = x * cy - z * sy, z1 = x * sy + z * cy, y1 = y * cp - z1 * sp, z2 = y * sp + z1 * cp, d = 5000 / (5000 + z2); return [W / 2 + x1 * d * 0.13, H / 2 - y1 * d * 0.13, z2]; };
    const Q = h3P.map(proj), inHull = new Set(h3F.flat());
    let svg = '<svg id="h3svg" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%; touch-action: none; cursor: grab;" xmlns="http://www.w3.org/2000/svg" aria-label="a rotating convex hull">';
    h3F.map(f => [f, f.reduce((s, i) => s + Q[i][2], 0)]).sort((a, b) => b[1] - a[1]).forEach(([[a, b, c]]) => {
        const n = (Q[b][0] - Q[a][0]) * (Q[c][1] - Q[a][1]) - (Q[b][1] - Q[a][1]) * (Q[c][0] - Q[a][0]), front = n < 0;
        svg += '<polygon points="' + [a, b, c].map(i => Q[i][0].toFixed(1) + ',' + Q[i][1].toFixed(1)).join(' ') + '" fill="#2962ff" fill-opacity="' + (front ? 0.18 : 0.05) + '" stroke="#2962ff" stroke-opacity="' + (front ? 0.9 : 0.25) + '"/>';
    });
    Q.forEach((q, i) => svg += '<circle cx="' + q[0].toFixed(1) + '" cy="' + q[1].toFixed(1) + '" r="2.5" fill="' + (inHull.has(i) ? '#d63031' : 'gray') + '"/>');
    document.getElementById('h3fig').innerHTML = svg + '</svg>';
    const V = inHull.size, F = h3F.length, E = 3 * F / 2, vol = polyhedronVolume(h3P, h3F) / 1e9, ref = h3Kind === 'cube' ? 8 : 4 / 3 * Math.PI;
    document.getElementById('h3note').textContent = h3P.length + ' points: ' + V + ' on the hull (red), ' + E + ' edges, ' + F + ' faces, V − E + F = ' + (V - E + F) + '. Volume ' + vol.toFixed(3) + ' of ' + ref.toFixed(3) + '.';
}
function h3Init() {
    const f = document.getElementById('h3fig');
    f.addEventListener('pointerdown', ev => { h3Drag = [ev.clientX, ev.clientY, h3Yaw, h3Pitch]; f.setPointerCapture(ev.pointerId); });
    f.addEventListener('pointermove', ev => { if (!h3Drag) return; h3Yaw = h3Drag[2] + (ev.clientX - h3Drag[0]) / 100; h3Pitch = Math.max(-1.5, Math.min(1.5, h3Drag[3] + (ev.clientY - h3Drag[1]) / 100)); h3Draw(); });
    f.addEventListener('pointerup', () => { h3Drag = null; });
    h3New('ball');
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="h3New('ball')">Ball</button> <button onClick="h3New('cube')">Cube</button> <button onClick="h3New('sphere', 150)">Sphere</button> <button onClick="h3New(h3Kind, 1000)">1,000 points</button>
  <div id="h3fig"></div>
  <p id="h3note"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02187740">Applications of Random Sampling in Computational Geometry, II</a> - Clarkson and Shor (1989), Discrete and Computational Geometry.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/235815.235821">The Quickhull Algorithm for Convex Hulls</a> - Barber, Dobkin and Huhdanpaa (1996), ACM Transactions on Mathematical Software.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/geometry/3dHull.h">3dHull.h</a> - the KTH contest notebook\'s O(n²) incremental hull, with the same assumption about coplanar points.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapter 11.</li>',
]
page('convex-hull-3d/index.html', 'Convex Hulls in Three Dimensions', body, 'cores/convex-hull-3d.js', demo_js, demo_html, 'h3Init();', further)
