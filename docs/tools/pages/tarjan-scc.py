import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In a town of one-way streets, being able to drive somewhere doesn't
mean you can drive back. Which places form a group in which you can
always do both? In a directed graph these groups are the strongly
connected components: the maximal groups of vertices in which every
vertex can reach every other.</p>
<p>Tarjan's algorithm finds all of them in one depth-first search, in $O(V + E)$ time, and outputs them in reverse
topological order of the component graph as a by-product. Compilers
use it on call graphs and data-flow graphs, and 2-SAT solvers use it to
decide satisfiability. I'm fond of it because one integer per vertex,
the <em>low-link</em>, is enough to see where each component ends.</p>

<h3 id="index-and-low-link">Index and Low-Link</h3>
<p>Run a depth-first search and number the vertices in the order they
are first visited; that is the vertex's <em>index</em>. Push each
vertex on a stack when it is visited. A vertex's <em>low-link</em> is
the smallest index it can reach through its DFS subtree plus one edge
back to a vertex that is still on the stack.</p>
<p>Picture the search as a climb down into a cave of one-way passages.
The low-link says how far back up you can get from a vertex by going
on, since you can't turn round. Here is a graph of $8$
vertices with each vertex labelled index/low, searching from $a$.
Solid edges are DFS tree edges, dashed ones are the rest:</p>
<img src="img/graph.svg" alt="a directed graph with three strongly connected components, labelled with index and low-link" style="display: block; width: 60%; margin: 2em auto;"/>
<p>The search goes $a, b, c$, and the edge $c \to a$ gives $c$ the
low-link $0$. From $c$ it enters $d, e, f$, where $f \to d$ gives
low-link $3$. From $f$ it reaches $h$ and then $g$, and $g \to h$ gives
$g$ the low-link $6$.</p>

<h3 id="popping-components">Popping Components</h3>
<p>When the search finishes a vertex $v$ and $\text{low}(v) =
\text{index}(v)$, nothing below $v$ reaches above it, so $v$ is the
first-visited vertex of a component. Everything above $v$ on the stack
belongs to that component; pop it off. A vertex whose low-link is
smaller stays on the stack for an ancestor to collect.</p>
<p>In the example, $h$ finishes first with index and low-link both $6$,
and the pop takes $g$ and $h$. The edge $e \to g$ is then ignored when
updating $e$, because $g$ is no longer on the stack: it reaches $g$, but
$g$ cannot reach back. Then $d$ pops $\{d, e, f\}$, and $a$ pops
$\{a, b, c\}$.</p>
<p>Components come out sinks first. Reversing the output order gives a
topological order of the <em>condensation</em>, the graph with one
vertex per component, which is always acyclic:</p>
<img src="img/condensation.svg" alt="the condensation: three components in a chain" style="display: block; width: 45%; margin: 2em auto;"/>
<p>Kosaraju's algorithm finds the same components with two passes, one
over the reversed graph. Tarjan's uses one pass and no reversed copy.
A recursive implementation overflows the call stack on long paths, so
the demo's code keeps an explicit stack of (vertex, next edge) pairs.
On a random graph of $10^6$ vertices and $3 \times 10^6$ edges, it took
$0.54$ seconds in Node and found a giant component of $884{,}950$
vertices plus $115{,}050$ singletons.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>strongconnect(v) {
  index(v) <- low(v) <- counter++
  push v; mark v on stack
  for each edge v -> w {
    if w has no index {
      strongconnect(w)
      low(v) <- min(low(v), low(w))
    } else if w is on stack {
      low(v) <- min(low(v), index(w))
    }
  }
  if low(v) = index(v) {
    pop vertices down to and including v; they form one component
  }
}

for each vertex v without an index: strongconnect(v)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edge list (one "u v" pair per line or
comma-separated) and find the components. They are listed in the order
the algorithm pops them. The player steps through the search on the same
graph: the current vertex is outlined red, each vertex shows
index/low, the stack is listed below, and finished components take a
colour.</p>
'''
demo_js = ESC + r'''

const SCC_CODE = ['visit v: index(v) <- low(v) <- counter++; push v', '  edge v -> w, w unvisited: visit w', '  edge v -> w, w on the stack: low(v) <- min(low(v), index(w))', '  edge v -> w, w in a finished component: ignore', '  after w: low(v) <- min(low(v), low(w))', '  low(v) = index(v): pop down to v, one component'];
let sccPlayer = null;
function sccDrawStep(f) {
    const { names, edges } = sccPlayer, n = names.length, W = 420, cx = W / 2, cy = 170, R = 135, r = 19;
    const palette = ['#2a8a2a', 'blue', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'navy'];
    const P = names.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' 380" width="420" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif"><defs><marker id="sccstep" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="gray"/></marker></defs>';
    edges.forEach(([u, v]) => {
        if (u === v) return;
        const [x1, y1] = P[u], [x2, y2] = P[v], d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d, on = (u === f.v && v === f.w) || (u === f.w && v === f.v && (f.line === 1 || f.line === 4));
        svg += '<line x1="' + (x1 + ux * r) + '" y1="' + (y1 + uy * r) + '" x2="' + (x2 - ux * r) + '" y2="' + (y2 - uy * r) + '" stroke="' + (on ? 'red' : 'gray') + '" stroke-width="' + (on ? 2.5 : 1) + '" marker-end="url(#sccstep)"/>';
    });
    names.forEach((s, i) => {
        const c = f.comp[i] >= 0 ? palette[f.comp[i] % palette.length] : 'black', cur = i === f.v;
        svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="' + r + '" fill="' + (f.index[i] >= 0 && f.comp[i] < 0 ? '#eef2ff' : 'white') + '" stroke="' + (cur ? 'red' : c) + '" stroke-width="' + (cur ? 3 : 1.5) + '"/>';
        svg += '<text x="' + P[i][0] + '" y="' + (P[i][1] - 2) + '" text-anchor="middle" font-size="14" fill="' + c + '">' + escapeHtml(s) + '</text>';
        if (f.index[i] >= 0) svg += '<text x="' + P[i][0] + '" y="' + (P[i][1] + 12) + '" text-anchor="middle" font-size="10" fill="gray">' + f.index[i] + '/' + f.low[i] + '</text>';
    });
    svg += '<text x="10" y="370" font-size="14" fill="black">stack: ' + (f.stack.length ? f.stack.map(v => escapeHtml(names[v])).join(' ') : '(empty)') + '</text>';
    return svg + '</svg>';
}


// the question before a step (player.js)
function sccAsk(f, g) {
    const ends = g.line === 5, v = ends ? g.v : g.w, nm = escapeHtml(String(sccPlayer.names[v]));
    if (!ends && (g.line !== 4 || (f.line === 5 && f.v === v))) return null;
    return { q: 'All edges of ' + nm + ' are done. Its index is ' + f.index[v] + ' and its low is ' + f.low[v] + '. Is a component complete?', a: ['yes', 'no'], right: ends ? 0 : 1,
        why: ends ? 'From here nothing leads further up than ' + nm + ' itself, so everything above it on the stack belongs to it.' : 'From here a way leads back to someone with a smaller index, who belongs to the same component.' };
}

function sccRun() {
    const names = [], id = {}, edges = [];
    const vid = s => { if (!(s in id)) { id[s] = names.length; names.push(s); } return id[s]; };
    document.getElementById('sccedges').value.split(/[\n,]+/).map(s => s.trim().split(/\s+|->/).filter(Boolean)).forEach(p => {
        if (p.length === 1) vid(p[0]); else if (p.length === 2) edges.push([vid(p[0]), vid(p[1])]);
    });
    const n = names.length, adj = Array.from({ length: n }, () => []);
    edges.forEach(([u, v]) => adj[u].push(v));
    const { comps, index, low } = tarjanSCC(n, adj), { id: cid } = condensation(n, adj, comps);
    if (!sccPlayer) sccPlayer = new Player(document.getElementById('sccplayer'), { code: SCC_CODE, frames: [], draw: sccDrawStep, ask: sccAsk });
    sccPlayer.names = names; sccPlayer.edges = edges;          // read by sccDrawStep
    sccPlayer.load(tarjanSteps(n, adj, v => names[v]));
    const palette = ['red', 'blue', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'olive', 'navy'];
    const col = v => comps[cid[v]].length > 1 ? palette[cid[v] % palette.length] : 'gray';
    const W = 420, cx = W / 2, cy = 190, R = 150, r = 15;
    const P = names.map((_, i) => [cx + R * Math.cos(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2), cy + R * Math.sin(2 * Math.PI * i / Math.max(1, n) - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' 380" width="60%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif"><defs><marker id="sccarr" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z"/></marker></defs>';
    edges.forEach(([u, v]) => {
        if (u === v) return;
        const [x1, y1] = P[u], [x2, y2] = P[v], d = Math.hypot(x2 - x1, y2 - y1), ux = (x2 - x1) / d, uy = (y2 - y1) / d;
        const same = cid[u] === cid[v];
        svg += '<line x1="' + (x1 + ux * r) + '" y1="' + (y1 + uy * r) + '" x2="' + (x2 - ux * r) + '" y2="' + (y2 - uy * r) + '" stroke="' + (same ? col(u) : 'black') + '" stroke-width="' + (same ? 2 : 1) + '" marker-end="url(#sccarr)"/>';
    });
    names.forEach((s, i) => svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="' + r + '" fill="white" stroke="' + col(i) + '" stroke-width="2"/><text x="' + P[i][0] + '" y="' + (P[i][1] + 4) + '" text-anchor="middle" font-size="12" fill="' + col(i) + '">' + escapeHtml(s) + '</text>');
    svg += '</svg>';
    const rows = comps.map((c, i) => '<tr><td>' + (i + 1) + '</td><td style="color: ' + col(c[0]) + ';">{' + c.map(v => escapeHtml(names[v])).sort().join(', ') + '}</td><td>' + escapeHtml(names[c[c.length - 1]]) + '</td></tr>').join('');
    const il = names.map((s, i) => escapeHtml(s) + ' ' + index[i] + '/' + low[i]).join(', ');
    document.getElementById('sccout').innerHTML = svg + '<p>' + n + ' vertices, ' + edges.length + ' edges, ' + comps.length + ' components. Index/low: ' + il + '.</p><table class="trace"><tr><th>popped</th><th>component</th><th>root</th></tr>' + rows + '</table>';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <textarea id="sccedges" rows="4" cols="60">a b, b c, c a, c d, d e, e f, f d, e g, g h, h g, f h</textarea><br/>
  <button onClick="sccRun()">Find components</button>
  <div id="sccout"></div>
  <div id="sccplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0201010">Depth-First Search and Linear Graph Algorithms</a> - Tarjan (1972), the original paper, which also covers biconnected components.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0898-1221(81)90008-0">A Strong-Connectivity Algorithm and Its Applications in Data Flow Analysis</a> - Sharir (1981), the two-pass algorithm usually credited to Kosaraju and Sharir.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0020-0190(00)00051-X">Path-Based Depth-First Search for Strong and Biconnected Components</a> - Gabow (2000), a variant with two stacks and no low-links.</li>',
]
page('tarjan-scc/index.html', "Tarjan's Strongly Connected Components", body, 'cores/tarjan-scc.js', demo_js, demo_html, 'sccRun();', further)
