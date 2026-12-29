import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from breakit import break_it
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Put $10{,}000$ words into a plain search tree in alphabetical order, and
each new word goes to the right of the one before. You get a chain, and to
find the last word you walk past all the others. An AVL tree holds the same
words, and no search takes more than $14$ steps.</p>
<p>This post describes the AVL tree, the first balanced binary search
tree. It keeps a sorted set with search, insert and delete in
$O(\log n)$ in the worst case, whatever order the keys arrive in. Georgy
Adelson-Velsky and Evgenii Landis published it in 1962, in a three-page
note on organising information. Red-black trees, the balanced trees
usually behind C++'s <code>std::map</code> and Java's <code>TreeMap</code>, came
in 1978 and use the same rotations under a looser rule.</p>
<p>Several posts here
either use a balanced search tree, such as the sweep in
<a href="../segment-intersection/index.html">Segment Intersection by Sweep</a>, or
replace one, such as <a href="../treap/index.html">Treaps</a>,
<a href="../splay-tree/index.html">Splay Trees</a> and
<a href="../skip-list/index.html">Skip Lists</a>.</p>
<p>I like the AVL tree
because its rule fits in one line and a single local move enforces it.</p>

<h3 id="search-trees-and-their-height">Search Trees and Their Height</h3>
<p>In a binary search tree every key in a node's left subtree is smaller
than the node's key and every key in its right subtree is larger, so a
search goes down one path and reading the tree in order lists the keys
sorted. Every operation costs the height of the tree. Inserting keys in
random order puts the average key at depth about $2 \ln n \approx 1.39
\log_2 n$, though the tallest path is longer. Inserting them in
sorted order, a common case, gives a path of height $n$:</p>
<img src="img/sorted.svg" alt="keys 1 to 7 inserted in order: a plain search tree becomes a path of height 7, while the AVL tree is perfect, with 4 at the root, 2 and 6 below it, and 1, 3, 5, 7 as leaves, after 4 rotations" style="display: block; width: 80%; margin: 2em auto;"/>
<p>The AVL rule: at every node, the heights of the two subtrees differ
by at most one.</p>
<p>How tall can such a tree get? The sparsest trees of height $1$, $2$, $3$
and $4$ have $1$, $2$, $4$ and $7$ nodes. In general, the sparsest tree of height $h$ that obeys it has a
subtree of height $h - 1$ and one of height $h - 2$, both sparsest. So it
has $F_{h+2} - 1$ nodes, with $F$ the Fibonacci numbers, which grow like
$1.618^h$. Turned around, an AVL tree of $n$ keys has height below
$1.4405 \log_2 (n + 2)$, at most $44\%$ more than a perfect tree.</p>

<h3 id="rotations">Rotations</h3>
<p>A rotation changes the shape of a tree in $O(1)$ without changing its
order. Rotating right at $x$ lifts its left child $y$ into its place,
and $y$'s right subtree $B$ moves across to become $x$'s left subtree.
Only the three subtrees' parents change, and the in-order sequence $A$,
$y$, $B$, $x$, $C$ is the same before and after:</p>
<img src="img/rotation.svg" alt="a right rotation at x: before, x has left child y with subtrees A and B, and right subtree C; after, y is on top with left subtree A and right child x, which has subtrees B and C. A left rotation at y undoes it" style="display: block; width: 80%; margin: 2em auto;"/>
<p>Each node stores its height. After an insertion or deletion, walk back
up the search path, recompute heights and check each node's balance, the
height of its left subtree minus that of its right. If a node's balance
reaches $+2$, its left side is too tall.</p>
<p>When the extra height is in the
left child's left subtree, one right rotation at the node fixes it. When
it is in the left child's right subtree, rotate left at the child first,
which moves it to the outside, then right at the node: a <em>double
rotation</em>. A balance of $-2$ is the mirror image. Inserting $1$ to $7$
in order above takes four single rotations.</p>
<p>After an insertion the rotation brings the subtree back to the height
it had before, so at most one single or double rotation is ever needed.
A deletion can need one at every level, $O(\log n)$ in all, each still
$O(1)$.</p>

<h3 id="more-than-a-set">More Than a Set</h3>
<p>Nodes can store more than heights, as long as it can be recomputed
from the children after a rotation. With subtree sizes, the tree also
answers "the $k$-th smallest key" and "how many keys are smaller than
$x$" in $O(\log n)$; the demo's code does this. With the largest right
end of the intervals below each node, it becomes the dynamic form of <a href="../interval-tree/index.html">Interval Trees</a>. If the search
frequencies are known in advance, <a href="../optimal-bst/index.html">Optimal Binary Search Trees</a> does better than any balanced one by putting
frequent keys near the root.</p>
<p>AVL trees are more strictly balanced than red-black trees, whose
height can reach $2 \log_2 n$, so searches are a little faster and updates
rotate a little more. Treaps and skip lists use randomness to get the
same bounds in expectation with simpler code. Splay trees store no
balance at all and get them amortised.</p>
<p>The demo's code matched a set over $80{,}000$ random insertions and
deletions, checking search order, balance, stored heights and sizes, the
$k$-th key and rank after each run, and never needed more than two
rotations for an insertion. $10{,}000$ sorted keys gave a tree of height
$14$, against $10{,}000$ for a plain search tree.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>insert(t, key) {
  if t is empty: return a new leaf of height 1
  if key < t.key: t.left <- insert(t.left, key)
  else if key > t.key: t.right <- insert(t.right, key)
  return rebalance(t)
}
rebalance(t) {
  t.h <- 1 + max(h(t.left), h(t.right))
  if h(t.left) - h(t.right) = 2 {
    if h(t.left.left) < h(t.left.right): t.left <- rotate_left(t.left)
    return rotate_right(t)
  }
  if h(t.right) - h(t.left) = 2: mirror image
  return t
}
rotate_right(x) {
  y <- x.left; x.left <- y.right; y.right <- x
  update x.h, then y.h; return y
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can insert and delete keys and watch the tree rebalance. The
small numbers are each node's balance, and the message says how many
rotations the last operation needed.</p>
<p>Then <em>break it</em>: do everything as before, but never rotate. What will the
tree look like when the keys come in order? And how much is lost when they come
in random order?</p>
'''
demo_js = ESC + r'''

let avT = null, avMsg = '', avHot = null, avOps = [];       // avOps: all that was done, to do it again without rotations or with them
const avBroken = () => document.getElementById('avbreak').checked;
const avApply = (t, [op, k], st) => op === 'ins' ? avlInsert(t, k, st) : avlDelete(t, k, st);
function avReplay(broken, st = { rotations: 0 }) { st.broken = broken; return avOps.reduce((t, o) => avApply(t, o, st), null); }
function avBreak() { const st = { rotations: 0 }; avT = avReplay(avBroken(), st); avMsg = avBroken() ? 'The same keys without rotations.' : 'The same keys with ' + st.rotations + ' rotation' + (st.rotations === 1 ? '' : 's') + '.'; avDraw(); }
function avNums() { return document.getElementById('avk').value.split(/[\s,]+/).filter(Boolean).map(Number); }
function avDo(op) {
    const ks = avNums();
    if (!ks.length || ks.some(k => !isFinite(k))) { document.getElementById('avout').textContent = 'Numbers only.'; return; }
    const st = { rotations: 0, broken: avBroken() }, before = avlSize(avT);
    for (const k of ks) {
        if (op === 'ins' && avlSize(avT) >= 63) { avMsg = 'The tree is full for drawing: 63 keys.'; avDraw(); return; }
        avOps.push([op, k]); avT = avApply(avT, [op, k], st);
    }
    avHot = ks[ks.length - 1];
    const changed = Math.abs(avlSize(avT) - before);
    avMsg = (op === 'ins' ? 'Inserted ' : 'Deleted ') + changed + ' key' + (changed === 1 ? '' : 's') + (st.broken ? ' without rotations.' : ' with ' + st.rotations + ' rotation' + (st.rotations === 1 ? '' : 's') + '.');
    avDraw();
}
function avPreset(kind) {
    avT = null; avOps = [];
    const ks = kind === 'sorted' ? Array.from({ length: 15 }, (_, i) => i + 1) : (() => { const s = new Set(); while (s.size < 15) s.add(1 + Math.floor(Math.random() * 99)); return [...s]; })();
    document.getElementById('avk').value = ks.join(' '); avDo('ins');
}
function avClear() { avT = null; avOps = []; avMsg = 'Empty tree.'; avDraw(); }
function avDraw() {
    const nodes = [], walk = (t, d) => { if (!t) return; walk(t.left, d + 1); nodes.push([t, d]); walk(t.right, d + 1); };
    walk(avT, 0);
    const n = nodes.length, W = 560, X = new Map(), Y = new Map(), Ht = avT ? avT.h : 0, down = Math.max(20, Math.min(50, 460 / Math.max(1, Ht)));
    nodes.forEach(([t, d], i) => { X.set(t, 20 + (i + 0.5) * (W - 40) / Math.max(1, n)); Y.set(t, 24 + d * down); });
    const Hpx = 24 + Ht * down;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + Hpx + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (const [t] of nodes) for (const c of [t.left, t.right]) if (c) svg += '<line x1="' + X.get(t) + '" y1="' + Y.get(t) + '" x2="' + X.get(c) + '" y2="' + Y.get(c) + '" stroke="black"/>';
    const r = n > 31 ? 9 : 13, fs = n > 31 ? 9 : 12;
    for (const [t] of nodes) {
        const b = avlH(t.left) - avlH(t.right), hot = t.key === avHot;
        svg += '<circle cx="' + X.get(t) + '" cy="' + Y.get(t) + '" r="' + r + '" fill="white" stroke="' + (hot ? 'red' : 'black') + '" stroke-width="' + (hot ? 2 : 1) + '"/><text x="' + X.get(t) + '" y="' + (Y.get(t) + 4) + '" text-anchor="middle" font-size="' + fs + '" fill="black">' + t.key + '</text>';
        svg += '<text x="' + (X.get(t) + r + 2) + '" y="' + (Y.get(t) - r + 2) + '" font-size="9" fill="gray">' + (b > 0 ? '+' + b : b) + '</text>';
    }
    document.getElementById('avfig').innerHTML = n ? svg + '</svg>' : '';
    document.getElementById('avout').textContent = avMsg + ' Size ' + n + ', height ' + Ht + (n ? ' (a perfect tree of ' + n + ' keys has height ' + Math.ceil(Math.log2(n + 1)) + '); median ' + avlKth(avT, (n - 1) >> 1) : '') + '.' +
        (n && avBroken() ? ' With rotations the height would be ' + avlH(avReplay(false)) + '.' : '');
}
'''
demo_html = r'''
<div id="demo">
  <label>keys <input id="avk" size="30" value="1 2 3 4 5 6 7"/></label>
  <button onClick="avDo('ins')">Insert</button>
  <button onClick="avDo('del')">Delete</button>
  <button onClick="avPreset('sorted')">1 to 15 in order</button>
  <button onClick="avPreset('random')">15 random</button>
  <button onClick="avClear()">Clear</button>
  BREAK_IT
  <div id="avfig"></div>
  <p id="avout"></p>
</div>'''.replace('BREAK_IT', break_it('avbreak', 'avBreak()', 'return rebalance(t)', 'return t'))
further = [
 '<li>An Algorithm for the Organization of Information - Adelson-Velsky and Landis (1962), Doklady Akademii Nauk SSSR 146, pages 263-266; English translation in Soviet Mathematics Doklady 3, pages 1259-1263.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1978.3">A Dichromatic Framework for Balanced Trees</a> - Guibas and Sedgewick (1978), red-black trees.</li>',
 '<li>The Art of Computer Programming, Volume 3: Sorting and Searching - Knuth (1973; second edition 1998), section 6.2.3, balanced trees and the height bound.</li>',
]
page('avl-tree/index.html', 'AVL Trees', body, 'cores/avl-tree.js', demo_js, demo_html, "avDo('ins');", further)
