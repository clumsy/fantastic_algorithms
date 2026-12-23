import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Walk through a city, keep the houses on your left, and turn left at every
corner. After a while you are back where you started, and you have walked round
one block. Do this from every street, in both directions, and you have found
every block in the city.</p>
<p>This post describes how to find the faces of a planar graph drawn with straight edges, the regions it
cuts the plane into, in $O(E \log E)$ time, and how to answer "which face is this point in?" in
$O(\log n)$ per query after building a slab structure. A map of countries, the floor plan of a building, a
mesh, or the arrangement of roads around a city block are such graphs, and their faces are the things people
ask about: the area of a block, the room a sensor is in, the country a click falls into.</p>
<p>The faces come from a
single rule applied at every vertex, and every directed edge belongs to exactly one of them.</p>
<p>I like the method
because a picture that looks like it needs a flood fill comes out of sorting each vertex's neighbours by angle.</p>

<h3 id="walking-around-a-face">Walking Around a Face</h3>
<p>Sort the neighbours of every vertex counter-clockwise by the angle of the edge, with the exact comparison
from <a href="../dot-and-cross/index.html">Dot and Cross Products: Lines and Segments</a>. Now take any directed edge
$u \to v$ and walk so that the face is always on the left. At $v$, the edges around it divide the plane into
wedges, and the face on the left of $u \to v$ is the wedge just clockwise of the edge $v \to u$. So the walk
leaves $v$ by the next edge clockwise from $v \to u$, and repeats until it comes back to $u \to v$:</p>
<img src="img/walk.svg" alt="a plane graph of seven vertices and four bounded faces, each shaded a different colour; red arrows walk around the green face, keeping it on the left" style="display: block; width: 55%; margin: 2em auto;"/>
<p>Each directed edge has exactly one face on its left and is followed by exactly one edge, so the walks
partition the $2E$ directed edges. Each walk is one face. The shoelace formula on a walk gives a positive area
for a bounded face, traversed counter-clockwise, and a negative one for the outer face of a connected graph,
which is traversed clockwise.</p>
<p>A tree has a single walk of area $0$ that goes along each edge twice. For a
connected graph, Euler's formula $V - E + F = 2$ is a check. On $300$ random connected plane graphs the demo's
code found $2{,}263$ faces, with one negative walk per graph and areas summing to zero.</p>
<p>The sorting dominates: $O(E \log E)$ in all. A graph with several components has one outer walk per
component, and placing each component's outer walk inside the face of another that surrounds it takes one
point location per component.</p>

<h3 id="point-location">Point Location</h3>
<p>Draw a vertical line through every vertex. Between two consecutive lines, in a <em>slab</em>, no edge
starts, ends or crosses another, so the edges that span the slab are sorted from bottom to top, the same way
at every $x$ in it. To locate a point $q$, binary search the slab by $x$, then binary search the slab's edges with an
orientation test for the last edge below $q$. The face above that edge, which is the face on the left of the
edge directed rightwards, contains $q$. With no edge below, $q$ is in the unbounded face. Both searches are
$O(\log n)$:</p>
<img src="img/slabs.svg" alt="the same graph cut into vertical slabs by dashed lines through its vertices; the slab holding the query point q is highlighted, and the edge just below q is blue" style="display: block; width: 55%; margin: 2em auto;"/>
<p>Storing every slab separately takes $O(n^2)$ memory in the worst case, since an edge can span many slabs.
Neighbouring slabs differ only by the edges that start or end on the line between them, so a sweep from left
to right can build each slab from the previous one. Sarnak and Tarjan made that sweep's search tree
<em>persistent</em>, keeping every old version while sharing the unchanged parts, which brings the memory to
$O(n)$ with the same $O(\log n)$ queries. When all queries are known in advance, the sweep can also answer them
in order, with an ordinary balanced tree. The demo's code matched testing every face polygon on
$60{,}000$ random queries.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>faces(V, E) {
  sort the neighbours of each vertex counter-clockwise by angle
  for each directed edge (u, v) not yet on a face {
    start a new face f
    repeat {
      mark (u, v) as on f
      w <- the neighbour of v just clockwise of u
      (u, v) <- (v, w)
    } until (u, v) is marked
  }
}

locate(q) {
  s <- the slab whose x range contains q.x            # binary search
  e <- the last edge of s with q on or above it       # binary search, orientation tests
  return e ? the face above e : the unbounded face
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Generate a random plane graph. Each bounded face gets its own colour, with its area. Move the mouse
over the drawing, or click, to locate a point: its slab is highlighted, the edge just below it is blue, and
the face found is outlined.</p>
'''
demo_js = ESC + r'''

let plG = null, plL = null, plQ = [240, 160];
function plRandom(n) {
    const P = [], key = new Set();
    while (P.length < n) { const p = [20 + Math.floor(Math.random() * 44) * 10, 20 + Math.floor(Math.random() * 28) * 10]; if (!key.has(p + '')) { key.add(p + ''); P.push(p); } }
    const cross3 = (a, b, c, d) => orient(a, b, c) * orient(a, b, d) < 0 && orient(c, d, a) * orient(c, d, b) < 0;
    const through = (a, b, p) => orient(a, b, p) === 0 && Math.min(a[0], b[0]) <= p[0] && p[0] <= Math.max(a[0], b[0]) && Math.min(a[1], b[1]) <= p[1] && p[1] <= Math.max(a[1], b[1]) && p !== a && p !== b;
    const cand = [];
    for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) cand.push([i, j, (P[i][0] - P[j][0]) ** 2 + (P[i][1] - P[j][1]) ** 2]);
    cand.sort((a, b) => a[2] - b[2]);
    let E = [];
    for (const [i, j] of cand) if (!E.some(([u, v]) => cross3(P[i], P[j], P[u], P[v])) && !P.some(p => through(P[i], P[j], p))) E.push([i, j]);
    const connected = es => { const adj = P.map(() => []); es.forEach(([u, v]) => { adj[u].push(v); adj[v].push(u); }); const seen = new Set([0]), st = [0]; while (st.length) for (const w of adj[st.pop()]) if (!seen.has(w)) { seen.add(w); st.push(w); } return seen.size === n; };
    for (let t = 0; t < E.length * 0.5; t++) { const k = Math.floor(Math.random() * E.length), G = E.filter((_, i) => i !== k); if (connected(G)) E = G; }
    // screen y points down: flip it so that counter-clockwise means what it does in the text
    const M = P.map(([x, y]) => [x, 320 - y]);
    plG = { P, M, E, F: planarFaces(M, E) };
    plL = buildLocator(M, E, plG.F);
    plDraw();
}
function plDraw() {
    const { P, M, E, F } = plG, hue = i => 'hsl(' + (i * 137) % 360 + ', 70%, 85%)', qm = [plQ[0], 320 - plQ[1]], f = locatePoint(plL, qm);
    let svg = '<svg id="plsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a random plane graph with its faces">';
    F.faces.forEach((w, i) => { if (F.area[i] > 0) svg += '<polygon points="' + w.map(v => P[v].join(',')).join(' ') + '" fill="' + hue(i) + '" fill-opacity="0.8" stroke="none"/>'; });
    let lo = -1;
    for (let s = 0; s + 1 < plL.xs.length; s++) if (plL.xs[s] <= qm[0] && qm[0] < plL.xs[s + 1]) lo = s;
    if (lo >= 0) {
        svg += '<rect x="' + plL.xs[lo] + '" y="0" width="' + (plL.xs[lo + 1] - plL.xs[lo]) + '" height="320" fill="#ffff66" fill-opacity="0.25"/>';
        const S = plL.slabs[lo]; let a = -1;
        S.forEach((e, k) => { if (orient(M[e.u], M[e.v], qm) >= 0) a = k; });
        if (a >= 0) svg += '<line x1="' + P[S[a].u][0] + '" y1="' + P[S[a].u][1] + '" x2="' + P[S[a].v][0] + '" y2="' + P[S[a].v][1] + '" stroke="blue" stroke-width="4"/>';
    }
    E.forEach(([u, v]) => svg += '<line x1="' + P[u][0] + '" y1="' + P[u][1] + '" x2="' + P[v][0] + '" y2="' + P[v][1] + '" stroke="currentColor" stroke-width="1.3"/>');
    if (f >= 0) svg += '<polygon points="' + F.faces[f].map(v => P[v].join(',')).join(' ') + '" fill="none" stroke="red" stroke-width="2.5"/>';
    P.forEach(p => svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="2.5" fill="currentColor"/>');
    svg += '<circle cx="' + plQ[0] + '" cy="' + plQ[1] + '" r="5" fill="red"/>';
    document.getElementById('plfig').innerHTML = svg + '</svg>';
    const bounded = F.area.filter(a => a > 0).length;
    document.getElementById('plnote').textContent = P.length + ' vertices, ' + E.length + ' edges, ' + F.faces.length + ' faces (' + bounded + ' bounded): V − E + F = ' + (P.length - E.length + F.faces.length) + '. The point is ' + (f < 0 ? 'in the unbounded face.' : 'in a face with ' + F.faces[f].length + ' sides and area ' + F.area[f].toLocaleString('en-US') + '.');
}
function plMove(ev) { const svg = document.getElementById('plsvg'); if (!svg) return; const r = svg.getBoundingClientRect(); plQ = [(ev.clientX - r.left) * 480 / r.width, (ev.clientY - r.top) * 320 / r.height]; plDraw(); }
function plInit() { const f = document.getElementById('plfig'); f.addEventListener('click', plMove); f.addEventListener('pointermove', ev => { if (ev.pointerType === 'mouse') plMove(ev); }); plRandom(18); }
'''
demo_html = r'''
<div id="demo">
  <button onClick="plRandom(10)">10 vertices</button> <button onClick="plRandom(18)">18 vertices</button> <button onClick="plRandom(40)">40 vertices</button>
  <div id="plfig"></div>
  <p id="plnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/geometry/planar.html">Finding Faces of a Planar Graph</a> and <a rel="external" href="https://cp-algorithms.com/geometry/point-location.html">Point Location in O(log n)</a> - cp-algorithms (e-maxx).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/6138.6151">Planar Point Location Using Persistent Search Trees</a> - Sarnak and Tarjan (1986), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0205015">Multidimensional Searching Problems</a> - Dobkin and Lipton (1976), SIAM Journal on Computing: the slab method.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapters 2 and 6 on doubly-connected edge lists and point location.</li>',
]
page('planar-faces/index.html', 'Faces of a Planar Graph and Point Location', body, 'cores/planar-faces.js', demo_js, demo_html, 'plInit();', further)
