import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On a street map the crossings are points and the streets are lines. Draw it
the other way round: every street is a point, and two points are joined when
the streets meet at a crossing. The new picture is easy to draw. But if
somebody shows you only the new one, can you find the old map again?</p>
<p>This post describes line graphs and how to recognise them. The line graph $L(G)$ of a graph $G$ has one vertex
for each edge of $G$, and two of them are adjacent when the edges share an endpoint. It turns questions about
edges into questions about vertices: a matching of $G$ is an independent set of $L(G)$, an edge colouring of $G$ is
a vertex colouring of $L(G)$, and an Eulerian tour of $G$ gives a Hamiltonian cycle of $L(G)$.</p>
<p>Going back is the
harder direction: given a graph $H$, is it the line graph of some $G$, and which? Independent sets are hard to
find in general graphs but easy in line graphs, because they are matchings, so recognising one is worth it.</p>
<p>I like
the subject because the answer is a short list of forbidden pictures, and the graph $G$ is determined by $H$ in all
but one case.</p>

<h3 id="cliques-at-vertices">Cliques at Vertices</h3>
<p>The edges of $G$ at one vertex all share it, so they form a clique in $L(G)$. Every edge of $G$ has two endpoints,
so every vertex of $L(G)$ lies in at most two of these cliques, and every edge of $L(G)$ lies in exactly one, the clique
of the endpoint the two edges share:</p>
<img src="img/pair.svg" alt="left: a graph G of five vertices and five edges, with the three edges at its central vertex drawn red; right: its line graph, with one vertex per edge of G, in which those three edges form a red triangle" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Krausz proved in 1943 that this is the whole story: $H$ is a line graph exactly when its edges can be split into
cliques with every vertex in at most two. Given such a cover, make a vertex of $G$ for each clique and an edge of $G$
for each vertex of $H$, joining its two cliques, or its one clique and a new private vertex. The demo's code finds a
cover by backtracking. Whitney showed in 1932 that the cover, and so $G$, is unique up to renaming for connected
graphs, with one exception: the triangle $K_3$ is the line graph of both the triangle and the claw $K_{1,3}$.</p>

<h3 id="a-local-test">A Local Test</h3>
<p>A vertex of $L(G)$ that is an edge $uv$ of $G$ has its neighbours split between the edges at $u$ and the edges at
$v$, two cliques. So it cannot have three neighbours that are pairwise non-adjacent: line graphs contain no
<em>claw</em>.</p>
<p>The claw is not enough. Van Rooij and Wilf showed in 1965 that $H$ is a line graph exactly when it is
claw-free and, whenever two triangles $abc$ and $abd$ share an edge and are both <em>odd</em>, $c$ and $d$ are
adjacent. A triangle is odd when some vertex is adjacent to one or three of its corners. In a line graph, the
three edges of $G$ behind an odd triangle all meet at one vertex, so they lie in one clique with those of the
other odd triangle. Beineke turned the same facts into a list of nine forbidden induced subgraphs in 1970. The demo's
code checks both tests against all $33{,}867$ labelled graphs with up to six vertices, of which $12{,}400$ are line graphs.</p>
<p>The local test takes $O(n^4)$ time as written. Roussopoulos (1973) and Lehot (1974) gave algorithms that recognise a
line graph and rebuild $G$ in time linear in the size of $H$, by growing the clique cover from one vertex
outwards; Naverniouk's contest code, which this post started from, uses a simpler search of that kind.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>is_line_graph(H) {
  if some vertex has three pairwise non-adjacent neighbours: return false      # a claw
  for each edge a b {
    T <- the vertices c adjacent to a and b with triangle a b c odd
    if two vertices of T are not adjacent: return false
  }
  return true
}

root_graph(H) {                           # a Krausz cover, by backtracking
  while some edge a b is uncovered {
    choose a clique K through a and b of uncovered edges, with every member in fewer than 2 cliques
    mark K's edges covered; backtrack if no choice works
  }
  one vertex of G per clique; each vertex of H is the edge joining its cliques
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a graph as edges like <code>0-1 1-2</code>, or pick one. The demo draws it, says whether it is a line graph,
and if so draws a root graph $G$ and checks that $L(G)$ is the graph typed in.</p>
'''
demo_js = ESC + r'''

const LG_PICK = { claw: '0-1 0-2 0-3', k4: '0-1 0-2 0-3 1-2 1-3 2-3', wheel: '0-1 0-2 0-3 0-4 0-5 1-2 2-3 3-4 4-5 5-1', net: '0-1 1-2 2-0 0-3 1-4 2-5', k5minus: '0-1 0-2 0-3 0-4 1-2 1-3 1-4 2-3 2-4' };
function lgParse(txt) {
    const E = [], ok = /^(\s*\d+\s*-\s*\d+\s*)*$/.test(txt);
    if (!ok) return null;
    for (const m of txt.matchAll(/(\d+)\s*-\s*(\d+)/g)) { const a = +m[1], b = +m[2]; if (a !== b && a < 30 && b < 30) E.push([a, b]); }
    return E;
}
function lgDrawGraph(n, E, title, hi) {
    const W = 230, H = 210, R = 80, pos = Array.from({ length: n }, (_, i) => [W / 2 + R * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 105 + R * Math.sin(2 * Math.PI * i / n - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 20) + '" width="' + W + '" style="max-width: 48%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="' + title + '">';
    E.forEach(([a, b]) => svg += '<line x1="' + pos[a][0].toFixed(1) + '" y1="' + pos[a][1].toFixed(1) + '" x2="' + pos[b][0].toFixed(1) + '" y2="' + pos[b][1].toFixed(1) + '" stroke="currentColor" stroke-width="1.5"/>');
    pos.forEach(([x, y], i) => svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="9" fill="white" stroke="' + (hi && hi.has(i) ? 'red' : 'currentColor') + '" stroke-width="2"/><text x="' + x.toFixed(1) + '" y="' + (y + 4).toFixed(1) + '" text-anchor="middle" font-size="11" fill="black">' + i + '</text>');
    return svg + '<text x="' + W / 2 + '" y="' + (H + 14) + '" text-anchor="middle" font-size="15" font-style="italic" fill="currentColor">' + title + '</text></svg>';
}
function lgRun() {
    const out = document.getElementById('lgout'), E = lgParse(document.getElementById('lgin').value);
    if (!E || !E.length) { out.textContent = 'Type edges like 0-1 1-2 2-0, with vertices numbered below 30.'; return; }
    const n = Math.max(...E.flat()) + 1;
    if (n > 16) { out.textContent = 'Use at most 16 vertices.'; return; }
    const H = Array.from({ length: n }, () => new Array(n).fill(false));
    E.forEach(([a, b]) => { H[a][b] = H[b][a] = true; });
    const yes = isLineGraph(H), G = yes ? rootGraph(H) : null;
    let claw = null;
    if (!yes) for (let v = 0; v < n && !claw; v++) { const N = []; for (let u = 0; u < n; u++) if (H[v][u]) N.push(u); for (let i = 0; i < N.length && !claw; i++) for (let j = i + 1; j < N.length && !claw; j++) for (let k = j + 1; k < N.length && !claw; k++) if (!H[N[i]][N[j]] && !H[N[i]][N[k]] && !H[N[j]][N[k]]) claw = [v, N[i], N[j], N[k]]; }
    let html = lgDrawGraph(n, E, 'H', claw ? new Set(claw) : null);
    if (G) html += lgDrawGraph(G.n, G.edges, 'G, with L(G) = H');
    html += '<p>' + escapeHtml(yes ? 'A line graph: vertex i of H is edge i of G, ' + G.edges.map(([a, b], i) => i + ' = ' + a + '-' + b).join(', ') + '.' : 'Not a line graph' + (claw ? ': vertex ' + claw[0] + ' and its neighbours ' + claw.slice(1).join(', ') + ' form a claw (red).' : ': it has no claw, but two odd triangles on one edge whose third corners are not adjacent.')) + '</p>';
    out.innerHTML = html;
}
function lgPick(k) { document.getElementById('lgin').value = LG_PICK[k]; lgRun(); }
'''
demo_html = r'''
<div id="demo">
  edges <input id="lgin" value="0-1 0-2 0-3 1-2 1-3 2-3" size="40"/> <button onClick="lgRun()">Test</button>
  <button onClick="lgPick('k4')">K4</button> <button onClick="lgPick('claw')">Claw</button> <button onClick="lgPick('net')">Net</button>
  <button onClick="lgPick('wheel')">Wheel</button> <button onClick="lgPick('k5minus')">K5 minus an edge</button>
  <div id="lgout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/S0021-9800(70)80019-9">Characterizations of Derived Graphs</a> - Beineke (1970), Journal of Combinatorial Theory: the nine forbidden subgraphs.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01904834">The Interchange Graph of a Finite Graph</a> - van Rooij and Wilf (1965), Acta Mathematica Academiae Scientiarum Hungaricae.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2371086">Congruent Graphs and the Connectivity of Graphs</a> - Whitney (1932), American Journal of Mathematics: a connected graph is determined by its line graph, except for the triangle and the claw.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321850.321853">An Optimal Algorithm to Detect a Line Graph and Output Its Root Graph</a> - Lehot (1974), Journal of the ACM.</li>',
 '<li><a rel="external" href="https://naverniouk.com/tools/">Igor Naverniouk\'s code archive</a> - lineGraph.cpp, tested on UVa 10988.</li>',
]
page('line-graphs/index.html', 'Line Graphs and How to Recognise Them', body, 'cores/line-graphs.js', demo_js, demo_html, 'lgRun();', further)
