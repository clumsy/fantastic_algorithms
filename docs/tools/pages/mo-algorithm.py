import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A librarian has a hundred slips with books to fetch. In the order in
which they came in, she walks through the whole building again and again.
Sorted by aisle, she walks through it once.</p>
<p>Mo's algorithm sorts questions about ranges of an array in the same
spirit. This post describes it and square root decomposition, two
ways of answering range queries on an array with $O(\sqrt n)$ work per
query instead of $O(n)$. Square root decomposition cuts the array into
about $\sqrt n$ blocks and keeps a summary per block. It is the simplest
structure with fast updates and range queries, and it works for
summaries that segment trees handle awkwardly.</p>
<p>Mo's algorithm is for
<em>offline</em> queries, all known in advance, about properties that are
easy to update one element at a time but do not combine, like the number
of distinct values in a range: it reorders the queries so that a single
sliding window moves only $O((n + q)\sqrt n)$ steps to answer all of
them.</p>
<p>Both are mainstays of competitive programming. The ordering is
named after Mo Tao, who popularised it among Chinese competitive
programmers.</p>
<p>I like it because sorting the questions, not the data, is
what makes it fast.</p>

<h3 id="blocks">Blocks</h3>
<p>With blocks of $B$ elements, a range $[l, r]$ consists of a partial
block at each end and whole blocks in between. Sum the loose elements
one by one and the whole blocks from their stored sums: at most
$2B + n/B$ terms. With $B = \sqrt n$ that is $3 \sqrt n$, so $O(\sqrt n)$
per query. With $16$ elements in blocks of $4$, the sum of positions $2$
to $13$ takes four loose elements and two whole blocks, six terms and not
twelve. Changing an element updates its value and its block's sum in
$O(1)$. Any summary that can be combined and updated works: sums,
minimums, counts of values below a threshold kept as sorted blocks, and
so on. A segment tree is faster, $O(\log n)$, but the block structure is
easier to adapt and has small constants.</p>

<h3 id="mos-order">Mo's Order</h3>
<p>Some questions do not decompose into blocks at all. The number of
distinct values in $[l, r]$ cannot be read off from the distinct counts
of two halves. But it is easy to maintain while a window $[L, R]$ grows
or shrinks by one element: keep a count per value, and the number of
values whose count is nonzero. Answering a query means moving the window
to it, and the cost is how far the ends move.</p>
<p>In the order given, consecutive queries can be far apart, $O(n)$ steps
each and $O(nq)$ in total. Mo sorts the queries by the block of $l$, with
blocks of $B \approx n / \sqrt q$ positions, and by $r$ within a block.
Inside a block, $L$ moves at most $B$ per query and $R$ only increases,
so $O(n)$ for the block; over $\sqrt q$ blocks that is
$O(n \sqrt q + q B) = O(n \sqrt q)$. Sorting $r$ downwards in every
other block saves the trip back, the zigzag in the figure. For
$20{,}000$ queries on $20{,}000$ elements the window moved $2.4$ million
steps in Mo's order and $228$ million in the given order.</p>
<img src="img/order.svg" alt="forty queries drawn as points (l, r) in a square; on the left the given order connects them with long crossing lines, total movement 2430; on the right Mo's order sweeps through vertical strips of l, zigzagging in r, total movement 553" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>mo(a, queries) {
  B <- n / sqrt(q)
  sort queries by (floor(l / B), r ascending in even blocks, descending in odd ones)
  L <- 0; R <- -1
  for each query [l, r] in that order {
    while R < r: add(++R)          # add / remove update the per-value counts
    while L > l: add(--L)
    while R > r: remove(R--)
    while L < l: remove(L++)
    answer the query from the current counts
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through Mo's algorithm on a random array and random queries: the
window, the query being answered, the number of distinct values in it,
and the total number of window moves so far. The growth chart counts the
distinct values of $n$ random ranges in $n$ elements with Mo's algorithm
and by building a set for every range.</p>
'''
demo_js = ESC + r'''

const MO_CODE = ['sort the queries by (block of l, r)', 'move the window to the next query, one element at a time', 'read off the distinct count'];
let moPlayer = null, moA = [], moQ = [];
function moDraw(f) {
    const n = moA.length, W = 480, C = 440 / n, X = i => 20 + i * C;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (70 + moQ.length * 9) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the array, the window and the queries">';
    if (f.L <= f.R) svg += '<rect x="' + X(f.L) + '" y="8" width="' + (f.R - f.L + 1) * C + '" height="24" fill="#dde6ff" stroke="blue" stroke-width="1.5"/>';
    moA.forEach((v, i) => svg += '<text x="' + (X(i) + C / 2) + '" y="25" text-anchor="middle" font-size="' + Math.min(12, C) + '">' + v + '</text>');
    f.order.forEach((qi, k) => {
        const [l, r] = moQ[qi], y = 48 + k * 9, done = k < f.k, cur = k === f.k;
        svg += '<line x1="' + X(l) + '" y1="' + y + '" x2="' + X(r + 1) + '" y2="' + y + '" stroke="' + (cur ? 'red' : done ? 'gray' : '#999999') + '" stroke-width="' + (cur ? 3 : 2) + '"' + (done || cur ? '' : ' stroke-opacity="0.35"') + '/>';
        if (done || cur) svg += '<text x="' + (X(r + 1) + 4) + '" y="' + (y + 3) + '" font-size="8" fill="gray">' + f.ans[qi] + '</text>';
    });
    return svg + '</svg>';
}
function moRun() {
    const n = 32;
    moA = Array.from({ length: n }, () => Math.floor(Math.random() * 6));
    moQ = Array.from({ length: 14 }, () => { const l = Math.floor(Math.random() * n); return [l, l + Math.floor(Math.random() * (n - l))]; });
    const order = moOrder(moQ, n), frames = [{ line: 0, L: 0, R: -1, k: -1, order, ans: [], note: moQ.length + ' queries, sorted by the block of l, then by r (alternating)' }], ans = [];
    let L = 0, R = -1, steps = 0;
    distinctInRanges(moA, moQ, s => {
        const k = order.indexOf(s.qi); ans[s.qi] = s.distinct;
        frames.push({ line: 1, L, R, k, order, ans: ans.slice(), note: 'move the window from [' + L + ', ' + R + '] to [' + s.l + ', ' + s.r + ']: ' + (s.moves - steps) + ' steps' });
        steps = s.moves; L = s.l; R = s.r;
        frames.push({ line: 2, L, R, k, order, ans: ans.slice(), note: 'query [' + s.l + ', ' + s.r + '] has ' + s.distinct + ' distinct value' + (s.distinct === 1 ? '' : 's') + '; ' + steps + ' window steps so far' });
    });
    let naive = 0, l0 = 0, r0 = -1; moQ.forEach(([l, r]) => { naive += Math.abs(l - l0) + Math.abs(r - r0); l0 = l; r0 = r; });
    frames[frames.length - 1].note += '; the given order would take ' + naive;
    if (!moPlayer) moPlayer = new Player(document.getElementById('moplayer'), { code: MO_CODE, frames: [], draw: moDraw });
    moPlayer.load(frames);
    moPlayer.go(1e9);
}
function moGrowth() {
    growthChart(document.getElementById('mogrowth'), { sizes: [2000, 8000, 32000],
        make: n => ({ a: Array.from({ length: n }, () => Math.floor(Math.random() * 1000)), Q: Array.from({ length: n }, () => { const l = Math.floor(Math.random() * n); return [l, l + Math.floor(Math.random() * (n - l))]; }) }),
        methods: [{ name: "Mo's algorithm", run: d => distinctInRanges(d.a, d.Q).ans.reduce((s, x) => s + x, 0), order: n => n * Math.sqrt(n) },
                  { name: 'a set per range', run: d => d.Q.reduce((s, [l, r]) => { const seen = new Set(); for (let i = l; i <= r; i++) seen.add(d.a[i]); return s + seen.size; }, 0), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="moRun()">New array and queries</button>
  <div id="moplayer"></div>
  <div id="mogrowth"></div>
</div>'''
further = [
 '<li><a href="../sliding-window/index.html">Sliding Windows with k Distinct Values</a> - one window with two pointers, when the queries come in order anyway.</li>',
]
page('mo-algorithm/index.html', "Mo's Algorithm and Square Root Decomposition", body, 'cores/mo-algorithm.js', demo_js, demo_html, 'moRun(); moGrowth();', further)
