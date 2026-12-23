import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In a perfect maze there is exactly one route between any two places,
and no corner is walled off. On a grid of $14 \times 14$ cells there are
about $10^{88}$ such mazes. You can't list them. How do you pick one so
that each has exactly the same chance?</p>
<p>Such a maze is a spanning tree of a graph. Wilson's algorithm draws one
uniformly at random: every one of the graph's spanning trees,
of which there can be astronomically many, comes out with exactly the
same probability. It builds the tree from random walks with their loops
erased.</p>
<p>Its expected running time is the mean hitting time of the root:
how long a random walk from a random vertex takes to reach it, which is
often far less than the time a walk needs to visit every vertex.</p>
<p>Uniform spanning trees make unbiased mazes, give random samples for
estimating network reliability, and appear in statistical physics and
in graph sparsification. Depth-first search or a randomised Kruskal also
produce random trees, but they favour some trees over others; DFS mazes
have long winding corridors, Kruskal mazes many short dead ends. David
Wilson published the algorithm in 1996.</p>
<p>I like it because erasing loops
from a random walk sounds like a way to lose information, and yet it is
exactly what makes every tree equally likely.</p>

<h3 id="loop-erased-walks">Loop-Erased Walks</h3>
<p>Choose a root and make it the whole tree. Take any vertex not in the
tree and walk at random from it, each step to a uniformly random
neighbour, until the walk reaches a vertex of the tree. The walk may
cross itself many times; erase each loop as it closes, in the order they
close, and what is left is a simple path from the starting vertex to the
tree. Add that path to the tree. Repeat from another vertex not yet in
the tree until every vertex is in it.</p>
<p>Erasing loops needs no extra work. Keep, for each vertex, the
neighbour the walk most recently left it by, overwriting older exits.
When the walk reaches the tree, follow those exits from the starting
vertex: they trace the loop-erased path, because every loop was
overwritten by the later exit that left it.</p>
<p>Say the walk goes $a, b, c, b, d$, and $d$ is in the tree. It left $b$
twice, first for $c$ and then for $d$. Only the last exit is remembered,
so following the exits from $a$ gives $a, b, d$. The detour to $c$ is
gone.</p>
<img src="img/walk.svg" alt="left: a 7 by 7 grid with part of a tree in black, a dashed random walk from a vertex in the lower left that loops before reaching the tree, and the red loop-erased path that joins the tree; right: a 14 by 14 maze from a uniform spanning tree" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="why-every-tree-is-equally-likely">Why Every Tree Is Equally Likely</h3>
<p>Wilson's proof looks at the walk differently. Give every vertex an
infinite stack of random arrows, each pointing to a random neighbour.
The walk at a vertex follows the arrow on top of its stack and pops it.
The arrows on top of all the stacks always form a graph in which each
vertex but the root has one outgoing edge, and so either a tree or
something containing cycles. Popping a cycle never changes which cycles
can be popped later, whatever the order, so every run pops the same set
of cycles and ends with the same tree on top.</p>
<p>The cycles popped and the
tree left are independent, and for any fixed set of popped cycles each
tree is equally likely to be the one left, since the arrows under them
are uniformly random. So the tree is uniform.</p>
<p>The tests here check it directly: on random small graphs, every
spanning tree, enumerated by brute force and counted by Kirchhoff's
matrix-tree theorem, comes up equally often. The $4 \times 4$ grid has
$100{,}352$ spanning trees and the $14 \times 14$ maze above is one of
about $10^{88}$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>wilson(G, root) {
  in_tree[root] <- true
  for each vertex s {
    u <- s
    while not in_tree[u]: next[u] <- a random neighbour of u; u <- next[u]   # later exits overwrite earlier ones
    u <- s
    while not in_tree[u]: in_tree[u] <- true; u <- next[u]                     # the loop-erased path joins the tree
  }
  return next                                                                    # each vertex's parent towards the root
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through Wilson's algorithm on a grid. Each step adds one
loop-erased path (red) to the tree (black), rooted at the black dot; the
last step draws the finished tree as a maze. The note gives how many walk
steps each path took, loops included.</p>
'''
demo_js = ESC + r'''

const WI_CODE = ['the tree is the root alone', 'walk from a vertex not in the tree until it hits the tree', 'follow the last exits: the loop-erased path joins the tree', 'every vertex is in the tree: a uniform spanning tree'];
let wiPlayer = null, wiW = 20, wiH = 12;
function wiDraw(f) {
    const C = Math.floor(440 / wiW), X = v => 15 + (v % wiW) * C + C / 2, Y = v => 15 + Math.floor(v / wiW) * C + C / 2;
    let svg = '<svg viewBox="0 0 ' + (wiW * C + 30) + ' ' + (wiH * C + 30) + '" width="' + (wiW * C + 30) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the spanning tree so far">';
    if (f.maze) {
        svg += '<rect x="15" y="15" width="' + wiW * C + '" height="' + wiH * C + '" fill="none" stroke="black" stroke-width="2"/>';
        for (let v = 0; v < wiW * wiH; v++) {
            const x = v % wiW, y = Math.floor(v / wiW);
            if (x + 1 < wiW && f.parent[v] !== v + 1 && f.parent[v + 1] !== v) svg += '<line x1="' + (15 + (x + 1) * C) + '" y1="' + (15 + y * C) + '" x2="' + (15 + (x + 1) * C) + '" y2="' + (15 + (y + 1) * C) + '" stroke="black" stroke-width="1.5"/>';
            if (y + 1 < wiH && f.parent[v] !== v + wiW && f.parent[v + wiW] !== v) svg += '<line x1="' + (15 + x * C) + '" y1="' + (15 + (y + 1) * C) + '" x2="' + (15 + (x + 1) * C) + '" y2="' + (15 + (y + 1) * C) + '" stroke="black" stroke-width="1.5"/>';
        }
        return svg + '</svg>';
    }
    for (let v = 0; v < wiW * wiH; v++) svg += '<circle cx="' + X(v) + '" cy="' + Y(v) + '" r="1.5" fill="#999999"/>';
    f.edges.forEach(([a, b]) => svg += '<line x1="' + X(a) + '" y1="' + Y(a) + '" x2="' + X(b) + '" y2="' + Y(b) + '" stroke="black" stroke-width="2.5"/>');
    if (f.path) svg += '<polyline points="' + f.path.map(v => X(v) + ',' + Y(v)).join(' ') + '" fill="none" stroke="red" stroke-width="3"/><circle cx="' + X(f.path[0]) + '" cy="' + Y(f.path[0]) + '" r="4" fill="white" stroke="red" stroke-width="2"/>';
    svg += '<circle cx="' + X(f.root) + '" cy="' + Y(f.root) + '" r="4.5" fill="black"/>';
    return svg + '</svg>';
}
function wiRun() {
    [wiW, wiH] = document.getElementById('wis').value.split('x').map(Number);
    const adj = gridGraph(wiW, wiH), root = Math.floor(wiH / 2) * wiW + Math.floor(wiW / 2), edges = [], frames = [];
    let lastSteps = 0, count = 0;
    frames.push({ line: 0, edges: [], path: null, root, note: 'the tree is the root alone' });
    const res = wilson(adj, root, Math.random, path => {
        count++;
        frames.push({ line: 2, edges: edges.slice(), path, root, note: 'path ' + count + ': ' + (path.length - 1) + (path.length === 2 ? ' edge joins' : ' edges join') + ' the tree; ' + (edges.length + path.length - 1) + ' of ' + (wiW * wiH - 1) + ' tree edges so far' });
        for (let k = 0; k + 1 < path.length; k++) edges.push([path[k], path[k + 1]]);
    });
    frames.push({ line: 3, edges, path: null, root, note: count + ' loop-erased paths from ' + res.steps + ' walk steps; the tree has ' + edges.length + ' edges' });
    frames.push({ line: 3, maze: true, parent: res.parent, edges, root, note: 'the same tree as a maze: walls wherever the tree has no edge' });
    if (!wiPlayer) wiPlayer = new Player(document.getElementById('wiplayer'), { code: WI_CODE, frames: [], draw: wiDraw });
    wiPlayer.load(frames);
    wiPlayer.go(1e9);
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <label>grid <select id="wis" onchange="wiRun()"><option value="8x6">8 x 6</option><option value="20x12" selected>20 x 12</option><option value="40x24">40 x 24</option></select></label>
  <button onClick="wiRun()">New tree</button>
  <div id="wiplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/237814.237880">Generating Random Spanning Trees More Quickly than the Cover Time</a> - Wilson (1996).</li>',
 '<li><a href="../union-find/index.html">Union-Find</a> - what a randomised Kruskal maze, the biased alternative, is built with.</li>',
]
page('wilson/index.html', "Wilson's Algorithm", body, 'cores/wilson.js', demo_js, demo_html, 'wiRun();', further)
