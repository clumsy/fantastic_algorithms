import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Phone companies offer price plans: so much a month and so much a minute.
New plans keep coming out, in no particular order, and customers keep
asking which one is cheapest for the minutes they use. You'd rather not
go through all of them every time.</p>
<p>A Li Chao tree holds a set of
lines and answers "which line is lowest at $x$?" for integer $x$ in a
range of $U$ values, with insertions and queries in any order, each in
$O(\log U)$. It also takes segments, lines that exist only on part of the
range, in $O(\log^2 U)$.</p>
<p><a href="../convex-hull-trick/index.html">Convex Hull Trick</a> keeps the
lower envelope of the lines explicitly, which is simplest when the lines
arrive sorted by slope; when they do not, the envelope needs a balanced
tree with awkward deletions. The Li Chao tree avoids keeping the envelope
at all.</p>
<p>Dynamic programs with linear transitions use it, as do problems
about the upper or lower envelope of a set of segments. It is
named after Li Chao, who described it for Chinese olympiad training,
and it is mostly known in competitive programming.</p>
<p>I
like it because each node only ever remembers one line, and the tree as
a whole still knows the envelope.</p>

<h3 id="one-line-per-node">One Line per Node</h3>
<p>The tree is a segment tree over $x \in [lo, hi]$: the root covers the
whole range, and each node's two children cover the halves of its
range. Each node stores at most one line. Inserting a line at a node
compares it with the stored line at the node's midpoint $m$. The one
that is lower at $m$ stays. The other one, the loser, is higher at $m$,
and since two lines cross at most once, it can be lower only on one side
of $m$: the side where it is lower at the end of the range. If it is lower
at neither end, it is useless in the whole range and is dropped.
Otherwise it moves on to that child, and the same step repeats there.</p>
<p>Say the range is $0$ to $8$, the root holds $y = 4$, and $y = x$
arrives. At the midpoint both give $4$, a tie, so the old line stays. The
new one is lower at the left end, $0$ against $4$, so it goes to the left
half. Now $y = 7 - x$ arrives. It gives $3$ at the midpoint and wins, and
$y = 4$ has to go. It is lower at the left end, $4$ against $7$, so it
moves left, where it meets $y = x$ and the same thing happens again.</p>
<p>One insertion walks a single path down the tree, $O(\log U)$ nodes.</p>
<img src="img/tree.svg" alt="four lines A, B, C, D over x from 0 to 7 with their lower envelope dashed, and below them the Li Chao tree after inserting A, B, C and D: the root [0, 7] keeps D, its children [0, 3] and [4, 7] keep C and B; a query at x = 6 checks D and B" style="display: block; width: 70%; margin: 2em auto;"/>
<p>Why queries are right: for every node, and every $x$ in its range,
the lowest line at $x$ among all lines inserted is stored at one of the
nodes on the path from the root to $x$. A line is only ever pushed away
from the part of a range where another line beats it, and only dropped
where it beats nobody. So a query walks from the root to the leaf for
$x$ and returns the lowest of the stored lines it meets, also in
$O(\log U)$. Nodes are created only when a line reaches them, and a line
insertion stops at the first empty node, so $n$ lines make at most $n$
nodes, however large $U$ is: $10^9$ or more is fine.</p>

<h3 id="segments">Segments</h3>
<p>A segment, a line valid only for $x \in [l, r]$, is split like a range
update in a segment tree: it goes down to the $O(\log U)$ nodes whose
ranges lie inside $[l, r]$ and together cover it, and at each of them it
is inserted as a line on that node's range, pushing losers down as
before. That makes $O(\log^2 U)$ per segment. Queries are unchanged. In
the tests, inserting $3000$ random lines over $2^{16}$ values compared
lines at most $7$ times each, and a random segment at most $24$
times.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>insert(node, [lo, hi], f) {
  mid <- (lo + hi) / 2
  if node has no line: store f; return
  if f(mid) < g(mid) for the stored g: swap f and g     # node keeps the winner at mid
  if lo = hi: return
  if f(lo) < g(lo): insert(left child, [lo, mid], f)
  else if f(hi) < g(hi): insert(right child, [mid + 1, hi], f)
}

query(x) = min of g(x) over the lines g stored on the path from the root to x
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through inserting random lines (or segments), one comparison per
step. The plot shows the lines and their lower envelope; the tree shows
each node's range and the line it keeps, with the current node in red.
The last step queries the tree at every $x$ and compares with brute
force. The growth chart answers $n$ queries over $n$ inserted lines with
the tree and by scanning every line.</p>
'''
demo_js = ESC + r'''

const LC_CODE = ['an empty node keeps the line', 'keep the lower line at mid', 'the loser is lower at one end: push it to that side', 'the loser is lower nowhere here: drop it', 'query every x along its path'];
const LC_COL = ['blue', 'red', 'green', 'darkorange', 'purple', 'teal', 'brown', 'black'];
let lcPlayer = null, lcLines = [], lcLo = 0, lcHi = 15;
function lcDraw(f) {
    const W = 480, L = 30, R = 440, T = 10, B = 160;
    const ys = []; f.lines.forEach(s => { ys.push(lineAt(s, s[2]), lineAt(s, s[3])); });
    const ymin = Math.min(0, ...ys), ymax = Math.max(10, ...ys);
    const X = x => L + (x - lcLo) / (lcHi - lcLo) * (R - L), Y = y => B - (y - ymin) / (ymax - ymin) * (B - T);
    let svg = '<svg viewBox="0 0 ' + W + ' 330" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the lines and the tree">';
    svg += '<line x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '" stroke="#999999"/>';
    for (let x = lcLo; x <= lcHi; x++) svg += '<text x="' + X(x) + '" y="' + (B + 12) + '" text-anchor="middle" font-size="9" fill="gray">' + x + '</text>';
    f.lines.forEach((s, i) => svg += '<line x1="' + X(s[2]) + '" y1="' + Y(lineAt(s, s[2])) + '" x2="' + X(s[3]) + '" y2="' + Y(lineAt(s, s[3])) + '" stroke="' + LC_COL[i % 8] + '" stroke-width="' + (i === f.cur ? 3 : 1.5) + '"' + (i === f.cur ? '' : ' stroke-opacity="0.7"') + '/>');
    const env = []; for (let x = lcLo; x <= lcHi; x++) { const v = Math.min(Infinity, ...f.lines.filter(s => s[2] <= x && x <= s[3]).map(s => lineAt(s, x))); if (v < Infinity) env.push(X(x) + ',' + Y(v)); }
    if (env.length) svg += '<polyline points="' + env.join(' ') + '" fill="none" stroke="black" stroke-width="1" stroke-dasharray="4,3"/>';
    // the tree, laid out by range
    const Y0 = 190, DY = 34;
    f.nodes.forEach(n => {
        const cx = X((n.lo + n.hi) / 2), cy = Y0 + n.depth * DY, w = Math.max(14, (X(n.hi) - X(n.lo)) * 0.9);
        if (n.parent) svg += '<line x1="' + X((n.parent.lo + n.parent.hi) / 2) + '" y1="' + (Y0 + (n.depth - 1) * DY + 9) + '" x2="' + cx + '" y2="' + (cy - 9) + '" stroke="#999999" stroke-width="0.7"/>';
        const hot = f.at && f.at.lo === n.lo && f.at.hi === n.hi;
        svg += '<rect x="' + (cx - w / 2) + '" y="' + (cy - 9) + '" width="' + w + '" height="18" fill="none" stroke="' + (hot ? 'red' : '#999999') + '" stroke-width="' + (hot ? 2 : 0.8) + '"/>';
        if (n.line !== null) svg += '<circle cx="' + cx + '" cy="' + cy + '" r="5" fill="' + LC_COL[n.line % 8] + '"/>';
    });
    return svg + '</svg>';
}
function lcIndex(l) { return lcLines.findIndex(s => s[0] === l[0] && s[1] === l[1]); }   // the tree stores copies of the lines
function lcSnapshot(T) {                        // every node with its range, depth and line index
    const out = [], walk = (v, lo, hi, depth, parent) => {
        const ln = T.line[v], node = { lo, hi, depth, parent, line: ln === null ? null : lcIndex(ln) };
        out.push(node);
        const mid = Math.floor((lo + hi) / 2);
        if (T.kids[v][0]) walk(T.kids[v][0], lo, mid, depth + 1, node);
        if (T.kids[v][1]) walk(T.kids[v][1], mid + 1, hi, depth + 1, node);
    };
    walk(0, T.lo, T.hi, 0, null);
    return out;
}
function lcRun() {
    const segs = document.getElementById('lcseg').checked, k = +document.getElementById('lck').value;
    lcLines = [];
    for (let i = 0; i < k; i++) {
        const m = Math.round((Math.random() * 2 - 1) * 10) / 10 * 1.5, c = Math.round(Math.random() * 20 - 5 - m * 7);
        let a = lcLo, b = lcHi;
        if (segs) { a = lcLo + Math.floor(Math.random() * 12); b = Math.min(lcHi, a + 3 + Math.floor(Math.random() * 10)); }
        lcLines.push([m, c, a, b]);
    }
    const T = new LiChaoTree(lcLo, lcHi), frames = [{ line: 0, lines: [], nodes: lcSnapshot(T).filter(n => n.line !== null || n.depth === 0), cur: -1, at: null, note: 'an empty tree over x = ' + lcLo + '..' + lcHi }];
    lcLines.forEach((s, i) => {
        T.add(s[0], s[1], s[2], s[3], e => {
            const name = l => l ? 'line ' + (lcIndex(l) + 1) : '';
            frames.push({ line: e.empty ? 0 : e.pushed ? 2 : 3, lines: lcLines.slice(0, i + 1), nodes: lcSnapshot(T), cur: i, at: e,
                note: 'line ' + (i + 1) + (s[2] > lcLo || s[3] < lcHi ? ' (on ' + s[2] + '..' + s[3] + ')' : '') + ' at [' + e.lo + ', ' + e.hi + ']: ' + (e.empty ? 'an empty node keeps it' : name(e.kept) + ' is lower at the middle and stays; ' + (e.pushed ? name(e.pushed) + ' goes ' + (e.side ? 'right' : 'left') : 'the other is lower nowhere in this range and is dropped')) });
        });
    });
    let okAll = true;
    for (let x = lcLo; x <= lcHi; x++) { const want = Math.min(Infinity, ...lcLines.filter(s => s[2] <= x && x <= s[3]).map(s => lineAt(s, x))); if (T.query(x) !== want) okAll = false; }
    frames.push({ line: 4, lines: lcLines, nodes: lcSnapshot(T), cur: -1, at: null, note: 'queries at all ' + (lcHi - lcLo + 1) + ' values of x ' + (okAll ? 'match' : 'DIFFER FROM') + ' brute force; ' + lcSnapshot(T).filter(n => n.line !== null).length + ' nodes hold a line' });
    if (!lcPlayer) lcPlayer = new Player(document.getElementById('lcplayer'), { code: LC_CODE, frames: [], draw: lcDraw });
    lcPlayer.load(frames);
    lcPlayer.go(1e9);
}
function lcGrowth() {
    growthChart(document.getElementById('lcgrowth'), { sizes: [2000, 8000, 32000],
        make: n => ({ L: Array.from({ length: n }, () => [Math.floor(Math.random() * 2001) - 1000, Math.floor(Math.random() * 2e6) - 1e6]), Q: Array.from({ length: n }, () => Math.floor(Math.random() * 1e6)) }),
        methods: [{ name: 'Li Chao tree', run: d => { const T = new LiChaoTree(0, 1e6); d.L.forEach(l => T.add(l[0], l[1])); let s = 0; d.Q.forEach(x => s += T.query(x)); return s; }, order: n => n * Math.log2(n) },
                  { name: 'scan every line', run: d => { let s = 0; d.Q.forEach(x => { let b = Infinity; for (const l of d.L) { const v = l[0] * x + l[1]; if (v < b) b = v; } s += b; }); return s; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>lines <select id="lck" onchange="lcRun()"><option>4</option><option selected>6</option><option>10</option></select></label>
  <label><input type="checkbox" id="lcseg" onchange="lcRun()" /> segments</label>
  <button onClick="lcRun()">New lines</button>
  <div id="lcplayer"></div>
  <div id="lcgrowth"></div>
</div>'''
further = [
 '<li><a href="../segment-tree/index.html">Segment Trees with Lazy Propagation</a> - the tree it is built on, and the range splitting segments use.</li>',
]
page('li-chao-tree/index.html', 'Li Chao Trees', body, 'cores/li-chao-tree.js', demo_js, demo_html, 'lcRun(); lcGrowth();', further)
