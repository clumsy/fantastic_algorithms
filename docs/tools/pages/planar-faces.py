import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Walk through a city, keep the houses on your left, and turn left at every corner. After a while you are back where you started, and you have walked round one block.</p>
<p>Do this from every street, in both directions, and you have found every block in the city. You didn't need a map, only the order of the streets at each corner.</p>
<p>A computer needs this more often than you would think. It has a list of corners and streets, or of walls, or of borders. But the questions are about what lies between them. How large is this block? Which room is this lamp in? Which country did you click on?</p>
<p>I like it because it looks like a job for paint, and all it takes is turning left.</p>

<h3 id="walking-around-a-face">Seven Corners</h3>
<p>Here is a small town with seven corners and ten streets. Start in $C$ and walk to $D$. Keep to the left all the time. The red arrows show where you go:</p>
<img src="img/walk.svg" alt="a town of seven corners A to G and ten streets with four blocks, each shaded in its own colour; red arrows walk round the green block C, D, E, G, keeping it on the left"/>
<p>At $D$ there is only one way on, to $E$. At $E$ you could go to $F$ or to $G$. The street to $G$ is further to the left, so take that. In $G$ there are three ways, and the leftmost one goes to $C$. You are back, and the block is $CDEG$.</p>
<p>Now start with a street that you haven't used in this direction, and do the same again. Go on until there is none left:</p>
<table class="steps">
<thead><tr><th>walk</th><th>streets</th><th>area</th></tr></thead>
<tbody>
<tr><td>C D E G</td><td>4</td><td>12,400</td></tr>
<tr><td>A B G F</td><td>4</td><td>14,250</td></tr>
<tr><td>B C G</td><td>3</td><td>5,400</td></tr>
<tr><td>E F G</td><td>3</td><td>5,550</td></tr>
<tr><td>A F E D C B</td><td>6</td><td class="result">&minus;37,600</td></tr>
</tbody>
</table>
<p><b>The last one is the outside.</b> There you walk round the whole town with the fields on your left. You go the other way round, so its <a href="../polygon-area/index.html">area</a> comes out negative. That is how you recognise it. It is also exactly the sum of the four blocks.</p>
<p><b>The number of streets fits too.</b> $4 + 4 + 3 + 3 + 6 = 20$, and that is every one of the ten streets once in each direction.</p>

<h3 id="why-you-come-back">Why You Always Come Back</h3>
<p>For each street and direction there is exactly one next street. And there is exactly one that you could have come from. So the walk can't run into the middle of an old one. The only place where it can end is its own beginning.</p>
<p><b>Counting is a good check.</b> Take the corners, subtract the streets, add the regions with the outside. For a map in one piece you always get $2$. Here it is $7 - 10 + 5 = 2$. Leonhard Euler found that in 1750. If your program gets something else, there is a mistake in it.</p>
<p><b>A dead end is no problem.</b> If there is only one street at a corner, you turn round and go back. A map without any block, like a tree, gives a single walk with the area $0$.</p>

<h3 id="how-to-find-the-leftmost-street">Which Street Is the Leftmost</h3>
<p>At every corner, sort the streets once by their direction, against the clock. If you arrive from $E$, look for $E$ in this list and take the one just before it. That is the leftmost.</p>
<p>Don't compute angles for that. Rounding errors could swap two streets that lie close together. The <a href="../dot-and-cross/index.html">cross product</a> says which of two is further left, and with whole numbers it is exact.</p>
<p><b>The sorting is most of the work.</b> For a town with a million streets that is about $20$ million comparisons. All the walks together take only two million steps.</p>

<h3 id="point-location">In Which Block Is the Lamp?</h3>
<p>Now someone gives you a point and wants to know the block. You could try all of them. For one question that is fine. For many you want something faster.</p>
<p>Draw a line straight up through every corner. That cuts the town into six strips. Inside a strip no street begins, ends or crosses another one. So they lie above each other like the shelves of a cupboard:</p>
<img src="img/slabs.svg" alt="the same town cut into strips by dashed lines through its corners; the strip with the lamp q is highlighted, and the street just below the lamp is blue"/>
<p><b>First find the strip</b>, by <a href="../binary-search/index.html">halving</a>. The lamp $q$ is between $E$ and $C$.</p>
<p><b>Then find the shelf</b>, by halving again. In this strip there are three streets, from the bottom $BC$, $GC$ and $ED$. The lamp is above $GC$ and below $ED$.</p>
<p><b>Then read off the block.</b> Each street knows what is above it. For $GC$ that is $CDEG$. If there is no street below the lamp, it is outside.</p>
<p>With a million corners both steps together take about $40$ comparisons.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p>Real maps are less tidy than this one:</p>
<ul>
<li><b>Memory.</b> A long street appears in every strip that it crosses. In the worst case that is corners times streets. But two strips side by side are nearly the same. A tree that keeps its old versions stores only what changes, and then the memory grows only with the number of corners. Neil Sarnak and Robert Tarjan found that in 1986.</li>
<li><b>All questions known before.</b> Then you need no strips. Move a line from left to right over the town, keep the streets that it crosses in order, and answer each question as you pass it.</li>
<li><b>Streets that cross without a corner.</b> Then the walks are wrong. Find the <a href="../segment-intersection/index.html">crossings</a> first and make each one a corner.</li>
<li><b>Two towns.</b> Each has its own walk round the outside. If one of them lies inside a block of the other, look up one of its corners to find out in which.</li>
</ul>
<p>In books the blocks are called faces, and a map without crossings is called a planar graph. To find all faces takes $O(E \log E)$ for $E$ streets, and to find the face of a point takes $O(\log n)$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>find_faces(corners, streets) {
  at each corner, sort the streets by direction,
    against the clock
  for each street u -> v not used yet {
    start a new face
    repeat {
      mark u -> v as used, it borders this face
      w <- the one just before u in v's list
      (u, v) <- (v, w)
    } until u -> v is used
  }
}

find_block(q) {
  strip <- halve until q lies between two lines
  s <- halve until s is the last street below q
  if there is none: return outside
  return the face above s
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the town from above, and each block has its area written below when the lamp is in it. Move the mouse over it, or tap, to move the lamp. You see its strip, the street just below it in blue, and its block with a red border. Then try larger towns.</p>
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
    plSet(P, E);
}
function plTown() {
    plQ = [285, 170];
    plSet([[80, 220], [190, 260], [310, 230], [370, 140], [260, 60], [140, 90], [230, 160]], [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [5, 0], [5, 6], [6, 2], [1, 6], [6, 4]]);
}
function plSet(P, E) {
    // screen y points down: flip it so that counter-clockwise means what it does in the text
    const M = P.map(([x, y]) => [x, 320 - y]);
    plG = { P, M, E, F: planarFaces(M, E) };
    plL = buildLocator(M, E, plG.F);
    plDraw();
}
function plDraw() {
    const { P, M, E, F } = plG, hue = i => 'hsl(' + (i * 137) % 360 + ', 70%, 85%)', qm = [plQ[0], 320 - plQ[1]], f = locatePoint(plL, qm);
    let svg = '<svg id="plsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a town with its blocks">';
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
    document.getElementById('plnote').textContent = P.length + ' corners − ' + E.length + ' streets + ' + F.faces.length + ' regions = ' + (P.length - E.length + F.faces.length) + '. The regions are ' + bounded + ' block' + (bounded === 1 ? '' : 's') + ' and the outside. The lamp is ' + (f < 0 ? 'outside.' : 'in a block with ' + F.faces[f].length + ' streets round it and an area of ' + F.area[f].toLocaleString('en-US') + '.');
}
function plMove(ev) { const svg = document.getElementById('plsvg'); if (!svg) return; const r = svg.getBoundingClientRect(); plQ = [(ev.clientX - r.left) * 480 / r.width, (ev.clientY - r.top) * 320 / r.height]; plDraw(); }
function plInit() { const f = document.getElementById('plfig'); f.addEventListener('click', plMove); f.addEventListener('pointermove', ev => { if (ev.pointerType === 'mouse') plMove(ev); }); plTown(); }
'''
demo_html = r'''
<div id="demo">
  <button onClick="plTown()">seven corners</button> <button onClick="plRandom(18)">18 corners</button> <button onClick="plRandom(40)">40 corners</button>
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
