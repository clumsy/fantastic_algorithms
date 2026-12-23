import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three children want to know what they weigh, but the scale starts only at
$50$ kg. So they step on it in pairs, and it shows $50$, $54$ and $60$. Add the
three numbers, $164$. That counts every child twice, so together they weigh
$82$. Take off each pair, and you have $22$, $28$ and $32$. With ten children,
and nobody noting who was on the scale, it gets interesting.</p>
<p>This post describes how to rebuild a set of numbers from the multiset of their pairwise sums, and from the
multiset of their pairwise distances, the <em>turnpike problem</em>. Both give only the $n(n-1)/2$ values with no
labels saying which pair produced which.</p>
<p>The distance version is how restriction mapping of DNA works: cut a
molecule at every site of an enzyme in partial digests, measure the lengths of the fragments, and recover the
positions of the sites. It is also the one-dimensional case of the phase problem in X-ray crystallography, where
only the distances between atoms are measured.</p>
<p>I like these puzzles because the extreme value left over always
belongs to the next unknown, so a search that looks exponential usually runs straight through.</p>

<h3 id="from-pairwise-sums">From Pairwise Sums</h3>
<p>Sort the values $v_0 \le v_1 \le \dots \le v_{n-1}$ and the sums. The smallest sum is $v_0 + v_1$ and the next is
$v_0 + v_2$. The sum $v_1 + v_2$ is not known, but it is one of the next $n - 2$ sums, since only sums with $v_0$
can be smaller. Guess which: the three sums give $v_0 = (s_0 + s_1 - s_k) / 2$.</p>
<p>Then repeat one step: the smallest
sum not yet explained is $v_0$ plus the smallest value not yet found, so it gives that value, and its sums with all
the values found so far are removed. A guess that tries to remove a sum that is not there is wrong. Each guess
costs $O(n^2)$ removals, so the whole search is $O(n^3)$ with a hash map.</p>
<p>The answer is usually unique, but not always. $\{0, 2, 3, 3\}$ and $\{1, 1, 2, 4\}$ have the same pairwise sums,
$2, 3, 3, 5, 5, 6$. Selfridge and Straus proved in 1958 that two different sets can share their sums only when $n$
is a power of two. The demo's code found every multiset of small values with each set of sums, and all $346$
ambiguous ones had $n = 4$ or $8$.</p>

<h3 id="the-turnpike-problem">The Turnpike Problem</h3>
<p>Distances lose more: shifting or mirroring a set keeps them, so fix the first point at $0$ and the largest
distance gives the last point. The largest distance not yet explained is now from some unknown point to one of the
two ends, so that point sits at that distance from the left end or from the right end. Skiena, Smith and Lemke's
algorithm tries both, removing the distances from the new point to every point placed so far, and backtracks
when one is missing:</p>
<img src="img/turnpike.svg" alt="four points on a line at 0, 2, 7 and 10 with arcs for their six pairwise distances 2, 3, 5, 7, 8 and 10; the distance 8 is red, from the point at 2 to the right end, the one the search places by that distance" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Usually only one of the two choices survives the check, and the algorithm runs in $O(n^2 \log n)$. Zhang
constructed inputs that force exponential backtracking, but no polynomial algorithm is known, and none is
known to be impossible. Different sets can have the same distances; such sets are called <em>homometric</em>.
$\{0, 1, 4, 10, 12, 17\}$ and $\{0, 1, 8, 11, 13, 17\}$ are not mirror images, but share all fifteen distances.
The demo's code finds both from the distances.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>from_pair_sums(S) {                       # S sorted, n(n-1)/2 sums
  for k in 2 .. n-1 {                     # guess v1 + v2 = S[k]
    v <- [(S[0] + S[1] - S[k]) / 2]; rest <- multiset of S
    while |v| < n {
      x <- min(rest) - v[0]
      remove x + y from rest for every y in v (fail if missing)
      append x to v
    }
    if rest is empty: output v
  }
}

turnpike(D) {
  w <- max(D); points <- {0, w}; remove w from D
  place() {
    if D is empty: output points
    d <- max(D)
    for y in {d, w - d}:
      if the distances from y to every point are in D: remove them, add y, place(), undo
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type a set of whole numbers. The demo lists their pairwise sums and distances, shuffled as they would arrive,
and rebuilds every set consistent with each.</p>
'''
demo_js = ESC + r'''

function psRun() {
    const out = document.getElementById('psout'), v = document.getElementById('psin').value.trim().split(/[\s,]+/).filter(Boolean).map(Number);
    if (v.length < 3 || v.length > 40 || v.some(x => !Number.isInteger(x) || Math.abs(x) > 1e6)) { out.textContent = 'Use 3 to 40 whole numbers between -1,000,000 and 1,000,000.'; return; }
    const S = pairSums(v), shuffled = S.slice().sort(() => Math.random() - 0.5), back = fromPairSums(shuffled);
    const lo = Math.min(...v), P = [...new Set(v.map(x => x - lo))].sort((a, b) => a - b), D = distances(P), T = (P.length > 1 ? turnpike(D.slice().sort(() => Math.random() - 0.5)) : []).map(t => { const w = t[t.length - 1], m = t.map(x => w - x).reverse(); return m.join() === P.join() ? m : t; });
    const list = (xs, k = 30) => xs.slice(0, k).join(', ') + (xs.length > k ? ', …' : '');
    out.innerHTML = [
        'Pairwise sums, shuffled: ' + list(shuffled) + ' (' + S.length + ').',
        back.length === 1 ? 'Rebuilt from them: ' + back[0].join(', ') + '.' : back.length + ' sets have these sums: ' + back.map(b => '{' + b.join(', ') + '}').join(' and ') + '.',
        'Distinct points shifted to start at 0: ' + P.join(', ') + '. Their distances: ' + list(D) + '.',
        T.length === 1 ? 'Rebuilt from the distances (up to mirror image): ' + T[0].join(', ') + '.' : T.length + ' sets have these distances (up to mirror image): ' + T.map(b => '{' + b.join(', ') + '}').join(' and ') + '.'
    ].map(escapeHtml).join('<br/>');
}
function psPick(v) { document.getElementById('psin').value = v; psRun(); }
'''
demo_html = r'''
<div id="demo">
  numbers <input id="psin" value="3 8 15 21 30" size="30"/> <button onClick="psRun()">Rebuild</button>
  <button onClick="psPick('0 2 3 3')">Same sums</button> <button onClick="psPick('0 1 4 10 12 17')">Same distances</button>
  <p id="psout" style="overflow-wrap: anywhere;"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2140/pjm.1958.8.847">On the Determination of Numbers by Their Sums of a Fixed Order</a> - Selfridge and Straus (1958), Pacific Journal of Mathematics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/98524.98598">Reconstructing Sets from Interpoint Distances</a> - Skiena, Smith and Lemke (1990), Symposium on Computational Geometry.</li>',
 '<li><a rel="external" href="https://naverniouk.com/tools/">Igor Naverniouk\'s code archive</a> - pairsums.cpp, tested on UVa 10202 and TopCoder SRM 182.</li>',
]
page('pairwise-sums/index.html', 'Rebuilding a Set from Its Pairwise Sums', body, 'cores/pairwise-sums.js', demo_js, demo_html, 'psRun();', further)
