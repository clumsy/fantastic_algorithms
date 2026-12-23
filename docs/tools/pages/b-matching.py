import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Every student may join up to two clubs, and every club has room for so
many members. Each pairing of a student with a club is worth something to
both. Which should you choose? Matching pairs everybody at most once, so it
doesn't fit, but it nearly does.</p>
<p>The version that fits is b-matching: choosing edges of a graph so that
every vertex $v$ is on at most $b(v)$ of them, with the largest total
weight. With $b = 1$ everywhere it is ordinary matching. People who may
each join up to a few teams, servers that each accept a few connections,
and a lower bound for the travelling salesman (a tour is a set of edges
with exactly two at every vertex) are all b-matchings. Bipartite
b-matching is a flow problem,
<a href="../min-cost-flow/index.html">Minimum-Cost Flow</a>;
in a general graph odd cycles return, and a classic exact method is to
build a larger graph whose ordinary matchings are the b-matchings. Tutte
used that construction in 1954 to prove his factor theorem. I like it
because a small gadget for each edge reduces a whole family of problems
to one algorithm.</p>

<h3 id="the-gadget">The Gadget</h3>
<p>Make $b(v)$ copies of each vertex $v$. For each edge $uv$ of weight
$w$ add two new vertices $x$ and $y$, an edge $xy$ of weight $4w$,
edges from $x$ to every copy of $u$ and from $y$ to every copy of $v$,
each of weight $3w$. A matching in this graph treats the edge one of
three ways:</p>
<img src="img/gadget.svg" alt="the gadget for one edge uv with two copies of u and one of v: on the left x is matched to y, worth 4w, and the copies stay free; on the right x is matched to the first copy of u and y to the copy of v, worth 6w" style="display: block; width: 90%; margin: 2em auto;"/>
<ul>
<li>$x$ matched to $y$: worth $4w$, and $uv$ is not chosen.</li>
<li>$x$ matched to a copy of $u$ and $y$ to a copy of $v$: worth $6w$,
and $uv$ is chosen, using up one copy of each end.</li>
<li>Only one of $x$, $y$ matched to a copy: worth $3w$, less than
matching $x$ to $y$ and freeing the copy, so a maximum weight matching
never does this.</li>
</ul>
<p>For an edge of weight $5$ that is $20$ unused and $30$ used, a
difference of $10$, twice its weight. Half used it is worth only $15$, so
that never pays.</p>
<p>Every copy is matched at most once, so each $v$ is on at most $b(v)$
chosen edges, and a maximum weight matching of the gadget graph is worth
$4\sum w$ plus twice the best b-matching. <a href="../weighted-matching/index.html">Maximum Weight Matching (Weighted Blossom)</a>
finds it.</p>

<h3 id="size-and-alternatives">Size and Alternatives</h3>
<p>The gadget graph has $\sum_v b(v) + 2E$ vertices and
$E + \sum_{uv} (b(u) + b(v))$ edges, so it is only practical when the
capacities are small. With all capacities at most a constant it is
$O(V + E)$ vertices, and the $O(n^3)$ weighted blossom code gives
$O((V + E)^3)$. Algorithms whose running time does not depend on the
size of $b$ exist, for example Anstee's (1987). For unit weights, the same gadget finds a b-matching with the
most edges, and asking whether every vertex can be on exactly $b(v)$
edges (a <em>perfect b-matching</em>, or $b$-factor) is asking whether
the gadget graph has a perfect matching.</p>

<h3 id="implementation">Implementation</h3>
<p>The demo's code builds the gadget and runs the weighted matching
code from that post on it, then reads off the edges $uv$ whose $x$ and
$y$ are both matched to copies. On $1{,}500$ random graphs with up to
$7$ vertices, $12$ edges and capacities from $0$ to $3$, half with
weights, it agreed with a brute-force search over all subsets of edges.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>b_matching(G, b, w) {
  H <- empty graph
  for each v: add copies v_1 .. v_b(v)
  for each edge uv {
    add x, y and edge xy, weight 4 * w(uv)
    x -- each copy of u, weight 3 * w(uv)
    y -- each copy of v, weight 3 * w(uv)
  }
  M <- <a href="../weighted-matching/index.html">max_weight_matching</a>(H)
  return { uv : x and y both matched
               to copies in M }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the weighted edges (one "u v w" per line or
comma-separated) and the capacities (one "v b" each; any vertex not
listed gets the default), and find a maximum weight b-matching (red).
Next to each vertex is the number of chosen edges it is on, out of its
capacity.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function bmRandom() {
    const n = 9, out = new Map(), caps = [];
    for (let i = 0; i < 16; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.set(Math.min(u, v) + ' ' + Math.max(u, v), 1 + Math.floor(Math.random() * 9)); }
    for (let v = 0; v < n; v++) caps.push(v + ' ' + Math.floor(Math.random() * 4));
    document.getElementById('bmedges').value = [...out].map(([k, w]) => k + ' ' + w).join(', ');
    document.getElementById('bmcaps').value = caps.join(', ');
    bmRun();
}
function bmRun() {
    const { names, E } = gdParse(document.getElementById('bmedges').value, true), out = document.getElementById('bmout');
    const def = Math.max(0, Math.floor(+document.getElementById('bmdef').value) || 0), b = names.map(() => def);
    document.getElementById('bmcaps').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).forEach(([v, c]) => { const i = names.indexOf(v); if (i >= 0 && c !== undefined) b[i] = Math.max(0, Math.floor(+c) || 0); });
    if (E.some(e => !(e[2] >= 0) || !Number.isInteger(e[2]))) { out.textContent = 'Weights must be whole numbers, 0 or more.'; return; }
    if (b.reduce((s, x) => s + x, 0) + 2 * E.length > 400) { out.textContent = 'Too large for the demo: the gadget graph would have more than 400 vertices.'; return; }
    const loops = E.map(([u, v]) => u === v), edges = E.filter((_, i) => !loops[i]), idx = E.map((_, i) => i).filter(i => !loops[i]);
    const r = bMatching(names.length, b, edges), on = new Set(r.chosen.map(i => idx[i])), deg = names.map(() => 0);
    r.chosen.forEach(i => { deg[edges[i][0]]++; deg[edges[i][1]]++; });
    // each vertex's chosen edges out of its capacity, just outside the circle gdDraw puts it on
    const n = names.length, usage = names.map((_, v) => { const a = 2 * Math.PI * v / Math.max(1, n) - Math.PI / 2;
        return '<text x="' + (210 + 178 * Math.cos(a)) + '" y="' + (194 + 178 * Math.sin(a)) + '" text-anchor="middle" font-size="11" fill="' + (deg[v] === b[v] && b[v] > 0 ? 'red' : 'gray') + '">' + deg[v] + '/' + b[v] + '</text>'; }).join('');
    out.innerHTML = gdDraw(names, E, { edgeColor: i => on.has(i) ? 'red' : 'gray', edgeLabel: i => E[i][2], nodeStroke: v => deg[v] === b[v] && b[v] > 0 ? 'red' : 'black' }).replace('</svg>', usage + '</svg>') +
        '<p>Maximum weight ' + r.total + ' with ' + r.chosen.length + ' edges (red); vertices at full capacity are outlined in red. The gadget graph had ' +
        r.gadget.vertices + ' vertices and ' + r.gadget.edges + ' edges.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bmedges" rows="3" cols="60">a b 4, b c 6, c e 5, e f 4, d f 6, a d 5, a c 3, b e 2, c d 4, d e 3</textarea><br/>
  <label>capacities <input id="bmcaps" size="20" value="c 3, d 3, f 1"/></label>
  <label>default <input id="bmdef" size="2" value="2"/></label><br/>
  <button onClick="bmRun()">Match</button>
  <button onClick="bmRandom()">Random graph</button>
  <div id="bmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.4153/CJM-1954-033-3">A Short Proof of the Factor Theorem for Finite Graphs</a> - Tutte (1954), the reduction to perfect matching.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(87)90178-5">A Polynomial Algorithm for b-Matchings: An Alternative Approach</a> - Anstee (1987).</li>',
]
page('b-matching/index.html', 'b-Matching', body, 'cores/b-matching.js', demo_js, demo_html, 'bmRun();', further)
