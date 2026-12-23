import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a book of recipes that use twenty ingredients between them. For
every possible shopping basket, how many of the recipes could you cook?
There are a million baskets, and each has up to a million smaller baskets
inside it. Going through all those pairs takes $3.5$ billion steps. Twenty
passes over the baskets do it in $21$ million.</p>
<p>This post describes three transforms on functions of the subsets of
an $n$-element set: the <em>zeta</em> transform, which replaces each
value $f(S)$ with the sum of $f$ over all subsets of $S$; its inverse,
the <em>Möbius</em> transform, which is inclusion-exclusion; and
<em>fast subset convolution</em>,
$h(S) = \sum_{T \subseteq S} f(T)\, g(S \setminus T)$. Done directly,
each costs $O(3^n)$, one term for every pair of a set and a subset of it;
the transforms take $O(n 2^n)$ and the convolution $O(n^2 2^n)$. They come up wherever a
problem is a dynamic program over subsets (bitmask DP): counting
colourings, covers and partitions, Steiner trees, "sum over submasks"
contest problems. Björklund, Husfeldt, Kaski and Koivisto gave the fast
subset convolution in 2007. I like these because they are the subset
version of <a href="../fft/index.html">Fast Fourier Transform</a>:
turn a hard product into a pointwise one, multiply, and turn back.</p>

<h3 id="sums-over-subsets">Sums over Subsets</h3>
<p>The zeta transform $F(S) = \sum_{T \subseteq S} f(T)$ makes one pass
per element. In pass $i$, every set that contains element $i$ adds the
current value of the same set without $i$. After all the passes, each
$T \subseteq S$ has reached $S$ along exactly one route, adding the
missing elements of $S$ in the order of the passes, so it is counted
once:</p>
<img src="img/lattice.svg" alt="the eight subsets of a, b, c arranged by size, with arrows for the three passes: blue for a, red for b, green for c; each set receives from the set without the pass's element" style="display: block; width: 90%; margin: 2em auto;"/>
<p>With two elements you can follow every step. Let $f$ be $1$ for the empty
set, $2$ for $a$, $3$ for $b$ and $4$ for $ab$. The pass for $a$ makes $a$
into $1 + 2 = 3$ and $ab$ into $3 + 4 = 7$. The pass for $b$ makes $b$ into
$1 + 3 = 4$ and $ab$ into $3 + 7 = 10$, which is $1 + 2 + 3 + 4$.</p>
<p>That is $n$ passes over $2^n$ sets. The Möbius transform runs the
same passes but subtracts, undoing each pass in turn, and gives back $f$
from $F$: $f(S) = \sum_{T \subseteq S} (-1)^{|S \setminus T|} F(T)$,
which is inclusion-exclusion over the elements missing from $T$. Swapping
"subset" for "superset" gives the transforms over supersets.</p>
<p>The zeta transform turns the <em>OR convolution</em>
$h(S) = \sum_{A \cup B = S} f(A)\, g(B)$ into a pointwise product: the
transform of $h$ is $F \cdot G$, since a pair $A, B$ lies inside $S$
exactly when its union does. Transform both, multiply, transform
back.</p>

<h3 id="fast-subset-convolution">Fast Subset Convolution</h3>
<p>The subset convolution needs $A$ and $B$ to be disjoint as well,
which a union cannot tell. Sizes can: $A \cup B = S$ with
$|A| + |B| = |S|$ holds exactly when $A$ and $B$ are disjoint. So split
$f$ by the size of its argument into $f_0, \dots, f_n$, likewise $g$,
take the zeta transform of every piece, and for each $k$ form
$\sum_{i} \hat f_i \hat g_{k-i}$ pointwise. After the Möbius transform,
its value at a set of size $k$ is the subset convolution there. That is
$O(n)$ transforms of $O(n 2^n)$ and $O(n^2 2^n)$ products. Values
modulo a prime keep the numbers small; the demo uses $998{,}244{,}353$.
For $n = 16$, one convolution took $0.6$ seconds in Node, and $2.8$ for
$n = 18$.</p>
<p>A classic use counts partitions. Let $f(S) = 1$ when $S$ is a
nonempty independent set of a graph (no edge inside it). The subset
convolution power $f^{*j}$ at the full vertex set counts ordered
sequences of $j$ disjoint independent sets covering all vertices, so
$f^{*j}(V) / j!$ is the number of ways to colour the graph with exactly
$j$ colours up to renaming them. The smallest $j$ with a nonzero count
is the chromatic number. Björklund, Husfeldt and Koivisto used this idea,
with inclusion-exclusion, to find the chromatic number in $O^*(2^n)$
time.</p>

<h3 id="implementation">Implementation</h3>
<p>The demo's code checked the zeta, Möbius, OR and subset convolution
against the direct sums for random functions on up to $10$ elements,
and its partition counts against a brute-force enumeration of set
partitions on $150$ random graphs; with no edges they are the Stirling
numbers of the second kind.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>zeta(f) {                  # sum over subsets
  for i = 0 .. n - 1
    for S with bit i set
      f[S] += f[S without i]
}
mobius(f): the same with -=

subset_convolution(f, g) {
  for k = 0 .. n:
    F_k <- zeta(f on sets of size k)
    G_k <- zeta(g on sets of size k)
  for k = 0 .. n {
    H <- mobius(sum_i F_i * G_(k-i))
    h[S] <- H[S] for |S| = k
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit a graph's edges (one "u v" pair per line or
comma-separated, up to $14$ vertices). The demo counts the ways to split
its vertices into $j$ independent sets, for every $j$, with subset
convolution; the first nonzero count gives the chromatic number. The
default is the Petersen graph.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function scRandom() {
    const n = 9, out = new Set();
    for (let i = 0; i < 16; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) out.add(Math.min(u, v) + ' ' + Math.max(u, v)); }
    document.getElementById('scedges').value = [...out].join(', ');
    scRun();
}
function scRun() {
    const { names, E } = gdParse(document.getElementById('scedges').value, false), out = document.getElementById('scout'), n = names.length;
    if (n > 14) { out.textContent = 'At most 14 vertices for the demo (2^n sets).'; return; }
    if (E.some(([u, v]) => u === v)) { out.textContent = 'A vertex with an edge to itself is in no independent set, so there are no partitions.'; return; }
    const t0 = performance.now(), counts = independentPartitions(n, E), ms = performance.now() - t0, chi = counts.findIndex((c, j) => j > 0 && c > 0);
    // a colouring with chi colours, found greedily over the independent sets for the picture: the counts are exact, the colouring is one example
    const colour = new Array(n).fill(-1), adj = names.map(() => new Set());
    E.forEach(([u, v]) => { adj[u].add(v); adj[v].add(u); });
    const tryColour = (v, k) => { if (v === n) return true; for (let c = 0; c < k; c++) if (![...adj[v]].some(u => colour[u] === c)) { colour[v] = c; if (tryColour(v + 1, k)) return true; } colour[v] = -1; return false; };
    if (chi > 0) tryColour(0, chi);
    const fills = ['rgba(0,0,255,0.3)', 'rgba(255,0,0,0.3)', 'rgba(0,128,0,0.35)', 'rgba(255,140,0,0.35)', 'rgba(128,0,128,0.3)', 'rgba(0,128,128,0.35)', 'rgba(165,42,42,0.3)', 'rgba(128,128,128,0.35)'];   // translucent, so labels stay readable in every theme
    out.innerHTML = gdDraw(names, E, { edgeColor: () => 'gray', nodeFill: v => colour[v] >= 0 ? fills[colour[v] % fills.length] : 'white' }) +
        '<p>' + counts.map((c, j) => j ? j + (j === 1 ? ' set: ' : ' sets: ') + c : '').filter(Boolean).join('; ') + ' (mod ' + P + '). ' +
        (chi > 0 ? 'Chromatic number ' + chi + '; the colours show one such split.' : '') + ' ' + ms.toFixed(1) + ' ms.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="scedges" rows="3" cols="60">0 1, 1 2, 2 3, 3 4, 4 0, 0 5, 1 6, 2 7, 3 8, 4 9, 5 7, 7 9, 9 6, 6 8, 8 5</textarea><br/>
  <button onClick="scRun()">Count</button>
  <button onClick="scRandom()">Random graph</button>
  <div id="scout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1250790.1250801">Fourier Meets Möbius: Fast Subset Convolution</a> - Björklund, Husfeldt, Kaski and Koivisto (2007).</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/070683933">Set Partitioning via Inclusion-Exclusion</a> - Björklund, Husfeldt and Koivisto (2009), chromatic number in $O^*(2^n)$.</li>',
]
page('subset-convolution/index.html', 'Subset Transforms and Fast Subset Convolution', body, 'cores/subset-convolution.js', demo_js, demo_html, 'scRun();', further)
