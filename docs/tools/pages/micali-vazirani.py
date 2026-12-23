import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two hikers stand on either side of a ridge. They want to reach two
different huts in the valley, and their paths may never touch. Either they
manage it, or there is one spot on the mountain that both of them have to
pass.</p>
<p>That race downhill is the heart of the Micali-Vazirani algorithm, which
finds a maximum matching in a general graph in $O(E\sqrt{V})$ time. For bipartite graphs
<a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> reached that
bound in 1973 by working in phases, each of which finds many shortest
augmenting paths at once. In a general graph the odd cycles that
<a href="../blossom/index.html">Edmonds' Blossom Algorithm</a> shrinks
get in the way of a breadth-first search, and Micali and Vazirani's 1980
paper was the first to carry the phase idea over. A complete proof
took much longer; Vazirani gave one, with a simpler description of the
algorithm, in a paper first posted in 2012, and this post follows it.
That paper calls the algorithm, for all practical purposes, still the
most efficient known for the problem. I like it because it gets the
shortest paths of a graph with odd cycles from two depth first searches
racing each other downhill.</p>

<h3 id="phases">Phases</h3>
<p>An augmenting path runs between two unmatched (free) vertices,
alternating between edges outside and inside the matching, and flipping
it adds one edge to the matching. Hopcroft and Karp's argument works in
any graph: if each phase augments along a <em>maximal</em> set of
vertex-disjoint <em>shortest</em> augmenting paths, the shortest length
grows every phase, and after about $\sqrt{V}$ phases fewer than
$\sqrt{V}$ augmentations are missing. That gives $O(\sqrt{V})$ phases,
so the work is finding such a set in $O(E)$ time.</p>
<p>In a bipartite graph a breadth-first search from the free vertices
does it, because every vertex is reached only at an even or only at an
odd distance. With an odd cycle a vertex can be reached both ways, and
the shortest odd path to it may run through a vertex whose shortest even
path goes the other way round the cycle.</p>

<h3 id="levels-and-bridges">Levels and Bridges</h3>
<p>Micali and Vazirani give every vertex two numbers: its
<em>evenlevel</em> and <em>oddlevel</em>, the lengths of the shortest
even and odd alternating paths to it from a free vertex. The smaller is
its <em>minlevel</em>, the larger its <em>maxlevel</em>. The search goes
level by level as in Hopcroft-Karp: from vertices at an even level along
unmatched edges, from vertices at an odd level along their matched edge.
An edge that gives its far end that end's minlevel is a <em>prop</em>,
and the near end becomes one of the far end's predecessors. Any other
edge is a <em>bridge</em>. Its <em>tenacity</em> is the length of the
shortest alternating walk from a free vertex, over the bridge and back
to a free vertex: $\text{evenlevel}(u) + \text{evenlevel}(v) + 1$ for an
unmatched bridge, the same with oddlevels for a matched one.</p>
<p>Maxlevels come from bridges. Processing the bridges of tenacity $t$
at search level $(t - 1)/2$, the vertices "behind" a bridge get their
maxlevel as $t$ minus their minlevel. Here the matching is $ab$, $ce$,
$dg$ and $f$ is free:</p>
<img src="img/levels.svg" alt="vertices drawn in layers by minlevel, f at level 0 up to e and g at level 4; the unmatched edge eg is a bridge of tenacity 9; the green and red search trees from e and g meet at b, the bud of the petal c, d, e, g, whose vertices get their second levels" style="display: block; width: 90%; margin: 2em auto;"/>
<p>The search reaches $e$ and $g$ at evenlevel $4$, along different
sides of the odd cycle, so the unmatched edge $eg$ is a bridge of
tenacity $9$. The shortest odd path to $e$ goes round through $g$: $5$
edges, $9 - 4$.</p>

<h3 id="double-depth-first-search">Double Depth First Search</h3>
<p>For a bridge $(s, t)$ the algorithm runs two depth first searches at
once, a green one from $s$ and a red one from $t$, both stepping only
from a vertex to its predecessors, so always downhill. They take turns
so that neither gets ahead: the one at the higher level moves. Each wants
to reach a free vertex, along paths that share no vertex. If they reach
two different free vertices, the green path, the bridge and the red path
form an augmenting path of length $t$, the shortest possible.</p>
<p>If they run into each other at a vertex $v$, green first backs off
and looks for another way down to $v$'s level or lower; failing that,
red does. If neither can, every way down from either side passes through
$v$: it is the <em>bottleneck</em>. In the figure both searches must
pass through $b$. The vertices the two searches visited, apart from $v$,
form a <em>petal</em> with bud $v$; they get their maxlevels, and later
searches treat the whole petal as if it were its bud, jumping straight
to it. These jumps are how the algorithm avoids contracting the graph
the way Edmonds' algorithm does.</p>
<p>After an augmenting path is found, its vertices are removed for the
rest of the phase, and so is every vertex left with no predecessors, as
it can no longer be reached by a shortest path. To flip the path, the
parts that jumped over petals are filled in by "opening" each petal: from
an <em>outer</em> vertex, one whose minlevel is even, walk down its
predecessors to the bud; from an <em>inner</em> one go up its search tree to the petal's bridge, across it and down the
other tree.</p>

<h3 id="implementation">Implementation</h3>
<p>The demo's code follows the steps in Vazirani's paper. On
$6{,}000$ random graphs with up to $16$ vertices, half of them starting
from a random maximal matching so that long paths through odd cycles
are needed, every phase was checked against a brute-force search over
all simple alternating paths. Its paths were vertex-disjoint and as
short as any augmenting path, and none of that length was left after it.
The final matchings were maximum. It also agreed with the blossom post's
code on $20{,}000$ more graphs with up to $111$ vertices.</p>
<p>On a random graph with $20{,}000$ vertices and $40{,}000$ edges it
took $17$ phases and about $110$ milliseconds in Node, against
$490$ milliseconds for the blossom post's $O(V^3)$-style search. With
$100{,}000$ vertices and $150{,}000$ edges it took $43$ phases and
$2$ seconds. On random graphs the phase count stays far below the
$2\sqrt{V}$ worst case, which is $633$ there. The code is a direct
transcription of the steps rather than a tuned implementation, and it
does not reproduce every bookkeeping detail behind the paper's
worst-case bound.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>phase() {
  free vertices: evenlevel 0
  for i = 0, 1, 2, ... {
    MIN: from each vertex at level i
      (even: unmatched edges; odd: matched)
      edge reaching v first: prop, pred(v) += u
      any other edge: bridge
    MAX: for each bridge of tenacity 2 * i + 1 {
      DDFS from bud*(s) and bud*(t)
      two free vertices: open petals, augment,
        erase the path and orphaned vertices
      bottleneck b: new petal with bud b;
        maxlevel(x) = 2 * i + 1 - minlevel(x)
    }
    stop after the level that augmented
  }
}
repeat phase() while it augments
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges (one "u v" pair per line or
comma-separated) and step through the phases. Each phase shows the
augmenting paths it found, with the edges that join the matching in
red, those that stay in blue and those that leave it dashed, and how many
petals it formed.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let mvState = null;
function mvRandom() {
    const n = 16, out = new Set();
    while (out.size < 22) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(Math.min(u, v) + ' ' + Math.max(u, v)); }
    document.getElementById('mvedges').value = [...out].join(', ');
    mvRun();
}
function mvRun() {
    const { names, E } = gdParse(document.getElementById('mvedges').value, false), trace = [];
    mvMatching(names.length, E, trace);
    const steps = [], mate = new Array(names.length).fill(-1);
    trace.forEach(({ paths, petals }) => {
        if (!paths.length) return;
        const before = mate.slice();
        paths.forEach(P => { for (let k = 0; k + 1 < P.length; k += 2) { mate[P[k]] = P[k + 1]; mate[P[k + 1]] = P[k]; } });
        steps.push({ paths, petals, before, after: mate.slice() });
    });
    mvState = { names, E, steps, k: 0 };
    const sel = document.getElementById('mvphase');
    sel.innerHTML = steps.map((_, k) => '<option value="' + k + '">phase ' + (k + 1) + '</option>').join('') || '<option>no edges</option>';
    mvShow(0);
}
function mvShow(k) {
    const { names, E, steps } = mvState, out = document.getElementById('mvout');
    if (!steps.length) { out.innerHTML = gdDraw(names, E, {}) + '<p>No edges, nothing to match.</p>'; return; }
    mvState.k = k = Math.max(0, Math.min(steps.length - 1, k));
    document.getElementById('mvphase').value = k;
    const S = steps[k], on = new Set();
    S.paths.forEach(P => { for (let j = 0; j + 1 < P.length; j++) on.add(Math.min(P[j], P[j + 1]) + '-' + Math.max(P[j], P[j + 1])); });
    const col = i => { const [u, v] = E[i], key = Math.min(u, v) + '-' + Math.max(u, v);
        if (S.after[u] === v) return on.has(key) ? 'red' : 'blue';
        return 'gray'; };
    const left = i => { const [u, v] = E[i]; return S.before[u] === v && S.after[u] !== v; };
    const size = S.after.filter((v, u) => v > u).length, len = S.paths[0].length - 1;
    out.innerHTML = gdDraw(names, E, { edgeColor: col, edgeDash: left, nodeStroke: v => S.before[v] < 0 && S.after[v] >= 0 ? 'red' : 'black' }) +
        '<p>Phase ' + (k + 1) + ' of ' + steps.length + ': ' + S.paths.length + ' augmenting path' + (S.paths.length > 1 ? 's' : '') + ' of length ' + len + ' (' +
        S.paths.map(P => P.map(v => escapeHtml(names[v])).join('–')).join('; ') + '), ' + S.petals + ' petal' + (S.petals === 1 ? '' : 's') + ' formed. Matching now ' + size +
        ' edges (red: new, blue: kept' + (E.some((_, i) => left(i)) ? ', dashed: left the matching' : '') + '). ' + (k === steps.length - 1 ? 'The next phase finds no augmenting path, so the matching is maximum.' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mvedges" rows="3" cols="60">0 1, 2 3, 4 3, 4 1, 0 5, 6 7, 8 2, 2 7, 8 3, 9 10, 8 1, 1 5, 11 6, 1 3, 0 6, 0 10</textarea><br/>
  <button onClick="mvRun()">Match</button>
  <button onClick="mvRandom()">Random graph</button>
  <button onClick="mvShow(mvState.k - 1)">&larr; phase</button>
  <select id="mvphase" onchange="mvShow(+this.value)"></select>
  <button onClick="mvShow(mvState.k + 1)">phase &rarr;</button>
  <div id="mvout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1980.12">An $O(\\sqrt{|V|} \\cdot |E|)$ Algorithm for Finding Maximum Matching in General Graphs</a> - Micali and Vazirani (1980).</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1210.4594">A Simplification of the MV Matching Algorithm and its Proof</a> - Vazirani (2012, revised 2013), the description and proof followed here.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0202019">An $n^{5/2}$ Algorithm for Maximum Matchings in Bipartite Graphs</a> - Hopcroft and Karp (1973), the phase argument.</li>',
]
page('micali-vazirani/index.html', 'Micali-Vazirani Matching', body, 'cores/micali-vazirani.js', demo_js, demo_html, 'mvRun();', further)
