import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Type one letter at the start of a megabyte of text. An ordinary
string moves a million letters over to make room for it. A rope moves
none of them. It changes a few links.</p>
<p>A rope stores a long string as a binary
tree of short strings. Concatenation becomes $O(1)$ node creation, and
inserting or deleting in the middle of a megabyte of text costs
$O(\log n)$ instead of a copy of everything after the cursor. Text
editors and the string type of several garbage-collected languages use
them. I'm fond of ropes because one small integer per node is enough to
turn a tree of fragments back into an indexable string.</p>

<h3 id="the-tree">The Tree</h3>
<p>Leaves hold the text. Each internal node holds its <em>weight</em>,
the length of the text in its left subtree. It's a signpost at a fork:
"this many letters to the left". Reading the leaves left to
right gives the string. Here is "Hello_my_name_is_Simon", length $22$,
in four leaves:</p>
<img src="img/tree.svg" alt="a rope of four leaves with weights 11, 5 and 5" style="display: block; width: 50%; margin: 2em auto;"/>
<p>To find character $12$, compare with the root's weight: $12 \geq
11$, so go right with $12 - 11 = 1$. At the next node $1 < 5$, so go
left, landing on leaf "me_is", whose character $1$ is "e". The walk
(red) takes one comparison per level.</p>

<h3 id="split-and-concat">Split and Concat</h3>
<p>Two operations do all the work. <em>Concat</em> makes a new node
with the two ropes as children; its weight is the left rope's length.
<em>Split</em> at position $i$ walks the same path as the lookup,
cutting the leaf it lands in, and reassembles the pieces left of the
path into one rope and the pieces right of it into another. Both touch
$O(\text{depth})$ nodes.</p>
<p>Everything else is built from them:</p>
<pre><code>insert(i, s) = concat(concat(left, s), right)   where left, right = split(i)
delete(i, j) = concat(left, right')             where left, _ = split(i)
                                                  and right' = split(j) right part
</code></pre>
<p>Nodes are never modified in place, so the old rope stays valid after
an edit. Undo is free: keep the old root.</p>

<h3 id="balance">Balance</h3>
<p>Appending one character at a time builds a tree that leans
to one side, like a linked list, and lookups degrade to linear. Boehm, Atkinson and Plass call a
rope of depth $d$ balanced when its length is at least $F_{d+2}$, the
$(d+2)$-th Fibonacci number. That keeps the depth below about $1.44
\log_2 n$, as in an AVL tree. When an edit breaks the condition, the
rope is rebuilt from its leaves into a balanced tree. The rebuild costs
$O(n)$, but each one is preceded by many cheap edits. In the demo,
appending $4{,}000$ single characters ends at depth $10$.</p>
<p>Two practical details from the paper: short leaves are merged on
concat, so a rope does not degrade into one node per character, and the
leaves can be shared between many ropes, since none is ever
changed.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>char_at(node, i) {
  while node is not a leaf {
    if i < node.weight then node <- node.left
    else { i <- i - node.weight; node <- node.right }
  }
  return node.text[i]
}

split(node, i) {
  if node is a leaf then return (leaf(text[0..i)), leaf(text[i..]))
  if i < node.weight {
    let (a, b) = split(node.left, i)
    return (a, concat(b, node.right))
  }
  if i > node.weight {
    let (a, b) = split(node.right, i - node.weight)
    return (concat(node.left, a), b)
  }
  return (node.left, node.right)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can insert text at a position or delete a range, and watch
the tree. Leaves hold at most $8$ characters here so the structure
stays visible.</p>
'''
demo_js = ESC + r'''

let rope = Rope.from('Hello_my_name_is_Simon'), ropeMsg = 'the rope from the figure';
function num(id) { return parseInt(document.getElementById(id).value, 10) || 0; }
function ropeAct(op) {
    const n = rope.length;
    if (op === 'ins') { const i = Math.max(0, Math.min(n, num('pos'))), s = document.getElementById('txt').value; rope = rope.insert(i, s); ropeMsg = 'inserted "' + s + '" at ' + i; }
    else if (op === 'del') { const i = Math.max(0, Math.min(n, num('pos'))), j = Math.max(i, Math.min(n, i + num('cnt'))); rope = rope.remove(i, j); ropeMsg = 'deleted [' + i + ', ' + j + ')'; }
    else if (op === 'app') { for (let k = 0; k < 1000; k++) rope = rope.insert(rope.length, 'x'); ropeMsg = 'appended 1000 single characters'; }
    else { rope = Rope.from('Hello_my_name_is_Simon'); ropeMsg = 'reset'; }
    ropeRender();
}
function ropeRender() {
    const nodes = [], edges = []; let x = 0;
    const walk = (t, d) => {
        if (t.text !== null) { const me = { t, x: x++, d }; nodes.push(me); return me; }
        const l = walk(t.left, d + 1), r = walk(t.right, d + 1), me = { t, x: (l.x + r.x) / 2, d };
        nodes.push(me); edges.push([me, l], [me, r]); return me;
    };
    const out = document.getElementById('rope');
    const info = '<p>' + escapeHtml(ropeMsg) + '. Length ' + rope.length + ', depth ' + rope.depth + ', ' + rope.leaves().length + ' leaves.</p>';
    if (rope.length > 400) { out.innerHTML = info + '<p>(too large to draw)</p>'; return; }
    walk(rope, 0);
    const leaves = x, W = 660, dx = Math.min(72, (W - 20) / Math.max(1, leaves)), dy = 44;
    const px = m => 10 + m.x * dx + dx / 2, py = m => 20 + m.d * dy, fs = Math.min(12, dx / 6);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (40 + rope.depth * dy) + '" width="100%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    edges.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    nodes.forEach(m => {
        if (m.t.text !== null) svg += '<rect x="' + (px(m) - dx * 0.46) + '" y="' + (py(m) - 10) + '" width="' + dx * 0.92 + '" height="20" rx="5" fill="white" stroke="black"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="' + fs + '">' + escapeHtml(m.t.text) + '</text>';
        else svg += '<circle cx="' + px(m) + '" cy="' + py(m) + '" r="13" fill="white" stroke="black"/><text x="' + px(m) + '" y="' + (py(m) + 4) + '" text-anchor="middle" font-size="12">' + m.t.weight + '</text>';
    });
    out.innerHTML = svg + '</svg>' + info + '<p style="font-family: monospace; word-break: break-all;">' + escapeHtml(rope.toString()) + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>position <input type="number" id="pos" value="9" style="width: 5em;" /></label>
  <label>text <input type="text" id="txt" value="full_" size="10" /></label>
  <button onClick="ropeAct('ins')">Insert</button>
  <label>count <input type="number" id="cnt" value="5" style="width: 4em;" /></label>
  <button onClick="ropeAct('del')">Delete</button>
  <button onClick="ropeAct('app')">Append 1000 chars</button>
  <button onClick="ropeAct('reset')">Reset</button>
  <div id="rope"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/spe.4380251203">Ropes: An Alternative to Strings</a> - Boehm, Atkinson and Plass (1995), the paper that introduced the structure and the Fibonacci balance rule.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Rope_(data_structure)">Rope (data structure)</a> - Wikipedia, with complexity comparisons against flat strings.</li>',
]
page('rope/index.html', 'Ropes', body, 'cores/rope.js', demo_js, demo_html, 'ropeRender();', further)
