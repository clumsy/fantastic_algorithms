import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Eight people sit at a round table. All of them shake hands at the same
time, in pairs, and no arms may cross. In how many ways can they do it? In
$14$. In how many ways can you nest four pairs of brackets? Also $14$. And
cut a hexagon into triangles? $14$ again. These must be the same question in
different clothes.</p>
<p>This post describes the Catalan numbers
$$C_n = \frac{1}{n+1}\binom{2n}{n}: \quad 1, 1, 2, 5, 14, 42, 132, 429, \ldots$$
They count a long list of different-looking things.</p>
<p>Examples are balanced strings of $n$ pairs of
parentheses, binary trees with $n$ nodes, ways to cut an $(n+2)$-sided polygon into
triangles, and paths on a grid that never cross the diagonal. Others are ways to pair up $2n$ points on a circle with
chords that do not cross, and permutations that one pass through a stack can sort. Stanley's
book lists over $200$ such families. Each family maps one-to-one onto the others, and the count
shows up whenever something splits at its first "return" into an inside and an outside part. In
programming it counts parse trees and the binary search trees on $n$ keys of <a href="../optimal-bst/index.html">Optimal Binary Search Trees</a>. It also gives the size of
a search space before you decide to enumerate it.</p>
<p>I like it because the reflection argument
that proves the formula fits in one picture.</p>

<h3 id="one-object-three-ways">One Object, Three Ways</h3>
<p>A balanced string of parentheses is either empty or $(\,A\,)\,B$ with $A$ and $B$ balanced:
$A$ is what lies inside the first pair, $B$ what follows it. Reading $A$ as a left subtree and
$B$ as a right subtree turns every string into a binary tree. The tree in turn picks
a triangulation: the root is the triangle on one fixed side of the polygon, and the subtrees
triangulate what is left on either side. The same split gives the recurrence
$$C_{n+1} = \sum_{i=0}^{n} C_i\, C_{n-i}.$$</p>
<img src="img/three.svg" alt="the string (()())() for n = 4 drawn as a mountain path that never goes below the axis; its binary tree, a root with a left child that has a right child, and a right child; and the hexagon with diagonals 0-3, 1-3 and 3-5. Below the path, a bad path that dips to -1 is reflected from that point on and ends at -2" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="the-reflection">The Reflection</h3>
<p>Write "(" as a step up and ")" as a step down. A balanced string is a path from height $0$
back to $0$ in $2n$ steps that never goes below $0$.</p>
<p>There are $\binom{2n}{n}$ paths from
$0$ to $0$ in all. A bad one touches $-1$ somewhere. Flip every step after the first such touch, and
it becomes a path that ends at $-2$, with $n - 1$ ups and $n + 1$ downs. The flip is reversible,
because every path to $-2$ must touch $-1$ and can be flipped back from there. So the bad paths number
$\binom{2n}{n+1}$. Since $\binom{2n}{n+1} = \binom{2n}{n} \cdot \frac{n}{n + 1}$, the good paths number
$$C_n = \binom{2n}{n} - \binom{2n}{n+1} = \binom{2n}{n}\left(1 - \frac{n}{n+1}\right) = \frac{1}{n+1}\binom{2n}{n}.$$
For $n = 4$ that is $70 - 56 = 14$.
The same flip counts prefixes that stay ahead, the ballot numbers: strings with $a$ ups and
$b \le a$ downs in which ups never fall behind number $\binom{a+b}{b} - \binom{a+b}{b-1}$.</p>

<h3 id="computing">Computing, Ranking and Sampling</h3>
<ul>
<li><em>Exact values</em>: $C_{k+1} = C_k \cdot \frac{2(2k+1)}{k+2}$, which always divides
exactly. $C_{1000}$ has $598$ digits. They grow like $4^n / (n^{3/2}\sqrt\pi)$.</li>
<li><em>Modulo a prime</em> $p &gt; 2n$: factorials and one Fermat inverse, as in <a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a>, for $n!^2 (n+1)$. For a small $p$, use
Lucas' theorem on $\binom{2n}{n}$ and $\binom{2n}{n+1}$.</li>
<li><em>Ranking</em>: list the strings in lexicographic order, "(" before ")". Each ")" at a
position skips all the strings that would have put "(" there, and a ballot number counts them.
So string number $r$ is built left to right in $O(n)$ big-number steps, the same idea as
<a href="../permutation-rank/index.html">Ranking Permutations</a>.</li>
<li><em>Uniform sampling</em>: shuffle $n + 1$ ups and $n$ downs. Of the $2n + 1$ rotations
of the sequence, exactly one keeps every prefix sum positive: the one starting just after the
last lowest point. Rotate to it and drop the first up. This is the cycle lemma of Dvoretzky and
Motzkin, and it gives a uniformly random balanced string, binary tree or triangulation in $O(n)$
time. Over $140{,}000$ draws with $n = 4$, the $14$ strings came up with a chi-square of
$18.1$ on $13$ degrees of freedom, as expected for a uniform distribution.</li>
</ul>
<p>The demo's code was checked against each formula up to $n = 60$, and modulo
$998{,}244{,}353$ up to $n = 5000$. Brute force confirmed the strings, their ranks, trees, triangulations,
ballot numbers and stack-sortable permutations up to $n = 9$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>catalan(n) {
  c <- 1
  for k in 0..n-1: c <- c * 2(2 * k + 1) / (k + 2)      # exact at every step
  return c
}
unrank(n, r) {                                        # the r-th balanced string, 0-based
  w <- ""
  while |w| < 2 * n
    k <- completions if the next character is "("    # a ballot number, 0 if all n are open
    if r < k: w <- w + "("
    else: r <- r - k; w <- w + ")"
  return w
}
random_dyck(n) {
  s <- shuffle of n + 1 ups and n downs
  start just after the last minimum of the prefix sums; rotate; drop the first up
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can pick $n$ and a rank, or draw a uniformly random string, and see it as a path,
a binary tree and a triangulation.</p>
'''
demo_js = ESC + r'''

let caN = 5, caW = '';
function caShow(w) {
    caW = w; const n = w.length / 2, t = dyckToTree(w), diag = treeToTriangulation(t), out = document.getElementById('caout');
    const U = Math.min(24, 420 / Math.max(1, 2 * n)), H = Math.max(...[...w].reduce((a, c) => (a.push(a[a.length - 1] + (c === '(' ? 1 : -1)), a), [0])) * U + 20;
    let h = 0, pts = '10,' + (H - 10); [...w].forEach((c, i) => { h += c === '(' ? 1 : -1; pts += ' ' + (10 + (i + 1) * U) + ',' + (H - 10 - h * U); });
    let svg = '<svg viewBox="0 0 ' + (20 + 2 * n * U) + ' ' + H + '" width="' + Math.min(90, 20 + 8 * n) + '%" xmlns="http://www.w3.org/2000/svg"><line x1="10" y1="' + (H - 10) + '" x2="' + (10 + 2 * n * U) + '" y2="' + (H - 10) + '" stroke="gray"/><polyline points="' + pts + '" fill="none" stroke="red" stroke-width="2"/></svg>';
    // tree, laid out by in-order position
    const pos = []; let k = 0; const place = (t, d) => { if (!t) return null; const l = place(t[0], d + 1), me = { x: k++, d }; pos.push(me); const r = place(t[1], d + 1); me.l = l; me.r = r; return me; };
    const root = place(t, 0), depth = Math.max(0, ...pos.map(p => p.d)), TW = Math.max(60, Math.min(400, 40 * n)), TX = p => 15 + (n > 1 ? p.x / (n - 1) : 0.5) * (TW - 30), TY = p => 15 + p.d * 40;
    let tree = '<svg viewBox="0 0 ' + TW + ' ' + (30 + depth * 40) + '" width="' + Math.round(TW / 8) + '%" xmlns="http://www.w3.org/2000/svg">';
    pos.forEach(p => [p.l, p.r].forEach(c => { if (c) tree += '<line x1="' + TX(p) + '" y1="' + TY(p) + '" x2="' + TX(c) + '" y2="' + TY(c) + '" stroke="gray"/>'; }));
    pos.forEach(p => tree += '<circle cx="' + TX(p) + '" cy="' + TY(p) + '" r="6" fill="white" stroke="black"/>');
    tree += '</svg>';
    // triangulation of the (n + 2)-gon
    const m = n + 2, R = 100, cx = 120, cy = 115, V = Array.from({ length: m }, (_, i) => [cx + R * Math.cos(Math.PI / 2 + 2 * Math.PI * (i + 0.5) / m), cy + R * Math.sin(Math.PI / 2 + 2 * Math.PI * (i + 0.5) / m)]);
    let poly = '<svg viewBox="0 0 240 230" width="35%" xmlns="http://www.w3.org/2000/svg"><polygon points="' + V.map(p => p.join(',')).join(' ') + '" fill="none" stroke="currentColor"/>';
    diag.forEach(([a, b]) => poly += '<line x1="' + V[a][0] + '" y1="' + V[a][1] + '" x2="' + V[b][0] + '" y2="' + V[b][1] + '" stroke="red" stroke-width="1.5"/>');
    poly += '</svg>';
    out.innerHTML = '<p><code>' + escapeHtml(w || '(empty)') + '</code>, rank ' + dyckRank(w).toLocaleString('en-US') + ' of C<sub>' + n + '</sub> = ' + catalan(n).toLocaleString('en-US') + '.</p>' + svg + '<div>' + tree + poly + '</div>';
}
function caN_() { const n = Math.floor(Number(document.getElementById('can').value)); return n >= 0 && n <= 200 ? n : null; }
function caRank() {
    const n = caN_(), out = document.getElementById('caout'); if (n === null) { out.textContent = 'n from 0 to 200.'; return; }
    let r; try { r = BigInt(document.getElementById('carank').value.trim() || '0'); } catch (e2) { out.textContent = 'The rank must be a whole number.'; return; }
    const c = catalan(n); if (r < 0n || r >= c) { out.textContent = 'Ranks for n = ' + n + ' run from 0 to ' + (c - 1n).toLocaleString('en-US') + '.'; return; }
    caShow(dyckUnrank(n, r));
}
function caRandom() { const n = caN_(); if (n === null) { document.getElementById('caout').textContent = 'n from 0 to 200.'; return; } caShow(randomDyck(n)); document.getElementById('carank').value = dyckRank(caW).toString(); }
function caNext(d) { const n = caN_(); if (n === null || !caW || caW.length !== 2 * n) return; const c = catalan(n); let r = (dyckRank(caW) + BigInt(d) + c) % c; document.getElementById('carank').value = r.toString(); caShow(dyckUnrank(n, r)); }
'''
demo_html = r'''
<div id="demo">
  n <input id="can" value="5" size="4"/> rank <input id="carank" value="17" size="22"/>
  <button onClick="caRank()">Show</button>
  <button onClick="caNext(-1)">&larr;</button>
  <button onClick="caNext(1)">&rarr;</button>
  <button onClick="caRandom()">Random</button>
  <div id="caout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1017/CBO9781139871495">Catalan Numbers</a> - Stanley (2015), Cambridge University Press, 214 families and the maps between them.</li>',
 '<li><a rel="external" href="https://doi.org/10.1215/S0012-7094-47-01423-3">A Problem of Arrangements</a> - Dvoretzky and Motzkin (1947), the cycle lemma.</li>',
]
page('catalan-numbers/index.html', 'Catalan Numbers', body, 'cores/catalan-numbers.js', demo_js, demo_html, 'caRank();', further)
