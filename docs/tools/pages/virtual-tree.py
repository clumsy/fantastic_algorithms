import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to visit four friends in different towns. The map of the whole country has a hundred
thousand places on it. You sketch your own: the four towns, the junctions where the ways to them
part, and lines in between with the kilometres. It has at most seven points, and it tells you
everything you need for this trip.</p>
<p>This post describes the virtual tree, also called the auxiliary or compressed tree, of $k$ chosen vertices in a
large rooted tree: the chosen vertices together with the lowest common ancestors of every pair of them, joined by
edges that stand for the paths between them. It has at most $2k - 1$ vertices, whatever the size of the tree, and is
built in $O(k \log k)$ after preparing the tree once for <a href="../lowest-common-ancestor/index.html">Lowest Common
Ancestor</a> queries.</p>
<p>A problem that asks the same question about many small sets of vertices, such as "how many
edges connect these $k$ cities?" or "which roads must be cut to separate these from the capital?", can then run a
dynamic program on a tree of size $O(k)$ for each set instead of on the whole tree, so the total work is
proportional to the total size of the sets.</p>
<p>I like it because it throws away every vertex that cannot matter and keeps
the shape of everything that can.</p>

<h3 id="which-vertices">Which Vertices</h3>
<p>Every branching point of the paths between chosen vertices is the lowest common ancestor of two of them, and every
other vertex on those paths has exactly one way down towards the chosen ones, so it can be replaced by an edge of the
right length.</p>
<p>The pairs needed are few. Sort the chosen vertices by their entry time in a depth-first search,
$v_1, v_2, \dots, v_k$. Then every pairwise lowest common ancestor is already the ancestor of some neighbouring pair,
$\operatorname{lca}(v_i, v_{i+1})$: the subtrees of a depth-first order are contiguous, so if $\operatorname{lca}(v_i,
v_j)$ is the meeting point of a pair, some neighbours in between meet there too. That gives at most $k - 1$ new
vertices. Here the chosen vertices are $4, 7, 9, 12$, in that order, and their neighbours meet at $1$, $0$ and $2$:</p>
<img src="img/tree.svg" alt="left: a tree of 13 vertices rooted at 0, with 4, 7, 9 and 12 in blue and their lowest common ancestors 0, 1 and 2 in red; right: the virtual tree 0 with children 1 and 2, 1 with children 4 and 7, 2 with children 9 and 12, edges labelled with path lengths 1, 1, 1, 3, 1, 3" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="linking-with-a-stack">Linking with a Stack</h3>
<p>Sort all the vertices of the virtual tree by entry time and keep a stack of the current root path. Before pushing a
vertex $v$, pop every vertex that is not an ancestor of $v$, which an entry and exit time test answers in $O(1)$;
the top of the stack is then $v$'s nearest ancestor in the virtual tree, its parent, and the edge between them has
length $\operatorname{depth}(v) - \operatorname{depth}(\text{parent})$. Each vertex is pushed and popped once, so after
sorting and the $O(k)$ lowest-common-ancestor queries the linking is linear. In the example, $7$'s parent is $1$ at
distance $3$, through $3$ and $6$. The edge lengths add up to the size of the smallest subtree connecting the chosen
vertices, here $1 + 1 + 1 + 3 + 1 + 3 = 10$ edges.</p>
<p>The demo's code checked on $1{,}200$ random trees that the
vertices are exactly the chosen ones and their pairwise ancestors, that every parent and edge length is right, and that
the edge lengths add up to the subtree found by pruning leaves that were not chosen; $2{,}000$ sets of $50$ vertices
in a tree of $100{,}000$ took $85$ milliseconds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>virtual_tree(keys) {                          # entry times, depths and LCA prepared once
  sort keys by entry time
  V <- keys plus lca(keys[i], keys[i + 1]) for every neighbouring pair
  sort V by entry time, removing repeats
  S <- empty stack
  for v in V {
    while S is not empty and top(S) is not an ancestor of v: pop S
    if S is not empty: parent(v) <- top(S); length(v) <- depth(v) - depth(top(S))
    push v
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a random tree of $40$ vertices; click vertices to choose them, and their virtual tree is drawn in colour,
chosen vertices in blue and added ancestors in red.</p>
'''
demo_js = ESC + r'''

let vtT = null, vtE = null, vtPos = null, vtKeys = new Set();
function vtNew() {
    const n = 40; vtE = []; for (let v = 1; v < n; v++) vtE.push([Math.floor(Math.random() * v), v]);
    vtT = prepare(n, vtE); vtKeys = new Set();
    const kids = Array.from({ length: n }, () => []); for (const [u, v] of vtE) kids[u].push(v);
    vtPos = new Array(n); let x = 0;
    const place = v => { if (!kids[v].length) vtPos[v] = [x++, vtT.depth[v]]; else { kids[v].forEach(place); vtPos[v] = [(vtPos[kids[v][0]][0] + vtPos[kids[v][kids[v].length - 1]][0]) / 2, vtT.depth[v]]; } };
    place(0); vtPos = vtPos.map(([a, d]) => [14 + a * 552 / Math.max(1, x - 1), 16 + d * 268 / Math.max(1, Math.max(...vtT.depth))]);
    const leaves = [...Array(n).keys()].filter(v => !kids[v].length).sort(() => Math.random() - 0.5); leaves.slice(0, 4).forEach(v => vtKeys.add(v));
    vtDraw();
}
function vtDraw() {
    const V = vtKeys.size ? virtualTree(vtT, [...vtKeys]) : { vertices: [], parent: new Map() }, inV = new Set(V.vertices);
    let svg = '<svg viewBox="0 0 580 300" width="100%" style="max-width: 700px;" xmlns="http://www.w3.org/2000/svg">';
    for (const [u, v] of vtE) svg += '<line x1="' + vtPos[u][0].toFixed(1) + '" y1="' + vtPos[u][1].toFixed(1) + '" x2="' + vtPos[v][0].toFixed(1) + '" y2="' + vtPos[v][1].toFixed(1) + '" stroke="#dddddd"/>';
    for (const [v, [p]] of V.parent) svg += '<line x1="' + vtPos[p][0].toFixed(1) + '" y1="' + vtPos[p][1].toFixed(1) + '" x2="' + vtPos[v][0].toFixed(1) + '" y2="' + vtPos[v][1].toFixed(1) + '" stroke="black" stroke-width="2"/>';
    vtPos.forEach(([x, y], v) => { const c = vtKeys.has(v) ? 'blue' : inV.has(v) ? 'red' : '#999999'; svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="7" fill="' + (vtKeys.has(v) ? '#dde6ff' : inV.has(v) ? '#ffe5e5' : 'white') + '" stroke="' + c + '" data-v="' + v + '" style="cursor: pointer"/>'; });
    document.getElementById('vtfig').innerHTML = svg + '</svg>';
    document.getElementById('vtfig').querySelectorAll('circle').forEach(el => el.onclick = () => { const v = Number(el.getAttribute('data-v')); if (vtKeys.has(v)) vtKeys.delete(v); else vtKeys.add(v); vtDraw(); });
    document.getElementById('vtout').textContent = vtKeys.size + ' chosen, ' + (V.vertices.length - vtKeys.size) + (V.vertices.length - vtKeys.size === 1 ? ' ancestor added, ' : ' ancestors added, ') + V.vertices.length + ' vertices in the virtual tree; the chosen vertices are connected by ' + (vtKeys.size > 1 ? steinerSize(vtT, [...vtKeys]) : 0) + ' edges of the tree.';
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="vtNew()">New tree</button> <button onClick="vtKeys.clear(); vtDraw()">Clear</button></p>
  <div id="vtfig"></div>
  <p id="vtout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/graph/CompressTree.h">CompressTree.h</a> - KACTL, the same construction.</li>',
]
page('virtual-tree/index.html', 'Virtual Trees: A Tree Compressed to k Vertices', body, 'cores/virtual-tree.js', demo_js, demo_html, 'vtNew();', further)
