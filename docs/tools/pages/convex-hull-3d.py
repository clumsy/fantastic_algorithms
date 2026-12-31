import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Hold a lamp near a block of cut glass. Some of its faces are lit, and the others are dark. The border between them is one closed line.</p>
<p>Now suppose that the lamp becomes a new corner of the block. Then the lit faces have to go, and new ones run from the border to the lamp. Do that for every point you have, and at the end you have wrapped them all, as tight as cling film.</p>
<p>Computer games do this with every chair and every stone. To find out whether two things bump into each other is hard for a complicated shape. For a wrapped one it is easy and fast. Printers wrap all the colours that their inks can make, and engineers wrap parts to see how large the box must be.</p>
<p>I like it because one question decides everything. Am I in front of this face, or behind it?</p>

<h3 id="which-faces-a-point-sees">A Pyramid and a Point</h3>
<p>Begin with four points that don't lie in one plane. Here they are $(0, 0, 0)$, $(6, 0, 0)$, $(0, 6, 0)$ and $(0, 0, 6)$. They make a small pyramid in the corner of a room.</p>
<p>It has four faces. One lies on the floor and two on the walls. The fourth is slanted, and there $x + y + z = 6$. A point is in front of the slanted face if $x + y + z$ is more than $6$. It is below the floor if $z$ is less than $0$, and so on.</p>
<p>Which faces do these points see?</p>
<table class="steps">
<thead><tr><th>point</th><th>x</th><th>y</th><th>z</th><th>sum</th><th>sees</th></tr></thead>
<tbody>
<tr><td>P</td><td>1</td><td>1</td><td>1</td><td>3</td><td>nothing</td></tr>
<tr><td>Q</td><td>3</td><td>3</td><td>3</td><td class="result">9</td><td>slanted face</td></tr>
<tr><td>R</td><td>4</td><td>4</td><td class="result">&minus;1</td><td class="result">7</td><td>slanted face, floor</td></tr>
</tbody>
</table>
<p><b>$P$ sees nothing, so it is inside.</b> You can forget it.</p>
<p><b>$Q$ sees one face.</b> Take that face away. The hole has three edges. Join each of them to $Q$, and you have three new faces. Now there are $4 - 1 + 3 = 6$.</p>
<p><b>$R$ sees two.</b> Without them the hole has four edges, so you get four new faces. That makes $4 - 2 + 4 = 6$ as well.</p>

<h3 id="cut-and-stretch">Cut and Stretch</h3>
<p>With more points it looks like this. The red point is new, and it sees the red faces:</p>
<img src="img/horizon.svg" alt="a block with many triangular faces and a new red point outside it; the faces that the point sees are red, their border is a thick blue line, and dashed lines join the new point to the corners on it"/>
<p>The blue line is where the light ends, so it is called the horizon. Cut away the red faces, and stretch a new face from each blue edge to the point.</p>
<p><b>How do you find the blue line?</b> You don't have to calculate anything. Every edge belongs to two faces. If both are red, the edge disappears. If only one is red, it is on the border.</p>
<p><b>It never has a gap.</b> The light falls on one connected patch, because the block has no dents. So its border is always one closed loop, and after the stretching the block is closed again.</p>
<p><b>You can count to check.</b> Every new corner brings exactly two more faces, whatever it sees. So a block with $20$ corners has $36$ faces, if all of them are triangles. If you get another number, there is a mistake.</p>

<h3 id="in-front-or-behind">In Front or Behind</h3>
<p>For a slanted face somewhere in space you can't read it off as above. But there is a simple way. A face has three corners $a$, $b$ and $c$. Together with your point $p$ they make a small pyramid. Compute its volume with a sign:</p>
$$\big((b - a) \times (c - a)\big) \cdot (p - a)$$
<p>If it is positive, you are in front of the face, and if it is negative, you are behind it. This is six times the volume. For that to work, all faces must list their corners in the same way, against the clock as seen from outside.</p>
<p>With whole numbers the result is exact. That matters more than you would think. One wrong answer, and the block gets a hole.</p>

<h3 id="cost-and-degeneracies">What It Costs</h3>
<p>If each new point looks at every face, $1{,}000$ points on a ball take about a million looks. That is nothing for a computer. For a million points it would be a million times more, and that takes too long.</p>
<p><b>So remember who sees what.</b> For each point that is still waiting, keep one face that it sees. When that face is cut away, the point must see one of the new ones, or it is inside. If you also take the points in random order, a million points need only a few dozen million steps.</p>
<p><b>Or take the farthest first.</b> From each face, take the point that is farthest in front of it. It is certainly a corner, and it swallows many others. That is what the program Qhull does, which is behind most tools for this.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Four points in one plane.</b> A cube has six square faces. A new point in the plane of such a face is neither in front nor behind. The code of the demo assumes that this doesn't happen. Real programs either join flat triangles into one face, or move all points by a tiny amount.</p>
<p><b>All points in one plane.</b> Then there is no pyramid to begin with, and the flat <a href="../convex-hull/index.html">convex hull</a> is what you need.</p>
<p><b>Rounding.</b> If your numbers have decimals, a point close to a face can come out on the wrong side. Allow a small margin, or round to whole numbers first.</p>
<p>There is a beautiful use of this. Take points on a sheet of paper and lift each one up by $x^2 + y^2$. Wrap them, and look at the wrapping from below. You see the <a href="../delaunay/index.html">Delaunay triangulation</a> of your points.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># a face (a, b, c): against the clock from outside
in_front(p, (a, b, c)):
  cross(b - a, c - a) * (p - a) > 0

wrap(points) {
  F <- the four faces of a first pyramid
  for each other point p {
    lit <- all faces in F that have p in front
    if lit is empty: continue      # p is inside
    E <- the edges u -> v of the faces in lit
    remove lit from F
    for each u -> v in E {
      if v -> u is not in E:       # the horizon
        add the face (u, v, p) to F
    }
  }
  return F
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag to turn the block. The points come from a ball, a cube or the skin of a ball. The line below counts corners, edges and faces. See how few of $1{,}000$ points in a ball are corners.</p>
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
    document.getElementById('h3note').textContent = h3P.length + ' points, and ' + V + ' of them are corners (red). There are ' + E + ' edges and ' + F + ' faces, and ' + F + ' = 2 · ' + V + ' − 4. Volume ' + vol.toFixed(3) + ', out of ' + ref.toFixed(3) + '.';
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
  <button onClick="h3New('ball')">Ball</button> <button onClick="h3New('cube')">Cube</button> <button onClick="h3New('sphere', 150)">Skin of a ball</button> <button onClick="h3New(h3Kind, 1000)">1,000 points</button>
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
