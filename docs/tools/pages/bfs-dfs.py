import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are looking for the exit of a maze. With a crowd of helpers you would
send one down every passage at once, and the first to get out has found the
shortest way. Alone you would follow one passage to its end, come back, and
try the next, marking the walls with chalk. These are the two ways to search
anything.</p>
<p>This post describes the two ways to visit every vertex of a graph
that the graph posts on this site build on. Breadth-first search (BFS)
visits vertices in order of their distance in edges from a start, and so
finds shortest paths when every edge counts the same. Depth-first search
(DFS) goes as deep as it can before backing up, and the times at which
it enters and leaves each vertex reveal cycles, a topological order and
the components that Tarjan's algorithm finds. Both take $O(V + E)$ time.</p>
<p>Depth-first search is older than computers: Charles Trémaux described it
in the 19th century as a way out of a maze, marking passages with chalk.
Edward Moore published BFS for shortest paths through mazes in 1959, and
C. Y. Lee used it in 1961 to route wires on circuit boards. Robert
Tarjan's 1972 paper showed how much more a depth-first search can
compute.</p>
<p>I like how small the difference between them is: the same loop
with a queue or with a stack.</p>

<h3 id="breadth-first-search">Breadth-First Search</h3>
<p>Put the start $s$ in a queue with distance $0$. Repeatedly take the
vertex $u$ at the front, and for each neighbour $v$ not seen before, set
$\text{dist}(v) = \text{dist}(u) + 1$, remember $u$ as its parent and add
$v$ at the back. The queue always holds vertices of at most two
consecutive distances, smaller ones in front, so vertices leave it in
order of distance, and the first time $v$ is seen is along a path with
the fewest edges.</p>
<p>The parents form a tree of shortest paths. Here the
small numbers are distances from $s$, solid edges are the BFS tree and
dashed edges are the rest:</p>
<img src="img/bfs.svg" alt="a graph of 9 vertices laid out in columns by BFS distance from s: s at 0; a and b at 1; c and d at 2; e and f at 3; g at 4; h at 5. Tree edges are solid, other edges dashed and gray" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Every edge joins two vertices whose distances differ by at most one,
so the dashed edges stay within a column or join neighbouring columns.
This structure is what other algorithms use.
<a href="../shortest-cycle/index.html">Shortest Cycle</a> is found
from the dashed edges of a BFS from every vertex.
<a href="../zero-one-bfs/index.html">0-1 BFS</a> keeps the queue sorted
by distance when some edges are free. <a href="../dinic/index.html">Dinic's Maximum Flow</a> and <a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a>
use the BFS layers to send flow or grow matchings only along shortest
paths. <a href="../aho-corasick/index.html">Aho-Corasick</a> builds its
failure links in breadth-first order, so a shorter string's link is
always ready. <a href="../retrograde-analysis/index.html">Retrograde Analysis</a> runs a BFS backwards from the finished positions of a game.
A graph is bipartite exactly when no edge joins two vertices of the same
distance from the start in any of its components.</p>

<h3 id="depth-first-search">Depth-First Search</h3>
<p>Depth-first search keeps a stack of the vertices it is inside. From
the top vertex $u$ it takes the next edge it has not looked at; if that
edge leads to an undiscovered vertex $v$, it pushes $v$ and continues
from there, and when $u$ has no edges left it pops $u$. A counter gives
each vertex a <em>discovery time</em> when it is pushed and a <em>finish
time</em> when it is popped.</p>
<p>The intervals $[\text{disc}(u),
\text{fin}(u)]$ nest like parentheses: two of them are either disjoint
or one contains the other, and $v$ is a descendant of $u$ in the DFS
tree exactly when $u$'s interval contains $v$'s. Here a search from $a$,
then from $e$, labels each vertex discovery/finish:</p>
<img src="img/dfs.svg" alt="a directed graph after a depth-first search, each vertex labelled discovery/finish: a 0/7, b 1/6, c 2/3, d 4/5, e 8/11, f 9/10. Tree edges a to b, b to c, b to d, e to f; back edges c to a and f to e; a forward edge a to d; cross edges d to c and e to d" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="edge-types">Edge Types</h3>
<p>When the search looks at an edge $u \to v$, the state of $v$ says what
kind of edge it is:</p>
<ul>
<li>A <em>tree</em> edge leads to an undiscovered $v$, which the search
then enters.</li>
<li>A <em>back</em> edge leads to a $v$ still on the stack: an ancestor of
$u$, so the tree path from $v$ to $u$ and this edge form a cycle.</li>
<li>A <em>forward</em> edge leads to a finished descendant of $u$, such
as $a \to d$ above.</li>
<li>A <em>cross</em> edge leads to a finished vertex that is not a
descendant, discovered before $u$, such as $d \to c$ and $e \to d$.</li>
</ul>
<p>A directed graph has a cycle exactly when its search finds a back
edge. Without one, every edge $u \to v$ has $\text{fin}(u) &gt;
\text{fin}(v)$, so listing vertices by decreasing finish time is a
topological order. In an undirected graph each edge is seen first from
one end, and only tree and back edges occur. <a href="../tarjan-scc/index.html">Tarjan's Strongly Connected Components</a> finds strongly connected components by tracking how far
back edges reach. <a href="../lowest-common-ancestor/index.html">Lowest Common Ancestor</a> turns the order a DFS walks a tree into an
array of ranges.</p>
<p>Recursion is the natural way to write a DFS, but a path of a million
vertices overflows the call stack of most languages. The code here
keeps an explicit stack of (vertex, next edge) pairs, which gives exactly
the order and times of the recursive version. A common shortcut pushes
all of a vertex's neighbours onto a plain stack at once. That still
visits every reachable vertex, but if it marks vertices when they are
pushed the order is no longer depth-first, and in either form there is
no moment when a vertex finishes, so there are no finish times or edge
types.</p>
<p>The demo's code matched Floyd-Warshall distances for BFS, and the
recursive DFS's times and edge types for the iterative one, on $1{,}500$
random directed and undirected graphs with loops and parallel edges.
The tests also checked the parenthesis property, every edge type,
cycles against Kahn's algorithm, topological orders and components
against union-find. A path of a million vertices is searched both ways
without running out of stack.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bfs(s) {
  dist(s) <- 0; queue <- [s]
  while queue not empty {
    u <- pop front of queue
    for each edge u - v: if dist(v) unset {
      dist(v) <- dist(u) + 1; parent(v) <- u; push v at back
    }
  }
}
dfs(u) {                          # run from each undiscovered vertex
  disc(u) <- time++               # on the stack from now
  for each edge u -> v {
    if v undiscovered: tree edge; dfs(v)
    else if v unfinished: back edge (a cycle)
    else if disc(v) > disc(u): forward edge
    else: cross edge
  }
  fin(u) <- time++                # reverse finish order = topological order
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges, choose directed or undirected and a
start, and step through either search. In BFS the red vertex is the one
being expanded, blue ones are in the queue and black edges form the
tree. In DFS blue vertices are on the stack, gray ones are finished and
edges take the colours of the figure.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

let bdG = null, bdTr = [], bdK = 0, bdMode = 'bfs';
function bdLoad() {
    const { names, E } = gdParse(document.getElementById('bdedges').value, false), dir = document.getElementById('bddir').checked;
    const s = names.indexOf(document.getElementById('bds').value.trim());
    bdG = { names, E, dir, s: s < 0 ? 0 : s, adj: buildAdj(names.length, E.map(([u, v]) => [u, v]), dir) };
    return names.length > 0;
}
function bdRun(mode) {
    if (!bdLoad()) { document.getElementById('bdout').textContent = 'Enter some edges.'; return; }
    bdMode = mode; bdTr = [];
    if (mode === 'bfs') bfs(bdG.names.length, bdG.adj, bdG.s, bdTr);
    else {   // start the search from the chosen vertex, then the rest in order
        const n = bdG.names.length, perm = [bdG.s].concat([...Array(n).keys()].filter(v => v !== bdG.s)), inv = [];
        perm.forEach((v, i) => inv[v] = i);
        const adj = perm.map(v => bdG.adj[v].map(([w, id]) => [inv[w], id])), tr = [];
        dfs(n, adj, bdG.dir, tr);
        bdTr = tr.map(e => Object.assign({}, e, { u: perm[e.u], v: e.v === undefined ? undefined : perm[e.v], from: e.from === undefined ? undefined : perm[e.from] }));
    }
    bdK = 0; bdDraw();
}
function bdStep(d) { if (!bdTr.length) return; bdK = Math.max(0, Math.min(bdTr.length - 1, bdK + d)); bdDraw(); }
function bdEnd() { if (!bdTr.length) return; bdK = bdTr.length - 1; bdDraw(); }
function bdDraw() {
    const { names, E, dir } = bdG, n = names.length, nm = v => escapeHtml(names[v]);
    let html, msg;
    if (bdMode === 'bfs') {
        const st = bdTr[bdK], q = new Set(st.queue), tree = new Set();
        st.parent.forEach((p, v) => { if (p >= 0) tree.add(bdG.adj[p].find(([w]) => w === v)[1]); });
        html = gdDraw(names, E, { directed: dir, edgeColor: i => tree.has(i) ? 'black' : 'gray', edgeDash: i => !tree.has(i),
            nodeStroke: v => v === st.u ? 'red' : q.has(v) ? 'blue' : 'black', nodeFill: v => st.dist[v] < 0 ? 'white' : '#e8eeff' });
        const seen = st.dist.map((d, v) => d >= 0 ? nm(v) + ' ' + d : null).filter(Boolean);
        msg = 'Step ' + (bdK + 1) + ' of ' + bdTr.length + ': expand <b>' + nm(st.u) + '</b> at distance ' + st.dist[st.u] + '. Queue: ' + (st.queue.length ? st.queue.map(nm).join(' ') : 'empty') +
            '.<br/>Distances: ' + seen.join(', ') + (bdK === bdTr.length - 1 && seen.length < n ? '; unreachable: ' + names.map((_, v) => v).filter(v => st.dist[v] < 0).map(nm).join(' ') : '') + '.';
    } else {
        const disc = [], fin = [], type = [], stack = [];
        for (let k = 0; k <= bdK; k++) {
            const e = bdTr[k];
            if (e.ev === 'discover') { disc[e.u] = e.time; stack.push(e.u); if (e.id !== undefined) type[e.id] = 'tree'; }
            else if (e.ev === 'finish') { fin[e.u] = e.time; stack.pop(); }
            else type[e.id] = e.type;
        }
        const col = { tree: 'black', back: 'red', forward: 'blue', cross: 'gray' }, e = bdTr[bdK], top = stack[stack.length - 1];
        html = gdDraw(names, E, { directed: dir, edgeColor: i => type[i] ? col[type[i]] : '#cccccc', edgeDash: i => type[i] === 'cross',
            edgeLabel: i => type[i] && type[i] !== 'tree' ? type[i] : '',
            nodeStroke: v => v === top ? 'red' : 'black', nodeFill: v => fin[v] !== undefined ? '#dddddd' : disc[v] !== undefined ? '#e8eeff' : 'white' });
        const what = e.ev === 'discover' ? 'discover <b>' + nm(e.u) + '</b> at time ' + e.time + (e.from !== undefined ? ' from ' + nm(e.from) : ', a new root')
            : e.ev === 'finish' ? 'finish <b>' + nm(e.u) + '</b> at time ' + e.time
            : nm(e.u) + (dir ? ' → ' : ' – ') + nm(e.v) + ' is a <b>' + e.type + '</b> edge' + (e.type === 'back' ? ', closing a cycle' : '');
        msg = 'Step ' + (bdK + 1) + ' of ' + bdTr.length + ': ' + what + '. Stack: ' + (stack.length ? stack.map(nm).join(' ') : 'empty') + '.<br/>Times: ' +
            names.map((_, v) => v).filter(v => disc[v] !== undefined).sort((a, b) => disc[a] - disc[b]).map(v => nm(v) + ' ' + disc[v] + '/' + (fin[v] !== undefined ? fin[v] : '–')).join(', ') + '.';
        if (bdK === bdTr.length - 1) {
            const cyc = type.some(t => t === 'back');
            const order = names.map((_, v) => v).sort((a, b) => fin[b] - fin[a]);
            msg += '<br/>' + (cyc ? 'A back edge means the graph has a cycle.' : dir ? 'No back edge, so no cycle: by decreasing finish time, a topological order is ' + order.map(nm).join(' ') + '.' : 'No back edge: the graph is a forest.');
        }
    }
    document.getElementById('bdout').innerHTML = html + '<p>' + msg + '</p>';
}
function bdExample(edges, dir, s) { document.getElementById('bdedges').value = edges; document.getElementById('bddir').checked = dir; document.getElementById('bds').value = s; bdRun(dir ? 'dfs' : 'bfs'); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="bdedges" rows="3" cols="60">s a, s b, a c, b c, b d, c e, d e, d f, e g, f g, g h, a b</textarea><br/>
  <label><input type="checkbox" id="bddir"/> directed</label>
  <label>start <input id="bds" size="4" value="s"/></label>
  <button onClick="bdRun('bfs')">BFS</button>
  <button onClick="bdRun('dfs')">DFS</button>
  <button onClick="bdStep(-1)">&larr;</button>
  <button onClick="bdStep(1)">&rarr;</button>
  <button onClick="bdEnd()">End</button>
  <button onClick="bdExample('a b, a d, b c, b d, c a, d c, e d, e f, f e', true, 'a')">The DFS figure</button>
  <button onClick="bdExample('shirt tie, tie jacket, trousers shoes, trousers belt, belt jacket, socks shoes, shirt belt', true, 'shirt')">Getting dressed</button>
  <div id="bdout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0201010">Depth-First Search and Linear Graph Algorithms</a> - Tarjan (1972), edge types, low-links and strongly connected components.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TEC.1961.5219222">An Algorithm for Path Connections and Its Applications</a> - Lee (1961), breadth-first search for routing wires.</li>',
 '<li>The Shortest Path Through a Maze - Moore (1959), Proceedings of an International Symposium on the Theory of Switching, Harvard University Press.</li>',
 '<li>Introduction to Algorithms - Cormen, Leiserson, Rivest and Stein (fourth edition 2022), chapter 20, with the parenthesis theorem and edge classification.</li>',
]
page('bfs-dfs/index.html', 'Breadth-First and Depth-First Search', body, 'cores/bfs-dfs.js', demo_js, demo_html, "bdRun('bfs');", further)
