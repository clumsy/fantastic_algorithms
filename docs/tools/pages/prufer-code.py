import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In how many ways can you join four towns with three roads so that you
can get from any one to any other? In $16$. Five towns and four roads give
$125$ ways, six towns $1296$. These are $4^2$, $5^3$ and $6^4$. Such a neat
pattern asks for a reason.</p>
<p>Prüfer codes give one. They turn a tree on $n$ labelled
vertices into a sequence of $n - 2$ labels and back, with every sequence
giving exactly one tree. That one-to-one correspondence proves Cayley's
formula, that there are $n^{n-2}$ labelled trees on $n$ vertices,
and it is practical too: a tree is stored or sent compactly, a uniformly
random tree is just a uniformly random sequence, and counting trees with
given degrees becomes counting sequences, since each vertex appears in
the code exactly one time less than its degree. Prüfer published the
code in 1918. I like it because peeling leaves one at a time and writing
down where each was attached loses nothing at all.</p>

<h3 id="encoding">Encoding</h3>
<p>Take the leaf with the smallest label, write down the label of its only
neighbour, and remove the leaf. Repeat until two vertices are left. The
$n - 2$ labels written down are the code. A vertex is written once for
each neighbour removed before it, so it appears $\deg(v) - 1$ times, and
leaves never appear. A min-heap of the current leaves makes this
$O(n \log n)$; a pointer sweep over the labels gets $O(n)$.</p>
<img src="img/steps.svg" alt="an eight-vertex tree; the vertices 0, 2, 4, 3, 5 and 1 are removed in that order as the smallest leaf each time, labelled by step, and their neighbours 1, 3, 3, 6, 1, 6 form the Prüfer code; vertices 6 and 7 remain" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="decoding">Decoding</h3>
<p>The code says how many times each vertex appears, and so every
vertex's degree: one more than its count. The vertices that do not
appear are the leaves of the original tree, and the smallest of them was
the first one removed, attached to the first label of the code. Join
them, decrease that label's remaining degree, and if it has dropped to
one it has become a leaf. Repeat with the next label of the code. The
last two vertices with degree one are joined to finish.</p>
<p>In the code $1, 3, 3, 6, 1, 6$ of the figure, the labels
$0, 2, 4, 5, 7$ are missing. The smallest is $0$, so join it to $1$. Then
$2$ goes to $3$, and $4$ goes to $3$. Now $3$ doesn't come up again, so it
is a leaf itself, and as the smallest one it goes to $6$. And so on.</p>
<p>Each step
reconstructs exactly the leaf the encoder removed at the same step, which
is why the two procedures are inverse to each other, and why every one of
the $n^{n-2}$ sequences gives a different tree. The tests check this for
every sequence up to $n = 7$ and round trip random trees with $3000$
vertices.</p>
<p>A consequence: a uniformly random tree on $n$ vertices has about $n/e$
leaves, since a leaf is a label missing from $n - 2$ independent uniform
choices, which happens with probability $(1 - 1/n)^{n-2} \approx 1/e$.
On $2000$ random trees with $200$ vertices the average was $74.0$.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>André Joyal found a proof of Cayley's formula in 1981 that draws a
picture instead of peeling leaves. There are $n^n$ functions $f$ from the
vertices to themselves. Draw each one as arrows $v \to f(v)$: every vertex
has one arrow out, so the picture is a few cycles with trees hanging into
them. Now list the vertices that lie on cycles in sorted order, here
$1, 3, 4, 6$, and write their images $f(1), f(3), f(4), f(6) = 4, 3, 6, 1$
as a path. Every other vertex keeps its arrow as an edge. The result is a
tree with a marked start and a marked end, the two ends of the path. Going
back is just as easy: the path from start to end lists the images, and
sorting its labels says which vertex each image belongs to. So functions
and trees with a start and an end are in one-to-one correspondence. There
are $n^2$ ways to choose the start and the end, so the number of trees is
$n^n / n^2 = n^{n-2}$:</p>
<img src="img/joyal.svg" alt="left: the function 0 to 1, 1 to 4, 2 to 3, 3 to 3, 4 to 6, 5 to 4, 6 to 1, 7 to 5 as arrows, with the cycles 1, 4, 6 and the loop at 3 in red; right: the tree it becomes, with the path 4, 3, 6, 1 in red from start to end and the vertices 5, 7, 2 and 0 hanging off it" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>encode(tree) {
  leaves <- min-heap of the degree-1 vertices
  repeat n - 2 times {
    v <- pop smallest leaf; u <- its neighbour
    output u; remove v; if deg(u) = 1: push u
  }
}
decode(code) {
  deg(v) <- 1 + number of times v appears in code
  leaves <- min-heap of the vertices with deg 1
  for u in code { v <- pop smallest leaf; add edge v-u; deg(u) <- deg(u) - 1; if deg(u) = 1: push u }
  add an edge between the last two leaves
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a code, any $n - 2$ numbers from $0$ to $n - 1$, and see its
tree; or draw a random tree, which is just a random code. The encoder
then reads the code back from the tree.</p>
'''
demo_js = ESC + r'''

function pfDraw(n, E, seq) {
    // a simple layered drawing: breadth-first from the vertex with the largest degree
    const adj = Array.from({ length: n }, () => []); E.forEach(([a, b]) => { adj[a].push(b); adj[b].push(a); });
    let root = 0; for (let v = 1; v < n; v++) if (adj[v].length > adj[root].length) root = v;
    const depth = new Array(n).fill(-1), order = [root], par = new Array(n).fill(-1); depth[root] = 0;
    for (let i = 0; i < order.length; i++) for (const w of adj[order[i]]) if (depth[w] < 0) { depth[w] = depth[order[i]] + 1; par[w] = order[i]; order.push(w); }
    const kids = Array.from({ length: n }, () => []); for (const v of order) if (par[v] >= 0) kids[par[v]].push(v);
    const X = new Array(n); let c = 0;
    const place = v => { if (!kids[v].length) { X[v] = c++; return; } kids[v].forEach(place); X[v] = (X[kids[v][0]] + X[kids[v][kids[v].length - 1]]) / 2; };
    place(root);
    const maxD = Math.max(...depth), px = v => 20 + X[v] / Math.max(1, c - 1) * 440, py = v => 20 + depth[v] * (220 / Math.max(1, maxD));
    let svg = '<svg viewBox="0 0 480 260" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the tree">';
    E.forEach(([a, b]) => svg += '<line x1="' + px(a) + '" y1="' + py(a) + '" x2="' + px(b) + '" y2="' + py(b) + '" stroke="black"/>');
    const r = n > 30 ? 6 : 12;
    for (let v = 0; v < n; v++) svg += '<circle cx="' + px(v) + '" cy="' + py(v) + '" r="' + r + '" fill="' + (adj[v].length === 1 ? '#dde6ff' : 'white') + '" stroke="black"/>' + (n <= 30 ? '<text x="' + px(v) + '" y="' + (py(v) + 4) + '" text-anchor="middle" font-size="12">' + v + '</text>' : '');
    document.getElementById('pffig').innerHTML = svg + '</svg>';
}
function pfFromCode() {
    const out = document.getElementById('pfnote');
    try {
        const seq = document.getElementById('pfc').value.split(/[\s,]+/).filter(Boolean).map(Number), n = seq.length + 2;
        if (seq.some(v => !Number.isInteger(v) || v < 0 || v >= n)) throw new Error('a code of length ' + (n - 2) + ' uses the labels 0 to ' + (n - 1));
        const E = decode(seq, n), back = encode(n, E);
        pfDraw(n, E, seq);
        const leaves = Array.from({ length: n }, (_, v) => v).filter(v => !seq.includes(v));
        out.innerHTML = n + ' vertices; the leaves (blue) are the labels missing from the code: ' + leaves.join(', ') + '. Encoding the tree gives back ' + back.join(', ') + (JSON.stringify(back) === JSON.stringify(seq) ? ', the same code.' : ', which DIFFERS.') + ' There are ' + n + '<sup>' + (n - 2) + '</sup> = ' + (BigInt(n) ** BigInt(n - 2)).toLocaleString('en') + ' trees on ' + n + ' vertices.';
    } catch (e) { out.textContent = String(e.message || e); }
}
function pfRandom() { const n = +document.getElementById('pfn').value; document.getElementById('pfc').value = Array.from({ length: n - 2 }, () => Math.floor(Math.random() * n)).join(', '); pfFromCode(); }
'''
demo_html = r'''
<div id="demo">
  <p><label>code <input id="pfc" value="1, 3, 3, 6, 1, 6" size="30" onchange="pfFromCode()" /></label> <button onClick="pfFromCode()">Decode</button></p>
  <p><label>random tree on <select id="pfn"><option>8</option><option selected>14</option><option>30</option><option>80</option></select> vertices</label> <button onClick="pfRandom()">Random</button></p>
  <div id="pffig"></div>
  <p id="pfnote"></p>
</div>'''
further = [
 '<li>Neuer Beweis eines Satzes über Permutationen - Heinz Prüfer, Archiv der Mathematik und Physik 27 (1918), the code and Cayley\'s formula.</li>',
 '<li><a href="../wilson/index.html">Wilson\'s Algorithm</a> - uniform spanning trees of any graph, not just of the complete one.</li>',
]
page('prufer-code/index.html', 'Prüfer Codes', body, 'cores/prufer-code.js', demo_js, demo_html, 'pfFromCode();', further)
