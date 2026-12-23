import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A chess club pairs its members for the evening, and every possible pair
promises a game of a certain quality. Taking the best game first sounds
sensible. But it can spoil two good games for the sake of one very good
one.</p>
<p>What the club wants is a maximum weight matching in a general graph,
and Edmonds' weighted blossom algorithm finds it: every edge has a weight, and the
goal is a set of edges, no two sharing a vertex, of the largest total
weight.</p>
<p>In a bipartite graph this is the assignment problem, solved by
<a href="../hungarian/index.html">Hungarian Algorithm</a>; in a
general graph odd cycles get in the way, as they do for <a href="../blossom/index.html">Edmonds' Blossom Algorithm</a>. Edmonds
solved it in 1965, in the same year as the unweighted case, by describing
the matching polytope exactly and running a primal-dual method over it.</p>
<p>Pairing players by skill, decoding errors in surface-code quantum
memories and the minimum weight perfect matching step of Christofides'
travelling salesman heuristic all use it.</p>
<p>I like it because one extra family of
inequalities, one for each odd set of vertices, is all that separates a
linear program with fractional answers from one whose best answers are
always matchings.</p>

<h3 id="greedy-and-the-lp">Greedy and the Linear Program</h3>
<p>Taking edges heaviest first fails already on a path: with weights
$2, 3, 2$ it takes the middle edge and stops at $3$, while the two outer
edges give $4$ (left). The natural linear program puts a value
$x_e \ge 0$ on every edge, at most $1$ in total at each vertex, and
maximises $\sum_e w_e x_e$. On a bipartite graph its optimum is always a
matching. On a triangle with weight $1$ everywhere, $1/2$ on each edge
meets every vertex constraint and is worth $3/2$, while any matching has
one edge (right).</p>
<img src="img/weighted.svg" alt="left: the path a, b, c, d with weights 2, 3, 2, where greedy takes the middle edge for 3 and the optimum takes the outer two for 4; right: a triangle u, v, w with 1/2 on each edge, worth 3/2, more than any matching" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Edmonds' theorem is that adding, for every set $B$ of an odd number
of vertices, the constraint that the edges inside $B$ carry at most
$(|B| - 1)/2$ in total cuts away exactly the fractional corners: the
optimum of the larger program is attained at a matching. The triangle's
set $\{u, v, w\}$ allows only $1$.</p>

<h3 id="duals-and-blossoms">Duals and Blossoms</h3>
<p>The dual program gives every vertex a price $y_v \ge 0$ and every odd
set a price $z_B \ge 0$, and asks that each edge be covered:
$y_u + y_v + \sum_{B \ni u, v} z_B \ge w_{uv}$. Any covering bounds every
matching from above, so a matching and a covering of equal value are
both optimal.</p>
<p>On the path with weights $2, 3, 2$, the prices $\frac12, \frac32,
\frac32, \frac12$ cover all three edges and add up to $4$. So no matching
can be worth more than $4$, and the two outer edges are worth exactly
that.</p>
<p>The algorithm keeps a covering and a matching and moves
them towards that point. Only <em>tight</em> edges, covered with no
slack, may be used. Only odd sets that are currently blossoms get a
positive $z_B$. A vertex with $y_v &gt; 0$ must be matched by the end.</p>
<p>Each phase grows alternating trees from the unmatched vertices along
tight edges, exactly as in the unweighted algorithm, shrinking an odd
cycle of tight edges into a blossom when the search closes one, and
augmenting when two trees meet. When no tight edge leads anywhere new,
the prices change by an amount $\delta$: outer (even) vertices lose
$\delta$, inner (odd) ones gain it, outer blossoms gain $2\delta$ and
inner ones lose it. Tight edges inside the trees stay tight, and
$\delta$ is the largest step that keeps the covering valid. It stops at
the first of four events. An edge from the tree to a new vertex becomes
tight. An edge between two outer vertices becomes tight, closing a
blossom or an augmenting path. An inner blossom's price reaches $0$,
and it is expanded back into its cycle. Or an outer vertex's price
reaches $0$, and then every unmatched vertex has price $0$, the
conditions above all hold, and the matching is optimal.</p>

<h3 id="implementation">Implementation</h3>
<p>The demo's code keeps every vertex and blossom in arrays of size
$2V$, with a slack value for each, so that finding $\delta$ costs $O(V)$
rather than a scan of all edges. A phase ends with an augmentation, so
there are at most $V/2$ of them. Within a phase, each price change adds
a vertex or blossom to the trees or expands one, so there are $O(V)$
changes of $O(V)$ each, and the tree growth scans $O(V^2)$ vertex pairs
in total. That is $O(V^2)$ per phase and $O(V^3)$ overall. Prices start at half the largest weight; the code
doubles them so that every step is an integer. It agreed with brute
force over all matchings on $3{,}000$ random graphs with up to $10$
vertices. A random graph with $500$ vertices and $12{,}624$ edges took
$184$ milliseconds in Node. Galil, Micali and Gabow (1986) brought the
bound to $O(VE \log V)$ and Gabow (1990) to $O(VE + V^2 \log V)$, with
more elaborate data structures for the same primal-dual steps; Galil's
survey from 1986 explains the earlier ones. Minimum weight perfect
matching reduces to it: replace each weight $w$ with $C - w$ for a $C$
large enough that one more edge always outweighs any saving, and the
answer is a perfect matching, if one exists, of the least original
weight.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>max_weight_matching(G, w) {
  y(v) <- max weight / 2 for all v; no blossoms
  repeat {
    grow trees from the unmatched vertices
      along tight edges, shrinking blossoms
    if two trees meet: augment; next phase
    delta <- min of:
      y(v) for outer v               # done if this
      slack of outer-to-free edges
      slack / 2 of outer-outer edges
      z(B) / 2 for inner blossoms B
    outer v: y -= delta; inner v: y += delta
    outer B: z += 2 delta; inner B: z -= 2 delta
    expand inner blossoms with z(B) = 0
  } until delta came from y(v)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the weighted edges (one "u v w" per line or
comma-separated) and find a maximum weight matching (red), compared with
taking edges heaviest first.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function wmRandom() {
    const n = 10, out = new Map();
    for (let i = 0; i < 18; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.set(Math.min(u, v) + ' ' + Math.max(u, v), 1 + Math.floor(Math.random() * 9)); }
    document.getElementById('wmedges').value = [...out].map(([k, w]) => k + ' ' + w).join(', ');
    wmRun();
}
function wmRun() {
    const { names, E } = gdParse(document.getElementById('wmedges').value, true), out = document.getElementById('wmout');
    if (E.some(e => !(e[2] >= 0) || !Number.isInteger(e[2]))) { out.textContent = 'Weights must be whole numbers, 0 or more.'; return; }
    const r = maxWeightMatching(names.length, E), on = new Set(r.pairs.map(([u, v]) => u + '-' + v));
    // the heaviest copy of each matched pair is the one drawn red
    const best = {}; E.forEach(([u, v, w], i) => { const k = Math.min(u, v) + '-' + Math.max(u, v); if (!(k in best) || w > E[best[k]][2]) best[k] = i; });
    const used = new Set(); let greedy = 0;
    [...E].sort((a, b) => b[2] - a[2]).forEach(([u, v, w]) => { if (u !== v && !used.has(u) && !used.has(v)) { used.add(u); used.add(v); greedy += w; } });
    const matched = i => { const [u, v] = E[i], k = Math.min(u, v) + '-' + Math.max(u, v); return on.has(k) && best[k] === i; };
    out.innerHTML = gdDraw(names, E, { edgeColor: i => matched(i) ? 'red' : 'gray', edgeLabel: i => E[i][2] }) +
        '<p>Maximum weight ' + r.total + ' with ' + r.pairs.length + ' edges (red): ' + r.pairs.map(([u, v]) => escapeHtml(names[u]) + '–' + escapeHtml(names[v])).join(', ') +
        '. Heaviest edge first gets ' + greedy + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="wmedges" rows="3" cols="60">a b 4, b c 6, c g 3, c d 5, d e 6, e f 5, f h 2, f b 5</textarea><br/>
  <button onClick="wmRun()">Match</button>
  <button onClick="wmRandom()">Random graph</button>
  <div id="wmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.6028/jres.069B.013">Maximum Matching and a Polyhedron with 0,1-Vertices</a> - Edmonds (1965), the weighted algorithm and the odd-set constraints.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/6462.6502">Efficient Algorithms for Finding Maximum Matching in Graphs</a> - Galil (1986), a survey of the weighted and unweighted algorithms.</li>',
]
page('weighted-matching/index.html', 'Maximum Weight Matching (Weighted Blossom)', body, 'cores/weighted-matching.js', demo_js, demo_html, 'wmRun();', further)
