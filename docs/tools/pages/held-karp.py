import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A courier has $18$ stops, counting the depot. In what order should she
visit them? There are $3.5 \times 10^{14}$ orders. Checking a million of
them every second would take eleven years. The Held-Karp algorithm needs
less than a tenth of a second.</p>
<p>This is the travelling salesman problem: the shortest tour visiting
every city once and returning home. Trying every order takes $(n-1)!$
steps. Held-Karp takes $O(2^n n^2)$ by dynamic programming over subsets
of cities, which is $8.5 \times 10^7$ steps for $18$ of them. Bellman found the same recurrence independently in 1962.
More than sixty years later, no algorithm with a smaller exponential
base is known for general instances. I'm fond of it because the trick is to
forget the order of the cities already visited.</p>

<h3 id="forgetting-the-order">Forgetting the Order</h3>
<p>Suppose you left home, have been to Paris, Berlin and Rome, and stand
in Rome. Whether you went to Paris or to Berlin first, the cities still
to come are the same, and so is the place you go on from. So of the two
ways only the shorter one is worth remembering. With ten cities behind
you, one entry replaces $9! = 362{,}880$ orders.</p>
<p>So let $\text{best}(S, v)$ be the length of the
shortest path that starts at city $0$, visits exactly the set $S$, and
ends at $v \in S$:
$$ \text{best}(S, v) = \min_{u \in S \setminus \{v\}} \left( \text{best}(S \setminus \{v\}, u) + d(u, v) \right), $$
with $\text{best}(\{0\}, 0) = 0$. The answer closes the loop:
$\min_v \text{best}(\text{all}, v) + d(v, 0)$. There are $2^{n-1}$
sets containing city $0$ and $n$ end points, each taking $O(n)$
work.</p>
<img src="img/tour.svg" alt="the shortest tour through ten random cities" style="display: block; width: 45%; margin: 2em auto;"/>
<p>Sets are bit masks, so the table is an array indexed by mask and
end city, filled in increasing mask order. Remembering which $u$ gave
each minimum lets the tour be read back. On random points in the plane
the demo's code took $1$ millisecond for $12$ cities, $16$ for $16$ and
$84$ for $18$; memory, $2^n \cdot n$ entries, runs out a few cities
later.</p>

<h3 id="hamiltonian-cycles">Hamiltonian Cycles</h3>
<p>With distances $1$ for edges and $\infty$ for non-edges, the same
table decides whether a graph has a Hamiltonian cycle, a cycle through
every vertex. That problem is NP-complete, so an exponential algorithm
is expected; the point is that $2^n$ is far smaller than $n!$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>held_karp(d) {
  best[{0}][0] <- 0
  for S containing 0, in increasing order {
    for v in S with best[S][v] finite {
      for w not in S {
        best[S + w][w] <- min(best[S + w][w], best[S][v] + d(v, w))
      }
    }
  }
  return min over v of best[all][v] + d(v, 0)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can place random cities and find the shortest tour. Up to
about $18$ cities run quickly.</p>
'''
demo_js = ESC + r'''

function hkRun() {
    const n = Math.max(2, Math.min(19, parseInt(document.getElementById('hkn').value, 10) || 10));
    const P = Array.from({ length: n }, () => [Math.random(), Math.random()]);
    const D = P.map(a => P.map(b => Math.hypot(a[0] - b[0], a[1] - b[1])));
    const t = performance.now(), r = heldKarp(D), ms = performance.now() - t;
    const S = 380, X = p => 15 + p[0] * (S - 30), Y = p => 15 + p[1] * (S - 30);
    let svg = '<svg viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg">';
    for (let i = 0; i + 1 < r.tour.length; i++) svg += '<line x1="' + X(P[r.tour[i]]) + '" y1="' + Y(P[r.tour[i]]) + '" x2="' + X(P[r.tour[i + 1]]) + '" y2="' + Y(P[r.tour[i + 1]]) + '" stroke="blue" stroke-width="1.5"/>';
    P.forEach((p, i) => svg += '<circle cx="' + X(p) + '" cy="' + Y(p) + '" r="4" fill="' + (i ? 'black' : 'red') + '"/>');
    let fact = 1; for (let i = 2; i < n; i++) fact *= i;
    document.getElementById('hkout').innerHTML = svg + '</svg><p>' + n + ' cities: shortest tour ' + r.length.toFixed(4) + ', found in ' + ms.toFixed(1) + ' ms with about ' + (Math.pow(2, n - 1) * n * n).toExponential(1) + ' steps; there are ' + (fact / 2).toExponential(2) + ' different tours.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>cities <input type="number" id="hkn" value="12" min="2" max="19" style="width: 4em;" /></label>
  <button onClick="hkRun()">Random cities</button>
  <div id="hkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0110015">A Dynamic Programming Approach to Sequencing Problems</a> - Held and Karp (1962).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321105.321111">Dynamic Programming Treatment of the Travelling Salesman Problem</a> - Bellman (1962), the same recurrence.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - more DP over subsets.</li>',
]
page('held-karp/index.html', 'Held-Karp', body, 'cores/held-karp.js', demo_js, demo_html, 'hkRun();', further)
