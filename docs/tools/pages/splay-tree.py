import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC, DOCS
import re


def native(name):                 # draw both trees at the same scale: use the SVG's own width
    return float(re.search(r'width="([\d.]+)pt"', open(os.path.join(DOCS, "splay-tree", "img", f"{name}.svg")).read()).group(1))


def pair(a, b, alt_a, alt_b):
    return ('<div style="display: flex; flex-wrap: wrap; justify-content: center; align-items: center; gap: 1em 3em; margin: 2em auto;">'
            f'<img src="img/{a}.svg" alt="{alt_a}" style="width: {native(a):.0f}pt;"/><span>→</span>'
            f'<img src="img/{b}.svg" alt="{alt_b}" style="width: {native(b):.0f}pt;"/></div>')
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A balanced search tree over a thousand keys can take ten steps for a
lookup, even if you ask for the same four keys all day. A splay tree
gets those four down to two or three steps each. Nobody tells it which
keys are popular, and it keeps no count.</p>
<p>Splay trees are binary search trees that keep no balance information
either. Every access moves the found key to the root by a particular
sequence of rotations. The tree can become a long path, yet any sequence
of $m$ operations on $n$ keys costs $O((m + n) \log n)$. I'm fond of splay trees because the analysis
rests on one rotation order that looks arbitrary and turns out to be
the whole trick.</p>

<h3 id="splaying">Splaying</h3>
<p>Rotating the accessed node $x$ up one level at a time brings it to
the root, but leaves the rest of the path as long as before. Splaying
instead looks two levels up, at $x$'s parent $y$ and grandparent $z$.
When $x$ and $y$ are both left children (or both right), the
<em>zig-zig</em> step rotates $y$ over $z$ first, then $x$ over $y$:</p>
''' + pair('zigzig-before', 'zigzig-after', 'x, a left child of y, a left child of z', 'x at the top with y and z down its right side') + r'''
<p>When $x$ is a right child and $y$ a left child (or the mirror
image), the <em>zig-zag</em> step rotates $x$ over $y$ and then over
$z$, which leaves $y$ and $z$ as its two children:</p>
''' + pair('zigzag-before', 'zigzag-after', 'x, a right child of y, a left child of z', 'x at the top with children y and z') + r'''
<p>Subtrees $A$ to $D$ keep their left-to-right order, so the result is
still a search tree. If $x$ ends one level below the root, a single
rotation (<em>zig</em>) finishes the job.</p>
<p>The rotation order in zig-zig matters. Rotating the grandparent first
roughly halves the depth of every node on the access path. Inserting
$1$ to $1023$ in order builds a path of depth $1022$. Accessing $1$
takes $1022$ rotations, after which key $512$ sits at depth $256$
instead of $511$ and key $1023$ at depth $2$. The next accesses are
cheaper. Rotating bottom-up one level at a time would leave the path
nearly as deep as before.</p>

<h3 id="operations">Operations</h3>
<p>Search splays the key, or the last node on its search path if it is
absent, and checks the root. Insert splays the key and makes the new
node the root, with the old root's two halves as children. Delete
splays the key, then splays the same key in the left subtree, which
brings the maximum of the left subtree up with no right child, and
attaches the right subtree there.</p>

<h3 id="why-it-works">Why It Works</h3>
<p>Sleator and Tarjan give each node a weight and define the potential
as the sum of $\log_2$ of the subtree weights. It measures how untidy
the tree is: a long path has a large potential, a balanced tree a small
one. An access deep down is slow, but it tidies the tree so much that
the drop in potential pays for it.</p>
<p>In numbers, a splay to the root
costs at most $3(\log_2 W - \log_2 w_x) + 1$ amortised rotations,
where $W$ is the total weight and $w_x$ is $x$'s weight. With unit
weights that is $O(\log n)$. Choosing weights by access frequency
shows that a splay tree is within a constant factor of the best
<em>static</em> tree for any access distribution, even though it never
counts anything. In the demo's tree of $1023$ keys, random accesses
cost $11.6$ rotations each, and cycling through $4$ hot keys
costs $2.5$.</p>
<p>The drawbacks are that every read is also a write, which makes splay
trees awkward to share between threads, and that one access can cost
$O(n)$. Their strongest use is as a building block: link-cut trees and
many rope and range-query implementations splay internally.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>splay(t, key) {                        # returns the new root
  if t is empty or t.key = key then return t
  if key < t.key {
    if t.left is empty then return t
    if key < t.left.key {              # zig-zig
      t.left.left <- splay(t.left.left, key)
      t <- rotate_right(t)
    } else if key > t.left.key {       # zig-zag
      t.left.right <- splay(t.left.right, key)
      if t.left.right then t.left <- rotate_left(t.left)
    }
    return t.left ? rotate_right(t) : t
  }
  ... mirror image for key > t.key
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can access, insert and delete keys. The accessed key comes
to the root (red); the counter shows how many rotations it took. Try
inserting $1$ to $31$ in order and then accessing $1$.</p>
'''
demo_js = ESC + r'''

let sp, spLast = null, spMsg = '';
function spReset() { sp = new SplayTree(); [50, 30, 70, 20, 40, 60, 80, 10, 25, 35, 45].forEach(k => sp.insert(k)); sp.rotations = 0; spLast = null; spMsg = 'a tree of 11 keys'; spRender(0); }
function spAct(op) {
    const k = parseInt(document.getElementById('spkey').value, 10), r0 = sp.rotations;
    if (op === 'seq') { sp = new SplayTree(); for (let i = 1; i <= 31; i++) sp.insert(i); spLast = 31; spMsg = 'inserted 1 to 31 in order'; spRender(sp.rotations); return; }
    if (!Number.isFinite(k)) return;
    if (op === 'find') spMsg = sp.has(k) ? 'found ' + k : k + ' is absent; its search path ended at ' + (sp.root ? sp.root.key : '-');
    else if (op === 'ins') spMsg = sp.insert(k) ? 'inserted ' + k : k + ' is already present';
    else spMsg = sp.delete(k) ? 'deleted ' + k : k + ' is absent';
    spLast = sp.root ? sp.root.key : null;
    spRender(sp.rotations - r0);
}
function spRender(rot) {
    const nodes = [], edges = []; let x = 0, H = 0;
    const walk = (t, d) => { if (!t) return null; H = Math.max(H, d); const l = walk(t.left, d + 1); const me = { t, x: x++, d }; nodes.push(me); const r = walk(t.right, d + 1); if (l) edges.push([me, l]); if (r) edges.push([me, r]); return me; };
    walk(sp.root, 0);
    const W = 660, dx = Math.min(40, (W - 20) / Math.max(1, x)), dy = Math.min(40, 600 / Math.max(1, H)), R = Math.min(14, dx * 0.45, dy * 0.4);
    const px = m => 10 + m.x * dx + dx / 2, py = m => 20 + m.d * dy;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    edges.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    nodes.forEach(m => { const hl = m.t.key === spLast, c = hl ? 'red' : 'black';
        svg += '<circle cx="' + px(m) + '" cy="' + py(m) + '" r="' + R + '" fill="white" stroke="' + c + '" stroke-width="' + (hl ? 2 : 1) + '"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="' + Math.max(7, R * 0.8) + '" fill="' + c + '">' + m.t.key + '</text>'; });
    document.getElementById('sp').innerHTML = svg + '</svg><p>' + escapeHtml(spMsg) + '. ' + rot + ' rotations; ' + x + ' keys, height ' + H + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>key <input type="number" id="spkey" value="35" style="width: 5em;" /></label>
  <button onClick="spAct('find')">Access</button>
  <button onClick="spAct('ins')">Insert</button>
  <button onClick="spAct('del')">Delete</button>
  <button onClick="spAct('seq')">Insert 1..31 in order</button>
  <button onClick="spReset()">Reset</button>
  <div id="sp"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/3828.3835">Self-Adjusting Binary Search Trees</a> - Sleator and Tarjan (1985), the original paper with the access lemma and the static optimality theorem.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Splay_tree">Splay tree</a> - Wikipedia, including the dynamic optimality conjecture, still open.</li>',
]
page('splay-tree/index.html', 'Splay Trees', body, 'cores/splay-tree.js', demo_js, demo_html, 'spReset();', further)
