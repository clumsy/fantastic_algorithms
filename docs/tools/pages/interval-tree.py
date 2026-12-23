import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>The calendar of a large company holds a hundred thousand meetings.
Which of them are running right now? Perhaps ten. Looking at all hundred
thousand to find those ten seems a waste, and it is.</p>
<p>The centered interval tree stores $n$
intervals so that all those containing a given point can be listed in
$O(\log n + k)$ time, where $k$ is the number listed. Checking every
interval takes $O(n)$ per question, however few contain the point. Which
genes overlap a position on a
chromosome, which windows of a screen lie under the cursor: these are
<em>stabbing queries</em>. Edelsbrunner described the structure in 1980.
I'm fond of it because an interval that a node cannot pass to either
side stays at that node, and that is exactly what makes the search
fast.</p>

<h3 id="centres">Centres</h3>
<p>Pick a centre point, the median of all the endpoints. Each interval
lies entirely to the left of the centre, entirely to the right, or
contains it. The ones that contain it stay at the root; the others go to
a left and a right subtree, built the same way. Because the centre is
the median endpoint, each subtree gets at most half of the endpoints, so
the tree has depth $O(\log n)$, and each interval is stored once.</p>
<img src="img/stab.svg" alt="ten intervals on a line with the centres of five tree nodes as dashed lines; a red query line at 6.5 crosses two intervals" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="stabbing">Stabbing</h3>
<p>To find the intervals that contain $x$, start at the root. If $x$
lies left of the centre, an interval stored here contains $x$ exactly
when it starts at or before $x$, since it reaches past the centre
anyway. So each node keeps its intervals sorted by their left ends, and
the scan stops at the first one that starts after $x$.</p>
<p>Say the centre is $10$ and the node holds $[2, 12]$, $[5, 15]$,
$[8, 11]$ and $[9, 20]$. The query is $x = 6$. The first starts at $2$:
report it. The second starts at $5$: report it. The third starts at $8$,
too late, and so does everything after it. The right ends were never
looked at, because all four intervals reach $10$.</p>
<p>Then continue
into the left subtree; the right subtree holds only intervals that
start after the centre, and none of them can contain $x$. The case
$x$ right of the centre is the mirror image, with the intervals sorted
by their right ends. If $x$ is the centre, every interval here contains
it and the search is over.</p>
<p>Every interval read in a scan is reported, except the one that stops
the scan, so a node costs $O(1)$ plus its answers, and the query costs
$O(\log n + k)$. On $100{,}000$ random intervals the demo's code built a
tree of depth $15$ and visited $13.3$ nodes per query. To add and
remove intervals, the usual alternative is a balanced search tree on the
left ends in which every node also stores the largest right end below
it.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(I) {
  if I is empty then return none
  c <- the median of all endpoints of I
  node <- { centre: c,
            here: the intervals containing c, sorted by left end and by right end,
            left: build(intervals ending before c),
            right: build(intervals starting after c) }
}

stab(node, x) {
  while node is not none {
    if x < centre: report intervals by left end while left <= x;  node <- left
    if x > centre: report intervals by right end while right >= x; node <- right
    if x = centre: report every interval here; stop
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the slider to stab the random intervals. The nodes the query
visits are blue, and the intervals reported are red.</p>
'''
demo_js = ESC + r'''

let itIv = [], itT = null;
function itRandom(n) {
    itIv = Array.from({ length: n }, (_, i) => { const a = Math.floor(Math.random() * 90), b = Math.min(100, a + 2 + Math.floor(Math.random() * 25)); return [a, b, i]; });
    itT = intervalTree(itIv);
    itDraw();
}
function itDraw() {
    const x = Number(document.getElementById('itx').value), S = 6.4, X0 = 10, ROW = 9, W = X0 * 2 + 100 * S, H = 24 + itIv.length * ROW + 14;
    const visited = new Set(); let t = itT;
    while (t) { visited.add(t); t = x < t.center ? t.left : x > t.center ? t.right : null; }
    const st = { nodes: 0 }, hits = new Set(stab(itT, x, [], st).map(iv => iv[2]));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the intervals, the visited centres and the query">';
    const nodes = []; const walk = t => { if (t) { nodes.push(t); walk(t.left); walk(t.right); } }; walk(itT);
    nodes.forEach(t => svg += '<line x1="' + (X0 + t.center * S) + '" y1="14" x2="' + (X0 + t.center * S) + '" y2="' + (H - 10) + '" stroke="' + (visited.has(t) ? 'blue' : '#cccccc') + '" stroke-dasharray="3,3" stroke-width="' + (visited.has(t) ? 1.5 : 1) + '"/>');
    itIv.slice().sort((p, q) => p[0] - q[0]).forEach((iv, i) => { const y = 24 + i * ROW, h = hits.has(iv[2]); svg += '<line x1="' + (X0 + iv[0] * S) + '" y1="' + y + '" x2="' + (X0 + iv[1] * S) + '" y2="' + y + '" stroke="' + (h ? 'red' : 'black') + '" stroke-width="' + (h ? 4 : 2) + '"/>'; });
    svg += '<line x1="' + (X0 + x * S) + '" y1="6" x2="' + (X0 + x * S) + '" y2="' + H + '" stroke="red" stroke-width="2"/>';
    document.getElementById('itout').innerHTML = svg + '</svg><p>x = ' + x + ': ' + hits.size + ' of ' + itIv.length + ' intervals contain it, found by visiting ' + st.nodes + ' of ' + nodes.length + ' nodes (tree depth ' + treeDepth(itT) + ').</p>';
}
function itGrowth() {
    growthChart(document.getElementById('itgrowth'), { sizes: [1000, 10000, 100000],
        make: n => ({ iv: Array.from({ length: n }, (_, i) => { const a = Math.random() * n; return [a, a + Math.random() * 20, i]; }), qs: Array.from({ length: n }, () => Math.random() * n) }),
        methods: [{ name: 'interval tree', run: d => { const T = intervalTree(d.iv); let c = 0; for (const x of d.qs) c += stab(T, x).length; return c; }, order: n => n * Math.log2(n) * Math.log2(n) },
                  { name: 'check every interval', run: d => { let c = 0; for (const x of d.qs) for (const [a, b] of d.iv) if (a <= x && x <= b) c++; return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>x <input type="range" id="itx" min="0" max="100" step="0.5" value="40" style="width: 50%;" oninput="itDraw()" /></label>
  <button onClick="itRandom(40)">New intervals</button>
  <div id="itout"></div>
  <p>The growth chart builds a tree of $n$ random intervals and answers $n$ stabbing queries, against checking every interval for each query. The tree's time includes building it.</p>
  <div id="itgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapter 10, with interval and segment trees.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Interval_tree">Interval tree</a> - Wikipedia, the centered tree and the augmented search tree.</li>',
 '<li><a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a> - another tree over the line, for range updates.</li>',
]
page('interval-tree/index.html', 'Interval Trees', body, 'cores/interval-tree.js', demo_js, demo_html, 'itRandom(40); itGrowth();', further)
