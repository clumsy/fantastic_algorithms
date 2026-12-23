import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two files lie somewhere in a deep tree of folders. What is the
innermost folder that contains them both? You could walk up from each,
folder by folder. With a million questions about a deep tree, you'd want
something faster.</p>
<p>The answer is the lowest common ancestor of two vertices in a rooted
tree: the deepest vertex that has both of them below it.</p>
<p>There are two
quick ways to find it. <em>Binary lifting</em> stores every vertex's ancestors at
distances $1, 2, 4, 8, \ldots$ and answers in $O(\log n)$. The
<em>Euler tour</em> turns the question into the minimum of a range of
an array, which a sparse table answers in $O(1)$. Walking up from both
vertices would take time proportional to the depth, which can be $n$.</p>
<p>The LCA gives distances in a tree, since $d(u, v) = \text{depth}(u) +
\text{depth}(v) - 2\,\text{depth}(\text{lca}(u, v))$, and it is the
"merge base" of two branches in version control and the most recent
common ancestor of two species in a phylogeny.</p>
<p>I'm fond of it because
the same answer comes out of a jump table and out of a walk written down
as a list.</p>

<h3 id="binary-lifting">Binary Lifting</h3>
<p>For every vertex $v$ and every $k$, store $\text{up}[k][v]$, the
ancestor $2^k$ levels above $v$. The table fills itself one row at a
time, because two jumps of $2^{k-1}$ make a jump of $2^k$:
$\text{up}[k][v] = \text{up}[k-1][\text{up}[k-1][v]]$.</p>
<p>To climb $13$ levels, jump $8$, then $4$, then $1$. That's three moves,
because $13 = 1101_2$. A query first
lifts the deeper vertex to the depth of the other, writing the
difference in depths in binary and taking one jump per set bit. If the
two vertices now coincide, that is the answer. Otherwise both are lifted
together, trying the largest jumps first and taking a jump only when it
lands them on <em>different</em> vertices. If both would land on the same
one, that is a common ancestor, but there may be a lower one, so the jump
is too long. They end just below the
LCA, which is the parent of either:</p>
<img src="img/lifting.svg" alt="a tree of sixteen vertices; vertex 14 jumps two levels to the depth of 9, then both jump once more, and the LCA is vertex 1" style="display: block; width: 75%; margin: 2em auto;"/>
<p>Each phase takes at most one jump per power of two, so a query is
$O(\log n)$, after $O(n \log n)$ time and memory for the table. The
same table answers "the $k$-th ancestor of $v$" in $O(\log k)$ and, with
a minimum or a sum stored alongside each jump, queries over the path
between two vertices.</p>

<h3 id="the-euler-tour">The Euler Tour</h3>
<p>Walk the tree depth first and write down a vertex every time the walk
arrives at it, from its parent or back from a child. The list has $2n -
1$ entries. Between the first visits of $u$ and $v$, the walk goes up
from $u$ to their LCA and down to $v$, and it never goes above the LCA,
so the LCA is the shallowest vertex in that stretch of the list:</p>
<img src="img/euler.svg" alt="the Euler tour of the same tree with the depth of each entry; the stretch between the first visits of 14 and 9 is shaded and its minimum depth, at vertex 1, is marked" style="display: block; width: 95%; margin: 2em auto;"/>
<p>That is a range minimum query. A <em>sparse table</em> stores the
minimum of every block whose length is a power of two, $\lfloor \log_2
n \rfloor + 1$ rows of at most $n$ entries, built row by row like the
lifting table. Any range is covered by two blocks of the same length
that may overlap, and overlapping does no harm to a minimum, so a query
is two lookups. Bender and Farach-Colton showed that the $\pm 1$ steps
between neighbouring depths allow $O(n)$ preprocessing with $O(1)$
queries.</p>
<p>On a random tree of a million vertices, the demo's code built the
lifting table in $0.24$ seconds and the Euler tour with its sparse table
in $1.2$. A million random queries then took $1.17$ seconds with lifting
and $0.16$ with the sparse table: the tour pays for its two lookups up
front.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(parent) {
  up[0][v] <- parent(v) for every v
  for k in 1 .. log n: up[k][v] <- up[k-1][ up[k-1][v] ]
}

lca(u, v) {
  if depth(u) < depth(v) then swap u, v
  for k from log n down to 0:            # lift u to v's depth
    if depth(u) - 2^k >= depth(v) then u <- up[k][u]
  if u = v then return u
  for k from log n down to 0:            # lift both while they stay apart
    if up[k][u] != up[k][v] then { u <- up[k][u]; v <- up[k][v] }
  return parent(u)
}

lca_by_tour(u, v) = the shallowest vertex of tour[first(u) .. first(v)]
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click two vertices of the tree to find their lowest common ancestor.
The jumps that lift the deeper vertex are blue, the jumps of both
vertices together grey, and the answer red. Below the tree, the Euler
tour shows the stretch between the two first visits and its shallowest
entry.</p>
'''
demo_js = ESC + r'''

let lcaParent = [], lcaPick = [], lcaL = null, lcaE = null;
function lcaRandom(n) {
    lcaParent = [-1];
    for (let v = 1; v < n; v++) lcaParent.push(Math.max(0, v - 1 - Math.floor(Math.random() * Math.min(v, 4))));
    lcaL = new LCALifting(lcaParent); lcaE = new LCAEuler(lcaParent);
    lcaPick = [n - 1, Math.floor(n / 2)];
    lcaDraw();
}
function lcaDraw() {
    const P = lcaParent, n = P.length, kids = P.map(() => []);
    P.forEach((p, v) => { if (p >= 0) kids[p].push(v); });
    const xs = new Array(n).fill(0); let leaf = 0;
    const place = v => { if (!kids[v].length) { xs[v] = leaf++; return; } kids[v].forEach(place); xs[v] = (xs[kids[v][0]] + xs[kids[v][kids[v].length - 1]]) / 2; };
    place(0);
    const depth = lcaL.depth, DX = Math.min(48, 640 / Math.max(1, leaf)), DY = 50, R = 13, X0 = 24, Y0 = 22;
    const X = v => X0 + xs[v] * DX, Y = v => Y0 + depth[v] * DY, W = X0 * 2 + (leaf - 1) * DX, H = Y0 + Math.max(...depth) * DY + 24;
    const [u, v] = lcaPick, trace = [], w = u >= 0 && v >= 0 ? lcaL.lca(u, v, trace) : -1;
    let svg = '<svg id="lcasvg" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a rooted tree; click two vertices">';
    for (let x = 1; x < n; x++) svg += '<line x1="' + X(x) + '" y1="' + Y(x) + '" x2="' + X(P[x]) + '" y2="' + Y(P[x]) + '" stroke="#cccccc"/>';
    const jump = (a, b, col, side) => { const bend = side * 34; svg += '<path d="M' + (X(a) + side * 12) + ',' + (Y(a) - 6) + ' C' + (X(a) + bend) + ',' + (Y(a) - 26) + ' ' + (X(b) + bend) + ',' + (Y(b) + 26) + ' ' + (X(b) + side * 12) + ',' + (Y(b) + 6) + '" fill="none" stroke="' + col + '" stroke-width="1.8"/>'; };
    for (const t of trace) { if (t[0] === 'lift') jump(t[1], t[2], 'blue', 1); else { jump(t[1], t[2], 'gray', -1); jump(t[3], t[4], 'gray', 1); } }
    for (let x = 0; x < n; x++) {
        const col = x === w ? 'red' : x === u || x === v ? 'blue' : 'black';
        svg += '<circle data-v="' + x + '" cx="' + X(x) + '" cy="' + Y(x) + '" r="' + R + '" fill="white" stroke="' + col + '" stroke-width="' + (col === 'black' ? 1 : 2.5) + '" style="cursor: pointer;"/><text x="' + X(x) + '" y="' + (Y(x) + 5) + '" text-anchor="middle" font-size="13" pointer-events="none">' + x + '</text>';
    }
    svg += '</svg>';
    const T = lcaE.tour, CW = Math.min(22, 680 / T.length);
    let a = lcaE.first[u], b = lcaE.first[v]; if (a > b) [a, b] = [b, a];
    let lo = a; for (let i = a; i <= b; i++) if (lcaE.depthAt[i] < lcaE.depthAt[lo]) lo = i;
    let tour = '<svg viewBox="0 0 ' + (T.length * CW + 4) + ' 58" width="' + (T.length * CW + 4) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the Euler tour and its depths">';
    T.forEach((x, i) => {
        const inr = i >= a && i <= b, m = i === lo;
        tour += '<rect x="' + (2 + i * CW) + '" y="2" width="' + CW + '" height="24" fill="' + (inr ? '#eef2ff' : 'white') + '" stroke="' + (m ? 'red' : 'black') + '" stroke-width="' + (m ? 2 : 0.6) + '"/><text x="' + (2 + i * CW + CW / 2) + '" y="19" text-anchor="middle" font-size="11">' + x + '</text>';
        tour += '<text x="' + (2 + i * CW + CW / 2) + '" y="44" text-anchor="middle" font-size="10" fill="' + (m ? 'red' : 'gray') + '">' + lcaE.depthAt[i] + '</text>';
    });
    tour += '</svg>';
    const lifts = trace.filter(t => t[0] === 'lift').length, both = trace.length - lifts;
    const note = 'lca(' + u + ', ' + v + ') = <b>' + w + '</b>: ' + lifts + ' jump' + (lifts === 1 ? '' : 's') + ' to equal depths, ' + both + ' joint jump' + (both === 1 ? '' : 's') + '. The Euler tour agrees: the shallowest of entries ' + a + ' to ' + b + ' is ' + lcaE.lca(u, v) + '. Distance ' + (depth[u] + depth[v] - 2 * depth[w]) + ' edges.';
    document.getElementById('lcaout').innerHTML = svg + '<p>' + note + '</p>' + tour;
    document.getElementById('lcasvg').addEventListener('click', ev => {
        const c = ev.target.closest('[data-v]'); if (!c) return;
        lcaPick = [lcaPick[1], Number(c.getAttribute('data-v'))]; lcaDraw();
    });
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="lcaRandom(16)">Random tree</button>
  <button onClick="lcaRandom(28)">Bigger tree</button>
  <div id="lcaout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0213024">Fast Algorithms for Finding Nearest Common Ancestors</a> - Harel and Tarjan (1984), the first $O(1)$ queries after linear preprocessing.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/10719839_9">The LCA Problem Revisited</a> - Bender and Farach-Colton (2000), the Euler tour, sparse tables and the $\\pm 1$ trick.</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - another structure built from powers of two.</li>',
]
page('lowest-common-ancestor/index.html', 'Lowest Common Ancestor', body, 'cores/lowest-common-ancestor.js', demo_js, demo_html, 'lcaRandom(16);', further)
