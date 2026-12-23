import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Two emergency rooms merge, and each has a queue ordered by urgency.
Joining two binary heaps means building a new one from all the patients.
Two skew heaps join in $O(\log n)$ amortised time, by a walk down one
edge of each.</p>
<p>A skew heap is a priority queue in which every operation is a single
recursive <em>meld</em> of two heaps. Unlike a leftist heap it stores no
balance information at all. I'm fond of it because the balancing rule is "always swap the
children", which sounds like it shouldn't work.</p>

<h3 id="meld">Meld</h3>
<p>A skew heap is a binary tree in heap order: every node's key is at
most its children's keys. To meld two heaps, walk down their right
spines (red) in sorted order, the way a merge sort merges two lists,
and hang each heap's remaining right part below the other:</p>
<img src="img/meld.svg" alt="two skew heaps A and B with their right spines marked" style="display: block; width: 35%; margin: 2em auto;"/>
<p>The merged spine is $1, 2, 3, 7, 8$. The skew-heap twist is that at
every node on that path, after merging into its right child, the left
and right children are swapped. The visited nodes (blue) end up on the
left side:</p>
<img src="img/result.svg" alt="the melded heap with the visited path along the left" style="display: block; width: 35%; margin: 2em auto;"/>
<p>Insert is meld with a one-node heap. Delete-min removes the root and
melds its two children. There is nothing else to the structure.</p>

<h3 id="why-it-works">Why It Works</h3>
<p>Meld costs the length of the two right spines. A leftist heap keeps
those short by storing each node's distance to a missing child and
swapping only when needed. The skew heap swaps unconditionally, which
can make a right spine long, and a single meld can take $O(n)$ time.
Sleator and Tarjan showed the long paths pay for themselves.</p>
<p>Call a node <em>heavy</em> if its right subtree is bigger than its
left, and <em>light</em> otherwise. Follow a right spine down:</p>
<ul>
<li><b>Light nodes are few.</b> Below a light node the right side holds at most half of what is left, so a spine has at most $\log_2 n$ of them.</li>
<li><b>Heavy nodes are used up.</b> A meld makes the bigger right side bigger still, and then swaps it to the left. The node is light now.</li>
</ul>
<p>So a long walk is a walk past many heavy nodes, and it removes all of
them. A meld can create new ones only from the light nodes it passed, at
most $\log_2 n$ per spine. Heavy nodes can't be used up faster than they
are made, which bounds the amortised cost of a meld by $O(\log n)$. In
the language of amortised analysis, the potential is the number of heavy
nodes.</p>
<p>Measured over $65{,}536$ pushes followed by as many pops, the
average was $13.2$ recursive steps per operation for random keys and
$15.3$ for keys inserted in ascending order, against $\log_2 n = 16$.
Descending order costs almost nothing, since each new key becomes the
root.</p>
<p>The recursion can be as deep as the longest right spine, so
production versions meld top-down with a loop. The swap-everything rule
also makes skew heaps a natural fit for persistent, functional code,
where they appear as the textbook mergeable heap.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>meld(a, b) {
  if a is empty then return b
  if b is empty then return a
  if b.key < a.key then swap(a, b)
  let m = meld(a.right, b)
  a.right <- a.left
  a.left <- m
  return a
}

push(heap, key) = meld(heap, node(key))
pop(heap)       = (heap.key, meld(heap.left, heap.right))
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can push and pop keys or meld in a second random heap,
and watch the tree change shape. The counter shows the meld steps of
the last operation and the running average.</p>
'''
demo_js = ESC + r'''

let sh, shOps, shMsg;
function shReset() {
    sh = new SkewHeap(); shOps = 0;
    sh.root = new SkewNode(1); sh.root.left = new SkewNode(5); sh.root.right = new SkewNode(3); sh.root.right.left = new SkewNode(9); sh.root.right.right = new SkewNode(7);
    const B = new SkewHeap(); B.root = new SkewNode(2); B.root.left = new SkewNode(4); B.root.right = new SkewNode(8); B.size = 3; sh.size = 5;
    sh.meldWith(B); shOps = 1; shMsg = 'melded A and B from the figures'; shRender(sh.stats.steps);
}
function shAct(op) {
    const before = sh.stats.steps;
    if (op === 'push') { const k = parseInt(document.getElementById('shkey').value, 10); if (!Number.isFinite(k)) return; sh.push(k); shMsg = 'pushed ' + k; }
    else if (op === 'rand') { for (let i = 0; i < 10; i++) sh.push(Math.floor(Math.random() * 100)); shOps += 9; shMsg = 'pushed 10 random keys'; }
    else if (op === 'pop') { if (!sh.size) return; shMsg = 'popped ' + sh.pop(); }
    else if (op === 'meld') { const o = new SkewHeap(); for (let i = 0; i < 8; i++) o.push(Math.floor(Math.random() * 100)); const before2 = sh.stats.steps; sh.meldWith(o); shMsg = 'melded with a random 8-key heap'; shOps++; shRender(sh.stats.steps - before2); return; }
    shOps++; shRender(sh.stats.steps - before);
}
function shRender(last) {
    const nodes = [], edges = []; let x = 0, H = 0;
    const walk = (t, d) => { if (!t) return null; H = Math.max(H, d); const l = walk(t.left, d + 1); const me = { t, x: x++, d }; nodes.push(me); const r = walk(t.right, d + 1); if (l) edges.push([me, l]); if (r) edges.push([me, r]); return me; };
    walk(sh.root, 0);
    const W = 660, dx = Math.min(40, (W - 20) / Math.max(1, x)), dy = 40, R = Math.min(14, dx * 0.45);
    const px = m => 10 + m.x * dx + dx / 2, py = m => 20 + m.d * dy;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + H * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    edges.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    nodes.forEach(m => svg += '<circle cx="' + px(m) + '" cy="' + py(m) + '" r="' + R + '" fill="white" stroke="black"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="' + Math.max(8, R * 0.8) + '">' + m.t.key + '</text>');
    document.getElementById('sh').innerHTML = svg + '</svg><p>' + escapeHtml(shMsg) + '. ' + sh.size + ' keys, minimum ' + (sh.size ? sh.peek() : '-') + '. Last operation: ' + last + ' meld steps; average ' + (sh.stats.steps / Math.max(1, shOps)).toFixed(1) + ' over ' + shOps + ' operations.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>key <input type="number" id="shkey" value="6" style="width: 5em;" /></label>
  <button onClick="shAct('push')">Push</button>
  <button onClick="shAct('rand')">Push 10 random</button>
  <button onClick="shAct('pop')">Pop min</button>
  <button onClick="shAct('meld')">Meld random heap</button>
  <button onClick="shReset()">Reset</button>
  <div id="sh"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0215004">Self-Adjusting Heaps</a> - Sleator and Tarjan (1986), the paper that introduced skew heaps and their amortised analysis.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Skew_heap">Skew heap</a> - Wikipedia, with the top-down iterative meld.</li>',
]
page('skew-heap/index.html', 'Skew Heaps', body, 'cores/skew-heap.js', demo_js, demo_html, 'shReset();', further)
