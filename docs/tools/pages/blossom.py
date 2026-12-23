import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Match workers with jobs, and there are two sides to keep apart. Let
anybody pair up with anybody, and three friends in a triangle are
enough to confuse the search.</p>
<p>Edmonds' blossom algorithm finds a maximum matching in such a general
graph, one that need not be bipartite. Pairing up players,
roommates or chemical bonds gives graphs with odd cycles, where the
bipartite methods such as <a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a>
fail. Edmonds' 1965 paper solved the problem in polynomial time and is
one of the papers that made "polynomial time" the standard definition
of efficient. I'm fond of it because it handles the troublesome odd
cycles by shrinking each one to a single vertex.</p>

<h3 id="the-trouble-with-odd-cycles">The Trouble with Odd Cycles</h3>
<p>As in the bipartite case, a matching can be grown along an
<em>augmenting path</em>: a path between two unmatched vertices whose
edges alternate between outside and inside the matching. Search for one
by growing an alternating tree from an unmatched root, stepping out
along an unmatched edge and back along a matched one.</p>
<p>In a bipartite graph every vertex is reached at an even or an odd
distance, never both. An odd cycle breaks that. Here the matching
(thick) is $ab$, $cd$, $ef$, and $r$ and $g$ are unmatched (dashed
circles). The search from $r$ goes to $a$, back along the matched edge
to $b$, and then around the five-cycle $b, c, d, e, f$ (red) in both
directions:</p>
<img src="img/blossom.svg" alt="a five-cycle with matched edges cd and ef, attached to a path r, a, b" style="display: block; width: 45%; margin: 2em auto;"/>
<p>Going clockwise, $c$ is reached by an unmatched edge, so the search
would only continue from $c$ along its matched edge to $d$, and would
never try the edge $cg$. The augmenting path $r, a, b, f, e, d, c, g$
exists, but it reaches $c$ from the other side.</p>

<h3 id="shrinking-blossoms">Shrinking Blossoms</h3>
<p>Such an odd cycle, entered through a vertex whose matched edge leads
out of it (its <em>base</em>, $b$, in blue), is a <em>blossom</em>.
Edmonds' idea is to contract it into a single vertex $B$ and keep
searching in the smaller graph:</p>
<img src="img/contracted.svg" alt="the blossom contracted to one vertex B, with path r, a, B, g" style="display: block; width: 25%; margin: 2em auto;"/>
<p>Now $r, a, B, g$ is an augmenting path. Edmonds proved that the
contracted graph has an augmenting path exactly when the original one
does. To lift the path back, enter the cycle at the base and go around
whichever way leaves through the right vertex with the matching still
alternating. There always is one: the cycle is odd, so of the two ways
round to a vertex, one has an even number of edges, and that's the one
that fits. Here that is $b, f, e, d, c$, and flipping the full path
gives a perfect matching of $4$ edges:</p>
<img src="img/augmented.svg" alt="the perfect matching after flipping the lifted path" style="display: block; width: 45%; margin: 2em auto;"/>

<h3 id="implementation">Implementation</h3>
<p>The demo's code does not build contracted graphs. It gives every
vertex a <em>base</em>, and contracting a blossom sets the base of all
its vertices to the blossom's base. The search treats vertices with
the same base as one. When the search finds an edge between two even
vertices of the tree, it finds their lowest common ancestor, which is
the base of the new blossom, and rewrites parent pointers along both
sides so the path can be read back later. Each search is $O(V^2)$ in
this array form and there are up to $V$ of them, for $O(V^3)$ in total.
A random graph with $2{,}000$ vertices and $6{,}000$ edges took $9$
milliseconds in Node.</p>
<p>Micali and Vazirani extended the Hopcroft-Karp phase idea to general
graphs for $O(E\sqrt{V})$, at the cost of a much more intricate
algorithm. Weighted matching uses blossoms too, with dual variables on
each blossom.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>find_path(root) {                   # BFS over even vertices
  base(v) <- v and parent(v) <- none for all v
  queue <- [root]
  for v in queue, for each neighbour w of v {
    if base(v) = base(w) or match(v) = w then continue
    if w = root or w's mate has a parent {     # edge between two even vertices
      let b = lca(v, w)                     # base of the new blossom
      mark the cycle v .. b .. w; fix parents along both sides
      for each u in the blossom: base(u) <- b; enqueue u if new
    } else if parent(w) is none {
      parent(w) <- v
      if w is unmatched then return w        # augmenting path found
      enqueue match(w)
    }
  }
  return none
}

for each unmatched v: flip the path ending at find_path(v)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges (one "u v" pair per line or
comma-separated) and find a maximum matching. The count of contracted
blossoms shows how often the odd-cycle case came up.</p>
'''
demo_js = ESC + r'''

function blRandom() {
    const n = 12, out = new Set();
    for (let i = 0; i < 18; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(Math.min(u, v) + ' ' + Math.max(u, v)); }
    document.getElementById('bledges').value = [...out].join(', ');
    blRun();
}
function blRun() {
    const names = [], id = {}, E = [];
    const vid = s => { if (!(s in id)) { id[s] = names.length; names.push(s); } return id[s]; };
    document.getElementById('bledges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).forEach(p => {
        if (p.length === 2 && p[0]) E.push([vid(p[0]), vid(p[1])]); else if (p.length === 1 && p[0]) vid(p[0]);
    });
    const n = names.length, trace = [], pairs = maxMatching(n, E, trace), mate = new Map();
    pairs.forEach(([u, v]) => { mate.set(u, v); mate.set(v, u); });
    const W = 420, cx = W / 2, cy = 190, R = 150, r = 15;
    const P = names.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' 380" width="60%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    E.forEach(([u, v]) => { if (u === v) return; const m = mate.get(u) === v; svg += '<line x1="' + P[u][0] + '" y1="' + P[u][1] + '" x2="' + P[v][0] + '" y2="' + P[v][1] + '" stroke="' + (m ? 'red' : 'gray') + '" stroke-width="' + (m ? 3 : 1) + '"/>'; });
    names.forEach((s, i) => svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="' + r + '" fill="white" stroke="black"' + (mate.has(i) ? '' : ' stroke-dasharray="3 2"') + '/><text x="' + P[i][0] + '" y="' + (P[i][1] + 4) + '" text-anchor="middle" font-size="12">' + escapeHtml(s) + '</text>');
    document.getElementById('blout').innerHTML = svg + '</svg><p>Maximum matching of ' + pairs.length + ' edges (red): ' +
        pairs.map(([u, v]) => escapeHtml(names[u]) + '–' + escapeHtml(names[v])).join(', ') + '. ' + (n - 2 * pairs.length) + ' of ' + n + ' vertices unmatched (dashed). Blossoms contracted: ' + trace.length + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bledges" rows="3" cols="60">r a, a b, b c, c d, d e, e f, f b, c g</textarea><br/>
  <button onClick="blRun()">Match</button>
  <button onClick="blRandom()">Random graph</button>
  <div id="blout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.4153/CJM-1965-045-4">Paths, Trees, and Flowers</a> - Edmonds (1965), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321941.321942">An Efficient Implementation of Edmonds\' Algorithm for Maximum Matching on Graphs</a> - Gabow (1976), the $O(V^3)$ version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1980.12">An $O(\\sqrt{|V|} \\cdot |E|)$ Algorithm for Finding Maximum Matching in General Graphs</a> - Micali and Vazirani (1980).</li>',
]
page('blossom/index.html', "Edmonds' Blossom Algorithm", body, 'cores/blossom.js', demo_js, demo_html, 'blRun();', further)
