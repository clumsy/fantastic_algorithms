import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Computers are joined by cables into a tree, and all day long someone
unplugs one cable and plugs in another. In between, people ask: are
these two machines connected, and what is the slowest cable between
them? Walking the path for every question could take a hundred thousand
steps. Link-cut trees need a few dozen.</p>
<p>They maintain a forest under two updates: <em>link</em> joins two
trees with an edge and <em>cut</em> removes one. Between updates they answer whether two
vertices are connected and aggregate a value along the path between
them, such as a sum or a minimum. Each operation costs $O(\log n)$
amortised. They bring the blocking-flow step of Dinic's maximum-flow algorithm
down to $O(m \log n)$ and appear in many dynamic-graph algorithms. I'm fond of
them because they reduce a hard problem on trees to splay trees on
paths, plus one pointer.</p>

<h3 id="preferred-paths">Preferred Paths</h3>
<p>Root each tree and let every vertex choose at most one
<em>preferred</em> child: the one through which it was last accessed.
Following preferred children splits the tree into vertex-disjoint
paths. Here the last access was to $8$, so the path from the root to
$8$ (red) is preferred all the way down:</p>
<img src="img/paths.svg" alt="a tree of 10 vertices split into preferred paths" style="display: block; width: 30%; margin: 2em auto;"/>
<p>The other preferred paths are $3, 6, 10$ (blue), $5, 9$ (green) and
$7$ on its own. Each path is stored as a splay tree keyed by depth, so
the top of the path is its leftmost node. The splay tree of each path
except the root's keeps a <em>path-parent</em> pointer to the vertex
above the path's top (the dashed edges): $3$'s path points to $1$,
$5$'s to $2$ and $7$'s to $3$.</p>

<h3 id="access">Access</h3>
<p>Every operation starts with <em>access(v)</em>, which makes the
path from the root to $v$ preferred and puts $v$ at the root of that
path's splay tree. Picture a railway in which every vertex is a junction
and its switch points to one child. Access sets the switches so that a
single line runs from the root to $v$.</p>
<p>It works from the bottom up. Splay $v$ within its path and drop everything below
$v$ (its right subtree) into a separate path. Then follow the
path-parent pointer to $w$, splay $w$, and replace $w$'s right subtree
with $v$'s path. Repeat until reaching the root's path. An amortised
argument like the splay tree's own bounds the total number of path
switches by $O(\log n)$ per access.</p>
<p>After access, the splay tree rooted at $v$ holds exactly the path
from the root to $v$, so a subtree sum stored in each splay node gives
the path sum directly.</p>

<h3 id="link-cut-evert">Link, Cut and Evert</h3>
<p>To answer about an arbitrary path $u$ to $v$, first make $u$ the
root of its tree (<em>evert</em>): access $u$ and reverse its splay
tree, so the path from the old root to $u$ now reads from $u$ down.
The reversal is a lazy flag pushed down during later splays. Then
access $v$; the splay tree of $v$ is the path $u$ to $v$.</p>
<ul>
<li><b>link(u, v)</b>: evert $u$ and set its path-parent to $v$.</li>
<li><b>cut(u, v)</b>: evert $u$, access $v$; if $u$ is $v$'s left child
with nothing to its right, $uv$ is an edge, so detach it.</li>
<li><b>connected(u, v)</b>: access each and walk to the leftmost node
of its splay tree, the root of the tree; compare.</li>
</ul>
<p>On a path of $100{,}000$ vertices, the demo's code does $100{,}000$
path-sum queries between random endpoints plus $50{,}000$ cut-and-relink
pairs in $0.4$ seconds in Node, about $1.3$ µs per operation, where
walking the path would cost up to $10^5$ steps per query.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>access(v) {
  let last = none
  for (w = v; w is not none; w = path_parent_or_parent(w)) {
    splay(w)                # within w's path
    w.right <- last         # w's lower part becomes its own path
    update(w)
    last <- w
  }
  splay(v)
}

evert(v)      { access(v); v.reversed ^= 1 }
link(u, v)    { evert(u); parent(u) <- v }
path_sum(u, v) { evert(u); access(v); return v.sum }
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below is the forest from the figure. Link and cut edges, or ask for
a path sum (every vertex holds its own number as its value). Colored
edges belong to the same preferred path, that is the same splay tree,
in the structure's current state; dashed edges are path-parent
pointers.</p>
'''
demo_js = ESC + r'''

const LC_N = 10, lcEdges = new Set();
let lc, lcMsg;
const lcKey = (u, v) => Math.min(u, v) + '-' + Math.max(u, v);
function lcReset() {
    lc = new LinkCut(LC_N + 1, Array.from({ length: LC_N + 1 }, (_, i) => i)); lcEdges.clear();
    [[1, 2], [2, 4], [4, 8], [1, 3], [3, 6], [3, 7], [2, 5], [5, 9], [6, 10]].forEach(([u, v]) => { lc.link(v, u); lcEdges.add(lcKey(u, v)); });
    lc.evert(1); lc.access(8); lcMsg = 'accessed 8 with the tree rooted at 1'; lcRender();
}
function lcRead() { const u = parseInt(document.getElementById('lcu').value, 10), v = parseInt(document.getElementById('lcv').value, 10); return (u >= 1 && u <= LC_N && v >= 1 && v <= LC_N) ? [u, v] : null; }
function lcAct(op) {
    const uv = lcRead(); if (!uv) { lcMsg = 'vertices are 1 to ' + LC_N; lcRender(); return; }
    const [u, v] = uv;
    if (op === 'link') { if (lc.link(u, v)) { lcEdges.add(lcKey(u, v)); lcMsg = 'linked ' + u + ' and ' + v; } else lcMsg = u + ' and ' + v + ' are already connected'; }
    else if (op === 'cut') { if (lc.cut(u, v)) { lcEdges.delete(lcKey(u, v)); lcMsg = 'cut ' + u + '-' + v; } else lcMsg = u + '-' + v + ' is not an edge'; }
    else if (op === 'conn') lcMsg = u + ' and ' + v + (lc.connected(u, v) ? ' are' : ' are not') + ' connected';
    else lcMsg = lc.connected(u, v) ? 'sum of values on the path ' + u + ' to ' + v + ': ' + lc.pathSum(u, v) : u + ' and ' + v + ' are not connected';
    lcRender();
}
function lcRender() {
    // group vertices by splay tree (preferred path) without touching the structure
    const group = v => { while (!lc.isRoot(v)) v = lc.par[v]; return v; };
    const adj = Array.from({ length: LC_N + 1 }, () => []);
    lcEdges.forEach(e => { const [u, v] = e.split('-').map(Number); adj[u].push(v); adj[v].push(u); });
    const pos = {}, seen = new Set(), levels = []; let col = 0;
    for (let s = 1; s <= LC_N; s++) {
        if (seen.has(s)) continue;
        const order = [[s, 0]]; seen.add(s);
        for (let i = 0; i < order.length; i++) { const [v, d] = order[i]; adj[v].sort((a, b) => a - b).forEach(w => { if (!seen.has(w)) { seen.add(w); order.push([w, d + 1]); } }); }
        const byDepth = {}; order.forEach(([v, d]) => (byDepth[d] = byDepth[d] || []).push(v));
        const width = Math.max(...Object.values(byDepth).map(a => a.length));
        Object.entries(byDepth).forEach(([d, vs]) => vs.forEach((v, i) => pos[v] = [col + (i + 0.5) * width / vs.length, +d]));
        col += width + 0.5;
    }
    const palette = ['red', 'blue', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'olive', 'navy'], colors = {};
    let nc = 0;
    const W = 660, dx = Math.min(60, (W - 20) / Math.max(1, col)), dy = 56, px = v => 10 + pos[v][0] * dx, py = v => 22 + pos[v][1] * dy;
    const H = Math.max(...Object.values(pos).map(p => p[1]));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (44 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    lcEdges.forEach(e => {
        const [u, v] = e.split('-').map(Number), gu = group(u), same = gu === group(v);
        if (same && !(gu in colors)) colors[gu] = palette[nc++ % palette.length];
        svg += '<line x1="' + px(u) + '" y1="' + py(u) + '" x2="' + px(v) + '" y2="' + py(v) + '" stroke="' + (same ? colors[gu] : 'gray') + '" stroke-width="' + (same ? 3 : 1) + '"' + (same ? '' : ' stroke-dasharray="4 3"') + '/>';
    });
    for (let v = 1; v <= LC_N; v++) svg += '<circle cx="' + px(v) + '" cy="' + py(v) + '" r="13" fill="white" stroke="black"/><text x="' + px(v) + '" y="' + (py(v) + 4) + '" text-anchor="middle" font-size="12">' + v + '</text>';
    document.getElementById('lc').innerHTML = svg + '</svg><p>' + escapeHtml(lcMsg) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>u <input type="number" id="lcu" value="9" min="1" max="10" style="width: 4em;" /></label>
  <label>v <input type="number" id="lcv" value="10" min="1" max="10" style="width: 4em;" /></label>
  <button onClick="lcAct('sum')">Path sum</button>
  <button onClick="lcAct('conn')">Connected?</button>
  <button onClick="lcAct('cut')">Cut</button>
  <button onClick="lcAct('link')">Link</button>
  <button onClick="lcReset()">Reset</button>
  <div id="lc"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0022-0000(83)90006-5">A Data Structure for Dynamic Trees</a> - Sleator and Tarjan (1983), the original paper, with the application to maximum flow.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3828.3835">Self-Adjusting Binary Search Trees</a> - Sleator and Tarjan (1985), which also shows how splaying simplifies dynamic trees, the version used here.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Link/cut_tree">Link/cut tree</a> - Wikipedia.</li>',
]
page('link-cut-tree/index.html', 'Link-Cut Trees', body, 'cores/link-cut-tree.js', demo_js, demo_html, 'lcReset();', further)
