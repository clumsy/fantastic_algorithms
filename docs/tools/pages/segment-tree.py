import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Everybody in sales gets a raise of $100$. The boss doesn't walk past
five hundred desks. She tells the head of sales, who writes it down and
passes it on only when somebody asks what a particular person earns.</p>
<p>The segment tree with lazy propagation works like that. It
keeps an array of $n$ numbers under two operations: add a value to every
element of a range, and ask for the sum or the minimum of a range. Both
take $O(\log n)$ time. A plain array makes one of them cost $O(n)$, and
<a href="../fenwick-tree/index.html">Fenwick Trees</a> handles sums
but not minima of updated ranges. Scheduling (how busy is each hour),
range-assignment games in competitive programming, and the sweep that
measures <a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> all need this. I'm fond of it because the trick is
procrastination: an update that covers a whole block writes a note on
the block and goes no further.</p>

<h3 id="blocks-of-blocks">Blocks of Blocks</h3>
<p>The root stands for the whole array, and every node's block is split
in half between its two children, down to single elements. Each node
stores the sum and the minimum of its block. Any range $[l, r]$ is the
union of at most two blocks per level: walking down from the root, a
node whose block lies inside the range answers at once, a node whose
block misses the range is skipped, and only nodes that straddle an end
of the range look at their children. At most two such nodes exist on
each level, one per end, so a query touches $O(\log n)$ nodes.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>For minima, the tree is a knockout tournament. Each leaf is a player, every node
holds the winner of the match between its two children, and the root holds the
overall winner, the smallest value. A question about positions $1$ to $5$ does not
replay any matches: the winners of the sub-brackets that exactly cover that range,
here position $1$ alone, positions $2$ and $3$, and positions $4$ and $5$, have
already been decided, and the smallest of those three is the answer. A change at one
position replays only the matches on its way to the final, one per level:</p>
<img src="img/tournament.svg" alt="the eight values 5, 2, 7, 1, 4, 6, 3, 8 as a knockout bracket in which the smaller value of each pair goes up; the query for positions 1 to 5 reads the three marked sub-bracket winners 2, 1 and 4 and answers 1" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="lazy-notes">Lazy Notes</h3>
<p>Adding $v$ to a range walks the same nodes. A node whose block lies
inside the range can update its own summary without looking below: its
sum grows by $v$ times the block's length and its minimum by $v$. Its
children are now out of date, so it keeps a <em>lazy</em> note "$+v$ for
everything below". Whenever a later operation needs to go below a node,
it first pushes the note down to the two children, which take it on in
the same way:</p>
<img src="img/lazy.svg" alt="a segment tree over eight values after adding 3 to positions 1 to 5: three red blocks cover the range exactly and two of them carry a pending note" style="display: block; width: 95%; margin: 2em auto;"/>
<p>In the figure, the block of positions $2$ and $3$ grew from $8$ to
$14$, twice $3$. The two leaves below it still say $7$ and $1$. They are
out of date, and the note above them says by how much.</p>
<p>The nodes that straddle an end of the range are rebuilt from their
children on the way back up. An update therefore also touches $O(\log
n)$ nodes, however many elements it changes. Notes compose because
additions do; other updates, such as "set the whole range to $x$", work
the same way as long as two notes can be merged into one and a note can
be applied to a summary. On $65{,}536$ elements, the demo's code never
visited more than $54$ nodes for a query.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(node, l, r, v) {                     # node covers [lo, hi]
  if [lo, hi] and [l, r] are disjoint then return
  if [lo, hi] lies inside [l, r] {
    sum += v * (hi - lo + 1); min += v; lazy += v
    return                               # the children can wait
  }
  push(node)                             # children take the note first
  add(left, l, r, v); add(right, l, r, v)
  sum <- left.sum + right.sum; min <- min(left.min, right.min)
}

push(node) = apply node.lazy to both children; node.lazy <- 0

query(node, l, r) = summary of the node if inside, nothing if disjoint,
                    else push(node) and combine the children's answers
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can add a value to a range or query a range of the $16$
numbers. Nodes used whole are red, nodes split into their children
blue, and pending notes are shown under each sum.</p>
'''
demo_js = ESC + r'''

let stA = [], stT = null;
function stReset() {
    stA = Array.from({ length: 16 }, () => Math.floor(Math.random() * 10));
    stT = new LazySegTree(stA);
    stDraw(null, 'Random values.');
}
function stRange() {
    const l = parseInt(document.getElementById('stl').value, 10), r = parseInt(document.getElementById('str').value, 10);
    return Number.isInteger(l) && Number.isInteger(r) && l >= 0 && r < stA.length && l <= r ? [l, r] : null;
}
function stAdd() {
    const lr = stRange(), v = parseFloat(document.getElementById('stv').value) || 0;
    if (!lr) { stDraw(null, 'Choose 0 ≤ l ≤ r ≤ 15.'); return; }
    const seen = new Map();
    stT.add(lr[0], lr[1], v, (k, lo, hi, whole) => seen.set(k, whole));
    for (let i = lr[0]; i <= lr[1]; i++) stA[i] += v;
    stDraw(seen, 'add(' + lr[0] + ', ' + lr[1] + ', ' + v + ') touched ' + stCount(seen.size, 'node') + ' and stopped at ' + stCount([...seen.values()].filter(Boolean).length, 'whole block') + '.');
}
function stQuery() {
    const lr = stRange();
    if (!lr) { stDraw(null, 'Choose 0 ≤ l ≤ r ≤ 15.'); return; }
    const seen = new Map(), q = stT.query(lr[0], lr[1], (k, lo, hi, whole) => seen.set(k, whole));
    stDraw(seen, 'query(' + lr[0] + ', ' + lr[1] + '): sum ' + q.sum + ', minimum ' + q.min + ', from ' + stCount([...seen.values()].filter(Boolean).length, 'whole block') + ' out of ' + stCount(seen.size, 'node') + ' touched.');
}
function stCount(k, word) { return k + ' ' + word + (k === 1 ? '' : 's'); }
function stDraw(seen, msg) {
    const n = stA.length, CW = 42, LH = 46, X0 = 6, Y0 = 6, W = X0 * 2 + n * CW, levels = Math.ceil(Math.log2(n)) + 1;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (Y0 + levels * LH + 40) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the segment tree and its pending notes">';
    const node = (k, lo, hi, d) => {
        const x1 = X0 + lo * CW + 2, x2 = X0 + (hi + 1) * CW - 2, y = Y0 + d * LH, used = seen && seen.has(k), whole = used && seen.get(k);
        svg += '<rect x="' + x1 + '" y="' + y + '" width="' + (x2 - x1) + '" height="36" fill="' + (whole ? '#ffe2d9' : used ? '#eef2ff' : 'white') + '" stroke="' + (whole ? 'red' : used ? 'blue' : '#999999') + '" stroke-width="' + (used ? 2 : 1) + '"/>';
        svg += '<text x="' + (x1 + x2) / 2 + '" y="' + (y + 16) + '" text-anchor="middle" font-size="15">' + stT.sum[k] + '</text>';
        const note = lo < hi && stT.lazy[k] ? (stT.lazy[k] > 0 ? '+' : '') + stT.lazy[k] : '';
        svg += '<text x="' + (x1 + x2) / 2 + '" y="' + (y + 31) + '" text-anchor="middle" font-size="12" fill="' + (note ? 'red' : 'gray') + '">' + (hi - lo >= 1 ? 'min ' + stT.min[k] : '') + (note ? ' ' + note : '') + '</text>';
        if (lo < hi) { const m = (lo + hi) >> 1; node(2 * k, lo, m, d + 1); node(2 * k + 1, m + 1, hi, d + 1); }
    };
    node(1, 0, n - 1, 0);
    stA.forEach((v, i) => svg += '<text x="' + (X0 + i * CW + CW / 2) + '" y="' + (Y0 + levels * LH + 14) + '" text-anchor="middle" font-size="13" fill="gray">' + i + '</text>');
    document.getElementById('stout').innerHTML = svg + '</svg><p>' + escapeHtml(msg) + ' The array is ' + stA.join(' ') + '.</p>';
}
function stGrowth() {
    growthChart(document.getElementById('stgrowth'), { sizes: [1000, 10000, 100000],
        make: n => ({ a: Array.from({ length: n }, () => Math.floor(Math.random() * 100)), ops: Array.from({ length: n }, () => { const l = Math.floor(Math.random() * n), r = l + Math.floor(Math.random() * (n - l)); return [l, r]; }) }),
        methods: [{ name: 'segment tree', run: x => { const T = new LazySegTree(x.a); let c = 0; x.ops.forEach(([l, r], k) => { if (k & 1) c += T.query(l, r).sum; else T.add(l, r, 1); }); return c; }, order: n => n * Math.log2(n) },
                  { name: 'plain array', run: x => { const a = x.a.slice(); let c = 0; x.ops.forEach(([l, r], k) => { if (k & 1) { for (let i = l; i <= r; i++) c += a[i]; } else for (let i = l; i <= r; i++) a[i] += 1; }); return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>l <input type="number" id="stl" value="3" min="0" max="15" style="width: 3.5em;" /></label>
  <label>r <input type="number" id="str" value="11" min="0" max="15" style="width: 3.5em;" /></label>
  <label>value <input type="number" id="stv" value="5" style="width: 4em;" /></label>
  <button onClick="stAdd()">Add to range</button>
  <button onClick="stQuery()">Query range</button>
  <button onClick="stReset()">Random values</button>
  <div id="stout"></div>
  <p>The growth chart times $n$ operations on $n$ numbers, alternating an addition to a random range with a sum over a random range. The plain array spends time proportional to each range's length.</p>
  <div id="stgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/data_structures/segment_tree.html">Segment Tree</a> - cp-algorithms, with lazy propagation, assignments and more summaries.</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - prefix sums in a single array, without range updates of minima.</li>',
 '<li><a href="../rectangle-union/index.html">Area of a Union of Rectangles</a> - a segment tree that counts covered length.</li>',
]
page('segment-tree/index.html', 'Segment Trees with Lazy Propagation', body, 'cores/segment-tree.js', demo_js, demo_html, 'stReset(); stAdd(); stGrowth();', further)
