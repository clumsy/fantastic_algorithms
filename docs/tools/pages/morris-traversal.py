import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A node of a binary tree knows its children but not its parent. So how
do you get back up when the left side is done? Usually you remember the
whole way, on a stack. Morris found out how to remember nothing.</p>
<p>His traversal visits the nodes of a
binary tree in order using $O(1)$ extra memory: no recursion and no
stack. The usual traversal remembers the path back to the root, which
takes memory proportional to the height, and on a tree that has
degenerated into a path that is $n$ nodes, enough to overflow a call
stack. Joseph Morris published the method in 1979. It borrows the right
links that the leaves and other nodes leave empty, uses them as signposts
back up, and removes every one of them before it finishes. I'm fond of it
because the tree itself becomes the stack, and is handed back unchanged.</p>

<h3 id="the-way-back-up">The Way Back Up</h3>
<p>In order means: the left subtree, then the node, then the right
subtree. After the left subtree of a node $v$ is done, the walk must
return to $v$, and the last node visited in that subtree is $v$'s
<em>in-order predecessor</em>, the rightmost node of the left subtree.
Its right link is always empty, since a right child would come after it.
So before going left from $v$, Morris points that empty link at $v$. The
borrowed link is called a <em>thread</em>:</p>
<img src="img/threads.svg" alt="a search tree of nine keys; on the way down to 1, nodes 5 and 1 got dashed red links back up to 6 and 3" style="display: block; width: 65%; margin: 2em auto;"/>
<p>The walk then needs only one pointer, <code>cur</code>. If
<code>cur</code> has no left child, visit it and follow its right link,
which is either a real child or a thread back up. Otherwise find the
rightmost node of its left subtree. If that node's right link is empty,
this is the first arrival at <code>cur</code>: make the thread and go
left. If it already points at <code>cur</code>, the left subtree is
done: remove the thread, visit <code>cur</code> and go right.</p>
<p>Take the smallest interesting tree, $2$ at the top with $1$ on its left
and $3$ on its right. At $2$, the last node of the left side is $1$, and
its right link is empty: tie it to $2$ and go left. At $1$ there is
nothing on the left, so visit it and follow the right link, which leads
back to $2$. This time the link from $1$ already points here. Remove it,
visit $2$, and go right to $3$. The order was $1, 2, 3$, and the tree is
as it was.</p>

<h3 id="why-its-linear">Why It's Linear</h3>
<p>The search for the predecessor looks expensive, since it walks down
a chain of right links from every node with a left child. But each such
chain belongs to one node and is walked exactly twice, once to make the
thread and once to find it again, and different nodes' chains don't
share edges. So all the searches together walk each edge at most twice,
and the whole traversal is $O(n)$. On random trees, the demo's code's
predecessor searches never took more than $2n$ steps in total.</p>
<p>Moving the visit to the moment the thread is made gives a preorder
traversal, also with $O(1)$ memory. The cost of the method is that the
tree is modified while it is walked, so another thread reading the same
tree at the same time would see a graph with cycles.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>morris_inorder(root) {
  cur <- root
  while cur is not empty {
    if cur.left is empty then { visit cur; cur <- cur.right; continue }
    pred <- cur.left
    while pred.right is not empty and pred.right != cur: pred <- pred.right
    if pred.right is empty then { pred.right <- cur; cur <- cur.left }     # thread
    else { pred.right <- empty; visit cur; cur <- cur.right }              # remove it
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the traversal of a random search tree. The current node
is blue, the node being visited red, the threads are dashed red, and the
output grows underneath.</p>
'''
demo_js = ESC + r'''

const MO_CODE = ['cur <- root', 'while cur: no left child? visit cur, go right', '  else pred <- rightmost of cur.left', '    pred.right empty: thread it to cur, go left', '    thread found: remove it, visit cur, go right', 'done, and the tree is unchanged'];
let moPlayer = null, moRoot = null;
function moDraw(f) {
    const pos = new Map(); let col = 0, maxD = 0;
    const place = (t, d) => { if (!t) return; place(t.left, d + 1); pos.set(t.key, [col++, d]); maxD = Math.max(maxD, d); place(t.right, d + 1); };
    place(moRoot, 0);
    const DX = Math.min(44, 640 / Math.max(1, col)), DY = 54, X0 = 22, Y0 = 20, X = k => X0 + pos.get(k)[0] * DX, Y = k => Y0 + pos.get(k)[1] * DY;
    const W = X0 * 2 + (col - 1) * DX, H = Y0 + maxD * DY + 56;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the tree, its threads and the output">';
    svg += '<defs><marker id="moarrow" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="red"/></marker></defs>';
    const edges = t => { if (!t) return; for (const k of [t.left, t.right]) if (k) svg += '<line x1="' + X(t.key) + '" y1="' + Y(t.key) + '" x2="' + X(k.key) + '" y2="' + Y(k.key) + '" stroke="#999999"/>'; edges(t.left); edges(t.right); };
    edges(moRoot);
    f.threads.forEach(([a, b]) => { const x1 = X(a) + 12, y1 = Y(a) - 4, x2 = X(b) + 9, y2 = Y(b) + 11; svg += '<path d="M' + x1 + ',' + y1 + ' C' + (x1 + 30) + ',' + (y1 - 16) + ' ' + (x2 + 24) + ',' + (y2 + 24) + ' ' + x2 + ',' + y2 + '" fill="none" stroke="red" stroke-dasharray="4,3" stroke-width="1.5" marker-end="url(#moarrow)"/>'; });
    pos.forEach((_, k) => {
        const col = k === f.visit ? 'red' : k === f.cur ? 'blue' : k === f.pred ? 'darkorange' : 'black';
        svg += '<circle cx="' + X(k) + '" cy="' + Y(k) + '" r="13" fill="white" stroke="' + col + '" stroke-width="' + (col === 'black' ? 1 : 2.5) + '"/><text x="' + X(k) + '" y="' + (Y(k) + 5) + '" text-anchor="middle" font-size="13">' + k + '</text>';
    });
    svg += '<text x="4" y="' + (H - 12) + '" font-size="13" fill="gray">visited: </text><text x="64" y="' + (H - 12) + '" font-size="14">' + f.out.join(' ') + '</text>';
    return svg + '</svg>';
}
function moRandom(n) {
    const keys = [];
    while (keys.length < n) { const k = 1 + Math.floor(Math.random() * 99); if (!keys.includes(k)) keys.push(k); }
    moRoot = bstFromKeys(keys);
    if (!moPlayer) moPlayer = new Player(document.getElementById('moplayer'), { code: MO_CODE, frames: [], draw: moDraw });
    moPlayer.load(morrisSteps(moRoot));
    const st = { steps: 0 }; let h = 0; const height = (t, d) => { if (t) { h = Math.max(h, d); height(t.left, d + 1); height(t.right, d + 1); } }; height(moRoot, 1);
    morrisInorder(moRoot, () => {}, st);
    document.getElementById('monote').textContent = n + ' nodes, height ' + h + ': a stack-based traversal would hold up to ' + h + ' nodes; Morris keeps one pointer and made ' + st.steps + ' predecessor steps in all (at most 2n = ' + 2 * n + ').';
}
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <button onClick="moRandom(9)">Small tree</button>
  <button onClick="moRandom(15)">Bigger tree</button>
  <div id="moplayer"></div>
  <p id="monote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(79)90068-1">Traversing Binary Trees Simply and Cheaply</a> - Morris (1979), the original note.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Threaded_binary_tree">Threaded binary tree</a> - Wikipedia, trees that keep such links permanently.</li>',
 '<li><a href="../splay-tree/index.html">Splay Trees</a> - another tree algorithm that rewires links as it goes.</li>',
]
page('morris-traversal/index.html', 'Morris Tree Traversal', body, 'cores/morris-traversal.js', demo_js, demo_html, 'moRandom(9);', further)
