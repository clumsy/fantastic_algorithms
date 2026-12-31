import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In a shop, the things everybody buys stand by the door and the rest at the back. A balanced search tree ignores that. It treats a word that is looked up a thousand times just like one that is looked up once.</p>
<p>If you know how often each word is wanted, you can do better. Dictionaries that never change are built like this, and so are the lists of keywords inside some compilers. The same way of thinking also tells you in which order to put many small files
together.</p>
<p>Donald Knuth found a fast way in 1971.</p>
<p>I like it because one simple remark about the best root makes it a hundred times as fast.</p>

<h3 id="the-cost-of-a-tree">Three Words</h3>
<p>Three words are looked up: $a$ ten times, $b$ once and $c$ once. A word at the top takes one step, one on the next level two, and so on. Here are two trees:</p>
<table class="steps">
<thead><tr><th></th><th>how often</th><th>balanced</th><th>crooked</th></tr></thead>
<tbody>
<tr><td>a</td><td>10</td><td>level 2</td><td>level 1</td></tr>
<tr><td>b</td><td>1</td><td>level 1</td><td>level 2</td></tr>
<tr><td>c</td><td>1</td><td>level 2</td><td>level 3</td></tr>
<tr><td></td><td></td><td>23 steps</td><td class="result">15 steps</td></tr>
</tbody>
</table>
<p>In the balanced tree $b$ is at the top. That makes $10 \cdot 2 + 1 \cdot 1 + 1 \cdot 2 = 23$. In the crooked one everything hangs in a chain with $a$ at the top, and that makes $10 + 2 + 3 = 15$. The crooked tree wins.</p>
<p><b>Is it always best to put the most wanted word at the top?</b> No. Take four words that are wanted $5, 4, 4$ and $4$ times. With the first at the top everything else is on one side, and it costs $37$ at best. With the second at the top it is $34$.</p>

<h3 id="choosing-the-root">Try Every Root</h3>
<p>Some word must be at the top. Then all the smaller words are on its left and all the larger ones on its right. Each side is a smaller problem of the same kind. So try every word as the root, take the best tree for each side, and keep the cheapest.</p>
<p><b>What does that cost?</b> Every word of a side moves down by one level when you put a root on top. So you pay each of them once more. The cost of a tree is the cost of its two sides, plus how often all its words are wanted together.</p>
<p><b>For the three words</b> that is easy to do by hand. $b$ and $c$ alone cost $1 \cdot 1 + 1 \cdot 2 = 3$. With $a$ at the top that is $0 + 3 + 12 = 15$.</p>
<p>Start with the smallest groups of neighbours, first single words, then pairs, then three in a row. Write each result into a table, and you never compute it twice. In general, for the words $i$ to $j - 1$ with the total $W(i, j)$,
$$ C(i, j) = W(i, j) + \min_{i \le r < j} \big( C(i, r) + C(r + 1, j) \big).$$
Here is the best tree for eight English words:</p>
<img src="img/tree.svg" alt="the optimal search tree for eight words with of at the root; it costs 205 against 227 for the balanced tree" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="knuths-speed-up">You Needn't Try Them All</h3>
<p>For a thousand words that is about $170$ million tries. Knuth noticed that most of them are for nothing.</p>
<p><b>The best root moves only one way.</b> Add a word on the right, and the best root stays where it is or moves to the right. It never moves to the left. So if you know the best root for the words $1$ to $7$ and the one for $2$ to $8$, then the one for $1$ to $8$ lies between them. Only those few
have to be tried.</p>
<p>For a thousand words that leaves about one million tries. In general it is $O(n^2)$ and not $O(n^3)$.</p>
<p><b>It works for other things too.</b> Put a row of piles together, always two neighbours, and each time you pay for all that you lift. In which order is it cheapest? That is nearly the same table. <a href="../knuth-optimization/index.html">Knuth's Optimisation</a> tells you when the trick is
allowed.</p>

<h3 id="is-it-worth-it">Is It Worth It?</h3>
<p><b>Look at the numbers first.</b> For the eight words it is $205$ steps and not $227$, so you save a tenth. It pays only if a few words are wanted much more often than the rest, or if you search billions of times.</p>
<p><b>The words mustn't change.</b> For a new word you would have to build everything anew. If you don't know the counts or they change, take a <a href="../splay-tree/index.html">Splay Tree</a>. It pulls up whatever was just looked for, and in the long run it is nearly as good.</p>
<p><b>If the order doesn't matter,</b> take a hash table. And if you want to give short codes to common letters, you may put them in any order. Then <a href="../huffman-coding/index.html">Huffman Coding</a> is simpler and faster.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># w[i]: how often word i is wanted
best_tree(w) {
  for each i: C(i, i) <- 0
              C(i, i + 1) <- w[i]
              root(i, i + 1) <- i
  for length in 2 .. n {
    for i in 0 .. n - length {
      j <- i + length
      # only these can be the best root
      for r in root(i, j - 1) .. root(i + 1, j) {
        try C(i, r) + C(r + 1, j), keep the least
      }
      C(i, j) <- the least + W(i, j)
      root(i, j) <- its r
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write your words and how often each is wanted, with a colon between them. Start with <code>a:10 b:1 c:1</code>.</p>
'''
demo_js = ESC + r'''

function obRun() {
    const items = document.getElementById('obin').value.split(/[\s,]+/).filter(Boolean).map(s => s.split(':')).filter(p => p.length === 2 && p[0] && Number.isFinite(Number(p[1])) && Number(p[1]) >= 0);
    const seen = new Map(); items.forEach(([k, c]) => seen.set(k, (seen.get(k) || 0) + Number(c)));
    const K = [...seen.keys()].sort(), w = K.map(k => seen.get(k)), n = K.length, out = document.getElementById('obout');
    if (!n) { out.innerHTML = '<p>Write word:count.</p>'; return; }
    if (n > 30) { out.innerHTML = '<p>At most 30 words, please.</p>'; return; }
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
    out.innerHTML = svg + '</svg><p>The best tree takes <b>' + r.cost + '</b> steps' + (total ? ', ' + (r.cost / total).toFixed(2) + ' for each search' : '') + '. The balanced one takes ' + bc + '. It took ' + st.tries + (st.tries === 1 ? ' try' : ' tries') + ' to find it, and without the trick it would be ' + (n * (n + 1) * (n + 2) / 6) + '.</p>';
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
  <button onClick="obZipf()">20 words, a few very common</button>
  <div id="obout"></div>
  <p>How long does it take for $n$ words, with the trick and without?</p>
  <div id="obgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF00264289">Optimum Binary Search Trees</a> - Knuth (1971), the monotone roots.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/800141.804691">Efficient Dynamic Programming Using Quadrangle Inequalities</a> - Yao (1980), the general speed-up.</li>',
 '<li><a href="../huffman-coding/index.html">Huffman Coding</a> - the optimal tree when the leaves need not stay in key order.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - more interval dynamic programs.</li>',
]
page('optimal-bst/index.html', 'Optimal Binary Search Trees', body, 'cores/optimal-bst.js', demo_js, demo_html, 'obRun(); obGrowth();', further)
