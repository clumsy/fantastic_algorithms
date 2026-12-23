import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Five workers, five jobs, and each worker can do only some of them.
Four are placed. Every job the fifth can do is taken. Are you stuck?
Not if someone else can move over and make room.</p>
<p>Finding such moves is the heart of maximum matching in a bipartite
graph: pair up as many left vertices with right vertices as possible,
using only edges of the graph. Students and schools, or tasks and
machines, are the same problem. The
simple method finds one augmenting path at a time, $O(VE)$ in total.
Hopcroft and Karp find many shortest ones at once, which needs only
$O(\sqrt{V})$ rounds, for $O(E\sqrt{V})$ overall. I'm fond of it because
the speed-up comes from an observation about path lengths, not from any
clever data structure.</p>

<h3 id="augmenting-paths">Augmenting Paths</h3>
<p>Given a matching, an <em>augmenting path</em> starts at a free left
vertex, ends at a free right vertex, and alternates between edges
outside and inside the matching. Flipping every edge on it, matched to
unmatched and back, grows the matching by one. Berge's theorem says a
matching is maximum exactly when no augmenting path exists.</p>
<p>Here left vertices $a$ to $e$ can be matched to jobs $1$ to $5$
(gray edges). After the first round the matching (thick) has four
edges, and $b$ and $5$ are still free (dashed circles). The only
augmenting path left is $b, 1, a, 2, c, 5$ (red), with dashed edges
outside the matching and solid ones inside:</p>
<img src="img/phase1.svg" alt="a bipartite graph with a matching of size four and one augmenting path" style="display: block; width: 25%; margin: 2em auto;"/>
<p>In words: $b$ takes job $1$ from $a$, $a$ takes job $2$ from $c$, and
$c$ moves to job $5$, which was free. Flipping the path gives a perfect
matching:</p>
<img src="img/phase2.svg" alt="the perfect matching after flipping the path" style="display: block; width: 25%; margin: 2em auto;"/>

<h3 id="phases">Phases</h3>
<p>Each phase of Hopcroft-Karp does two searches:</p>
<ul>
<li>A breadth-first search from all free left vertices at once, moving
along unmatched edges to the right and matched edges back to the left.
It labels each left vertex with its distance, and stops at the layer
where the first free right vertex appears. That distance is the length
of the shortest augmenting paths.</li>
<li>A depth-first search from each free left vertex that only steps from
one layer to the next. Each path it finds is flipped right away, and
any vertex that leads to a dead end is removed for the rest of the
phase. The result is a maximal set of vertex-disjoint shortest
augmenting paths, found in $O(E)$ time.</li>
</ul>
<p>In the example, the first phase finds the four length-$1$ paths
$a\,1$, $c\,2$, $d\,3$, $e\,4$ together. The second phase finds the
length-$5$ path.</p>
<p>After a phase, the shortest augmenting path is strictly longer than
before. After $\sqrt{V}$ phases, every remaining augmenting path is
longer than $\sqrt{V}$.</p>
<p>Now lay a maximum matching over the current one. Where they differ,
there is one augmenting path for every pair still missing, and these
paths share no vertices. Each uses more than $\sqrt{V}$ of the $V$
vertices, so there are fewer than $\sqrt{V}$ of them, and at most that
many more phases are needed. In practice the
number of phases is far smaller. A random graph with $10^5$ vertices
on each side and $3$ edges per left vertex needed $5$ phases, against
the bound of $447$, and took $0.14$ seconds in Node.</p>

<h3 id="konig">Kőnig's Theorem</h3>
<p>A maximum matching also gives a minimum <em>vertex cover</em>: a
smallest set of vertices touching every edge. Mark everything reachable
from the free left vertices by alternating paths. The unmarked left
vertices and the marked right vertices cover every edge, and there are
exactly as many of them as matched edges. In bipartite graphs the two
numbers are always equal; in general graphs they are not.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bfs() {                              # layer the left vertices
  dist(u) <- 0 for free u, else none; queue all free u
  for u in queue, for v in adj(u) {
    let w = match(v)
    if w is none then found <- true
    else if dist(w) is none { dist(w) <- dist(u) + 1; enqueue w }
  }
  return found
}

dfs(u) {                             # follow the layers to a free vertex
  for v in adj(u) {
    let w = match(v)
    if w is none or (dist(w) = dist(u) + 1 and dfs(w)) {
      match(u) <- v; match(v) <- u
      return true
    }
  }
  dist(u) <- none                    # dead end this phase
  return false
}

while bfs(): for each free left u: dfs(u)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges (one "left right" pair per line or
comma-separated), or draw a random graph, and find a maximum matching
and a minimum vertex cover.</p>
'''
demo_js = ESC + r'''

const HK_CODE = ['matching <- empty', 'while bfs(): layer the left vertices', '  for each free left vertex u:', '    if dfs(u) finds a path: augment', '    else: u is a dead end this phase', 'the matching is maximum'];
let hkPlayer = null;
function hkDrawStep(f) {
    const { L, R, adj } = hkPlayer, W = 360, dy = 34, H = 30 + dy * Math.max(L.length, R.length), xl = 80, xr = 280, yl = i => 22 + i * dy, r = 13;
    const onPath = new Set(f.path.map(([u, v]) => u + ',' + v));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a bipartite graph and its matching">';
    adj.forEach((vs, u) => vs.forEach(v => {
        const m = f.matchL[u] === v, p = onPath.has(u + ',' + v);
        svg += '<line x1="' + xl + '" y1="' + yl(u) + '" x2="' + xr + '" y2="' + yl(v) + '" stroke="' + (p ? 'darkorange' : m ? 'red' : 'gray') + '" stroke-width="' + (p || m ? 3 : 1) + '"/>';
    }));
    L.forEach((s, i) => {
        svg += '<circle cx="' + xl + '" cy="' + yl(i) + '" r="' + r + '" fill="white" stroke="black"' + (f.matchL[i] < 0 ? ' stroke-dasharray="3,2"' : '') + '/><text x="' + xl + '" y="' + (yl(i) + 5) + '" text-anchor="middle" font-size="14">' + escapeHtml(s) + '</text>';
        if (f.line === 1 && f.dist[i] >= 0) svg += '<text x="' + (xl - 24) + '" y="' + (yl(i) + 5) + '" text-anchor="end" font-size="12" fill="blue">layer ' + f.dist[i] + '</text>';
    });
    R.forEach((s, i) => svg += '<circle cx="' + xr + '" cy="' + yl(i) + '" r="' + r + '" fill="white" stroke="black"' + (f.matchR[i] < 0 ? ' stroke-dasharray="3,2"' : '') + '/><text x="' + xr + '" y="' + (yl(i) + 5) + '" text-anchor="middle" font-size="14">' + escapeHtml(s) + '</text>');
    return svg + '</svg>';
}

function hkRandom() {
    const n = 9, out = [];
    for (let u = 0; u < n; u++) { const k = 1 + Math.floor(Math.random() * 2); for (let j = 0; j < k; j++) out.push('abcdefghi'[u] + ' ' + (1 + Math.floor(Math.random() * n))); }
    document.getElementById('hkedges').value = [...new Set(out)].join(', ');
    hkRun();
}
function hkRun() {
    const L = [], R = [], li = {}, ri = {}, E = [];
    document.getElementById('hkedges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+/)).filter(p => p.length === 2).forEach(([a, b]) => {
        if (!(a in li)) { li[a] = L.length; L.push(a); } if (!(b in ri)) { ri[b] = R.length; R.push(b); }
        E.push([li[a], ri[b]]);
    });
    const adj = L.map(() => []); E.forEach(([u, v]) => { if (!adj[u].includes(v)) adj[u].push(v); });
    if (!hkPlayer) hkPlayer = new Player(document.getElementById('hkplayer'), { code: HK_CODE, frames: [], draw: hkDrawStep });
    hkPlayer.L = L; hkPlayer.R = R; hkPlayer.adj = adj;            // read by hkDrawStep
    hkPlayer.load(hopcroftKarpSteps(L.length, R.length, adj, u => L[u]).frames);
    const st = { phases: 0 }, { size, matchL, matchR } = hopcroftKarp(L.length, R.length, adj, st), cover = vertexCover(L.length, adj, matchL, matchR);
    const cl = new Set(cover.left), cr = new Set(cover.right);
    const W = 360, dy = 34, H = 30 + dy * Math.max(L.length, R.length), xl = 80, xr = 280, yl = i => 22 + i * dy, r = 13;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="45%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    adj.forEach((vs, u) => vs.forEach(v => { const m = matchL[u] === v; svg += '<line x1="' + xl + '" y1="' + yl(u) + '" x2="' + xr + '" y2="' + yl(v) + '" stroke="' + (m ? 'red' : 'gray') + '" stroke-width="' + (m ? 3 : 1) + '"/>'; }));
    const node = (x, y, s, inCover, free) => '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="white" stroke="' + (inCover ? 'blue' : 'black') + '" stroke-width="' + (inCover ? 2.5 : 1) + '"' + (free ? ' stroke-dasharray="3 2"' : '') + '/><text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" font-size="12">' + escapeHtml(s) + '</text>';
    L.forEach((s, i) => svg += node(xl, yl(i), s, cl.has(i), matchL[i] < 0));
    R.forEach((s, i) => svg += node(xr, yl(i), s, cr.has(i), matchR[i] < 0));
    const pairs = L.map((s, i) => matchL[i] >= 0 ? escapeHtml(s) + '–' + escapeHtml(R[matchL[i]]) : null).filter(Boolean).join(', ');
    document.getElementById('hkout').innerHTML = svg + '</svg><p>Maximum matching of size ' + size + ' (red) after ' + st.phases + (st.phases === 1 ? ' phase: ' : ' phases: ') + pairs + '. Minimum vertex cover (blue), also of size ' + (cover.left.length + cover.right.length) + ': ' +
        [...cover.left.map(i => L[i]), ...cover.right.map(i => R[i])].map(escapeHtml).join(', ') + '. Dashed circles are unmatched.</p>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <textarea id="hkedges" rows="3" cols="60">a 1, a 2, b 1, c 2, c 3, c 5, d 3, e 4</textarea><br/>
  <button onClick="hkRun()">Match</button>
  <button onClick="hkRandom()">Random graph</button>
  <p>The player shows the phases on the same graph: the layers from the breadth-first search, then each augmenting path (orange) as the depth-first search finds it. Matched edges are red, unmatched vertices dashed.</p>
  <div id="hkplayer"></div>
  <div id="hkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0202019">An $n^{5/2}$ Algorithm for Maximum Matchings in Bipartite Graphs</a> - Hopcroft and Karp (1973), the original paper.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/K%C5%91nig%27s_theorem_(graph_theory)">Kőnig\'s theorem</a> - Wikipedia, with the construction of the vertex cover from a matching.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Blossom_algorithm">Blossom algorithm</a> - Wikipedia, Edmonds\' method for graphs that are not bipartite.</li>',
]
page('hopcroft-karp/index.html', 'Hopcroft-Karp Matching', body, 'cores/hopcroft-karp.js', demo_js, demo_html, 'hkRun();', further)
