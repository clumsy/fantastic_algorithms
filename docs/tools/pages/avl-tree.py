import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from breakit import break_it
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Put $10{,}000$ words into a plain search tree in alphabetical order, and each new word goes to the right of the one before. You get a chain, and to
find the last word you walk past all the others. An AVL tree holds the same words, and no search takes more than $14$ steps.</p>
<p>You need such a tree when words come and go all the time and you still want them in order. Then you can ask for the next one, for all between two others, or
for the tenth. The sorted maps of C++ and Java are close relatives of it.</p>
<p>Georgy Adelson-Velsky and Evgenii Landis published it in 1962. It was the first tree that keeps itself in balance.</p>
<p>I like it because its rule fits in one line, and a single small move is enough to keep it.</p>

<h3 id="search-trees-and-their-height">Seven Keys in Order</h3>
<p>In a search tree everything smaller is on the left and everything larger is on the right. So at each step you know which way to go, and a search takes as many steps
as the tree has levels.</p>
<p>Now put in $1, 2, 3$ and so on up to $7$. In a plain tree each one goes below the last. An AVL tree has one more rule. <b>At every key the two sides may differ by at
most one level.</b> When the $3$ comes, the $1$ has two levels on its right and none on its left. So the $2$ is lifted up and takes its place:</p>
<table class="steps">
<thead><tr><th>comes</th><th>goes up</th><th>at the top</th><th>levels</th></tr></thead>
<tbody>
<tr><td>1</td><td></td><td>1</td><td>1</td></tr>
<tr><td>2</td><td></td><td>1</td><td>2</td></tr>
<tr><td>3</td><td>2</td><td>2</td><td>2</td></tr>
<tr><td>4</td><td></td><td>2</td><td>3</td></tr>
<tr><td>5</td><td>4</td><td>2</td><td>3</td></tr>
<tr><td>6</td><td>4</td><td>4</td><td>3</td></tr>
<tr><td>7</td><td>6</td><td>4</td><td class="result">3</td></tr>
</tbody>
</table>
<p>Four small moves, and in the end there are three levels and not seven:</p>
<img src="img/sorted.svg" alt="keys 1 to 7 inserted in order: a plain search tree becomes a path of height 7, while the AVL tree is perfect, with 4 at the root, 2 and 6 below it, and 1, 3, 5, 7 as leaves, after 4 rotations" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="rotations">Lifting a Key</h3>
<p>The move is called a rotation. In the picture $y$ goes up and $x$ goes down. What stood between them, the part $B$, changes sides:</p>
<img src="img/rotation.svg" alt="a right rotation at x: before, x has left child y with subtrees A and B, and right subtree C; after, y is on top with left subtree A and right child x, which has subtrees B and C. A left rotation at y undoes it" style="display: block; width: 85%; margin: 2em auto;"/>
<p><b>The order stays the same.</b> Read both trees from left to right, and you get $A, y, B, x, C$ each time. Only who is above whom has changed. And it
costs the same few steps, however large the three parts are.</p>
<p><b>When do you do it?</b> Every key remembers how many levels are below it. After putting something in, walk back up and count again. Where one side has
two levels more than the other, lift the key on that side.</p>

<h3 id="the-key-in-the-middle">When One Move Isn't Enough</h3>
<p>Put in $1$, then $3$, then $2$. The right side of the $1$ is too tall again. But if you lift the $3$, the $2$ changes sides and hangs below the $1$, and now the
left side is too tall.</p>
<p><b>First bring it to the outside.</b> Lift the $2$ above the $3$, and then above the $1$. Now $2$ is at the top. This is a double rotation. You need it whenever the
extra level is on the inside.</p>
<p>After putting a key in, one move or one double move is always enough. After taking one out, you may need one on every level.</p>

<h3 id="how-tall-can-it-get">How Tall Can It Get?</h3>
<p>The rule allows a little slack, so the tree isn't always perfect. How bad can it be? Build the thinnest tree that is still allowed. For three levels you need four
keys. For four levels take the thinnest ones with three and with two levels and a key on top, $4 + 2 + 1 = 7$ keys. Then it goes on with $12$, $20$ and $33$.</p>
<p>These numbers grow almost like the Fibonacci numbers. So the tree can never have more than $1.44$ times as many levels as a perfect one. For a million
keys a perfect tree has $20$ levels, and an AVL tree at most $28$. In general it has $O(\log n)$.</p>

<h3 id="more-than-a-set">Which One Is the Tenth?</h3>
<p>A key can remember more than its levels. Let it remember how many keys are below it. Then you find the tenth one in a few steps. If there are six on the left, it isn't
there, and you look for the third on the right.</p>
<p>In the same way you can count how many keys are smaller than some number. And if every key remembers the latest end of the intervals below it, you have an
<a href="../interval-tree/index.html">Interval Tree</a>.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>A tree like this is the right thing when keys come and go and the order matters. Otherwise something simpler will do:</p>
<ul>
<li><b>The keys never change.</b> Take a sorted list and <a href="../binary-search/index.html">Binary Search</a>. It is smaller and faster.</li>
<li><b>You don't need any order.</b> Take a hash table.</li>
<li><b>You search a lot and change little.</b> An AVL tree is good at that. Red-black trees are a little taller and move a little less, and most libraries have
them.</li>
<li><b>You want simple code.</b> <a href="../treap/index.html">Treaps</a> and <a href="../skip-list/index.html">Skip Lists</a> throw dice and need no
counting. <a href="../splay-tree/index.html">Splay Trees</a> lift whatever you have just looked for.</li>
</ul>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>insert(t, key) {
  if t is empty: return a new key with one level
  if key &lt; t.key: t.left <- insert(t.left, key)
  if key > t.key: t.right <- insert(t.right, key)
  return repair(t)
}

repair(t) {
  t.levels <- 1 + the larger of its two sides
  if the left side has 2 levels more {
    y <- t.left
    # the extra level is on the inside
    if y.right is taller than y.left {
      t.left <- lift_right(y)
    }
    return lift_left(t)
  }
  # the same the other way round for the right side
  return t
}

# the left key y goes up, and x goes down
lift_left(x) {
  y <- x.left
  x.left <- y.right
  y.right <- x
  count the levels of x, then of y
  return y
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Put keys in and take them out. The small numbers say how many levels the left side has more than the right one.</p>
<p>Then <em>break it</em>: do everything as before, but never lift a key. What will the tree look like when the keys come in order? And how
much is lost when they come in random order?</p>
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
    document.getElementById('avout').textContent = avMsg + ' Keys: ' + n + ', levels: ' + Ht + (n ? ' (a perfect tree with ' + n + ' keys has ' + Math.ceil(Math.log2(n + 1)) + '); the key in the middle is ' + avlKth(avT, (n - 1) >> 1) : '') + '.' +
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
