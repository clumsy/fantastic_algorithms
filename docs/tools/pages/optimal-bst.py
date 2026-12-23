import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In a shop, the things everybody buys stand by the door and the rest at
the back. A balanced search tree ignores that. It treats a word that is
looked up a thousand times just like one that is looked up once.</p>
<p>If you know the keys and how often each is searched for, you can build
the binary search tree with the smallest expected search cost. This post
describes the dynamic program that finds it, and Knuth's observation that
cuts its time from $O(n^3)$ to $O(n^2)$. A balanced tree is the best you can do without knowing
the frequencies; knowing them, the frequent keys belong near the root
even if that unbalances the tree. Compilers' keyword tables and static
dictionaries are the classic uses. I'm fond of it because the speed-up
rests on one inequality about where the best root can be, and the same
argument speeds up a whole family of interval dynamic programs.</p>

<h3 id="the-cost-of-a-tree">The Cost of a Tree</h3>
<p>If key $k_i$ is searched $w_i$ times and sits at depth $d_i$, the
root being at depth $1$, the searches cost $\sum_i w_i d_i$ comparisons
in total.</p>
<p>Take three keys searched $10$, $1$ and $1$ times. The balanced tree has
the middle one at the root and costs $1 + 10 \cdot 2 + 1 \cdot 2 = 23$.
Put the first key at the root and let the others hang below it in a
chain, and the cost is $10 + 1 \cdot 2 + 1 \cdot 3 = 15$. The crooked
tree wins.</p>
<p>For eight words with these example counts, the best tree puts
"of" at the root and pushes the rare "it" to the bottom:</p>
<img src="img/tree.svg" alt="the optimal search tree for eight words with of at the root; it costs 205 against 227 for the balanced tree" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="choosing-the-root">Choosing the Root</h3>
<p>Whatever the root of a range of keys is, its left subtree holds the
keys before it and its right subtree the keys after it, and both must
themselves be optimal. Let $C(i, j)$ be the cost of the best tree for
keys $i$ to $j - 1$, and $W(i, j)$ their total count. Making $r$ the root
puts every key of the range one level deeper than in its subtree, so
$$ C(i, j) = W(i, j) + \min_{i \le r < j} \big( C(i, r) + C(r + 1, j) \big), $$
with $C(i, i) = 0$. Filling the table by increasing range length gives
the answer $C(0, n)$ in $O(n^3)$ time: $O(n^2)$ ranges, and up to $n$
roots to try for each. A table of the best roots rebuilds the tree.</p>

<h3 id="knuths-speed-up">Knuth's Speed-Up</h3>
<p>Knuth proved in 1971 that the best roots are monotone: adding a key
on the right never moves the best root left, and adding one on the left
never moves it right,
$$ \text{root}(i, j - 1) \;\le\; \text{root}(i, j) \;\le\; \text{root}(i + 1, j). $$
So for each range only the roots between those two neighbours need
trying. Along one diagonal of the table, the windows for consecutive
ranges overlap only at their ends, and their sizes add up to $O(n)$.
With $n$ diagonals the whole table takes $O(n^2)$ time: for $1{,}000$
keys the demo's code tried $1.0\,n^2$ roots, against $n^3/6 \approx 1.7
\times 10^8$ for the plain table.</p>
<p>Yao showed in 1980 that the same trick works for every recurrence of
this shape whose cost $W$ satisfies the <em>quadrangle inequality</em>
$W(a, c) + W(b, d) \le W(a, d) + W(b, c)$ for $a \le b \le c \le d$ and is
monotone in the interval. Merging a row of piles into one, two
neighbouring piles at a time at a cost of their combined size, is the
standard second example; the sum of the counts of a range, as here,
satisfies the inequality with equality.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>optimal_bst(w[0..n-1]) {
  C(i, i) <- 0;  C(i, i+1) <- w[i];  root(i, i+1) <- i
  for len in 2 .. n, for i in 0 .. n - len {
    j <- i + len
    for r in root(i, j-1) .. root(i+1, j):       # Knuth: the only roots to try
      keep the r with the smallest C(i, r) + C(r+1, j)
    C(i, j) <- that minimum + W(i, j); root(i, j) <- its r
  }
  return C(0, n), and the tree from the root table
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter keys with their search counts as <code>key:count</code>; they
are sorted by key. The optimal tree is drawn with the cost of each
search, and compared with the balanced tree.</p>
'''
demo_js = ESC + r'''

function obRun() {
    const items = document.getElementById('obin').value.split(/[\s,]+/).filter(Boolean).map(s => s.split(':')).filter(p => p.length === 2 && p[0] && Number.isFinite(Number(p[1])) && Number(p[1]) >= 0);
    const seen = new Map(); items.forEach(([k, c]) => seen.set(k, (seen.get(k) || 0) + Number(c)));
    const K = [...seen.keys()].sort(), w = K.map(k => seen.get(k)), n = K.length, out = document.getElementById('obout');
    if (!n) { out.innerHTML = '<p>Enter keys as key:count.</p>'; return; }
    if (n > 30) { out.innerHTML = '<p>At most 30 keys in this demo.</p>'; return; }
    const st = { tries: 0 }, r = optimalBST(w, st), tree = buildTree(r.root, 0, n);
    const bal = (i, j) => i >= j ? null : { k: (i + j) >> 1, left: bal(i, (i + j) >> 1), right: bal(((i + j) >> 1) + 1, j) }, bc = treeCost(bal(0, n), w);
    const pos = new Map(); let col = 0, maxD = 0;
    const place = (t, d) => { if (!t) return; place(t.left, d + 1); pos.set(t.k, [col++, d]); maxD = Math.max(maxD, d); place(t.right, d + 1); };
    place(tree, 0);
    const DX = Math.min(58, 760 / Math.max(1, n)), RAD = Math.min(17, DX * 0.47), DY = 56, X0 = 26, Y0 = 22, X = k => X0 + pos.get(k)[0] * DX, Y = k => Y0 + pos.get(k)[1] * DY;
    let svg = '<svg viewBox="0 0 ' + (X0 * 2 + (n - 1) * DX) + ' ' + (Y0 + maxD * DY + 30) + '" width="' + (X0 * 2 + (n - 1) * DX) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the optimal search tree">';
    const edges = t => { if (!t) return; for (const c of [t.left, t.right]) if (c) svg += '<line x1="' + X(t.k) + '" y1="' + Y(t.k) + '" x2="' + X(c.k) + '" y2="' + Y(c.k) + '" stroke="#999999"/>'; edges(t.left); edges(t.right); };
    edges(tree);
    pos.forEach(([, d], k) => svg += '<circle cx="' + X(k) + '" cy="' + Y(k) + '" r="' + RAD + '" fill="white" stroke="black"/><text x="' + X(k) + '" y="' + (Y(k) + 2) + '" text-anchor="middle" font-size="' + (K[k].length > 4 ? 9 : 12) + '">' + escapeHtml(K[k]) + '</text><text x="' + X(k) + '" y="' + (Y(k) + 13) + '" text-anchor="middle" font-size="9" fill="gray">' + w[k] + ' × ' + (d + 1) + '</text>');
    const total = w.reduce((a, b) => a + b, 0);
    out.innerHTML = svg + '</svg><p>Optimal cost <b>' + r.cost + '</b>' + (total ? ' (' + (r.cost / total).toFixed(2) + ' comparisons per search)' : '') + ', against ' + bc + ' for the balanced tree. Knuth\'s bounds tried ' + st.tries + (st.tries === 1 ? ' root' : ' roots') + '; the plain table would try ' + (n * (n + 1) * (n + 2) / 6) + '.</p>';
}
function obZipf() {
    const words = ['algorithm', 'binary', 'cache', 'data', 'edge', 'function', 'graph', 'hash', 'index', 'join', 'key', 'list', 'map', 'node', 'object', 'pointer', 'queue', 'root', 'stack', 'tree'];
    const order = words.slice().sort(() => Math.random() - 0.5);
    document.getElementById('obin').value = words.map(x => x + ':' + Math.round(1000 / (1 + order.indexOf(x)))).join(' ');
    obRun();
}
function obGrowth() {
    growthChart(document.getElementById('obgrowth'), { sizes: [100, 300, 1000],
        make: n => Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 1000)),
        methods: [{ name: 'Knuth', run: w => optimalBST(w).cost, order: n => n * n },
                  { name: 'every root', run: w => optimalBSTNaive(w).cost, order: n => n * n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <textarea id="obin" rows="2" cols="60" oninput="obRun()">a:10 and:12 in:8 is:6 it:4 of:14 the:22 to:9</textarea><br/>
  <button onClick="obZipf()">20 words, Zipf counts</button>
  <div id="obout"></div>
  <p>The growth chart builds the optimal tree for $n$ keys with random counts, with Knuth's bounds and by trying every root.</p>
  <div id="obgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF00264289">Optimum Binary Search Trees</a> - Knuth (1971), the monotone roots.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/800141.804691">Efficient Dynamic Programming Using Quadrangle Inequalities</a> - Yao (1980), the general speed-up.</li>',
 '<li><a href="../huffman-coding/index.html">Huffman Coding</a> - the optimal tree when the leaves need not stay in key order.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - more interval dynamic programs.</li>',
]
page('optimal-bst/index.html', 'Optimal Binary Search Trees', body, 'cores/optimal-bst.js', demo_js, demo_html, 'obRun(); obGrowth();', further)
