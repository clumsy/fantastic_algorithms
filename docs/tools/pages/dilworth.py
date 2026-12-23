import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a day's deliveries, each with a time and a place. One lorry
can do two of them if it gets from the first to the second in time. How
few lorries are enough? If there are three deliveries of which no lorry
can do two, you need at least three. Dilworth's theorem says that this
is the only thing that can stand in your way.</p>
<p>A matching algorithm proves it and finds the plan. In a partial order, a <em>chain</em> is a set of
elements that are all comparable, and an <em>antichain</em> is a set
in which no two are. Dilworth showed in 1950 that the fewest chains
needed to cover everything equals the size of the largest antichain.
Fulkerson turned it into an algorithm: a maximum bipartite matching, by <a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a>. It
schedules jobs with precedence constraints on the fewest machines, or
counts the fewest trucks that can serve timed deliveries. I'm fond of
it because a min-max theorem about orders reduces to pairing up
elements.</p>

<h3 id="chains-and-antichains">Chains and Antichains</h3>
<p>Order points in the plane by dominance: $(x_1, y_1) \leq (x_2, y_2)$
when $x_1 \leq x_2$ and $y_1 \leq y_2$. A chain is then a staircase
going up and to the right, and an antichain is a set of points none of
which is above and to the right of another. These ten points need three
chains (colours), and the three dashed points form an antichain:</p>
<img src="img/chains.svg" alt="ten points covered by three increasing chains; three mutually incomparable points are circled" style="display: block; width: 50%; margin: 2em auto;"/>
<p>Fewer than three chains is impossible, since no chain can contain two
of the dashed points. Dilworth's theorem says this kind of certificate
always exists: some antichain is as large as the minimum number of
chains.</p>

<h3 id="matching">Matching</h3>
<p>Make a bipartite graph with a left and a right copy of every element,
and an edge from $u$ on the left to $v$ on the right whenever $u < v$.
A matching chooses, for some elements, a successor, with no element
used as a successor twice: exactly a set of chains, stitched by the
matched edges. Each matched edge joins two elements into one chain, so
the number of chains is $n$ minus the size of the matching, and a
maximum matching gives the fewest chains. In the figure, ten points
start as ten chains of one. Seven choices of a successor join them into
three.</p>
<p>A minimum vertex cover of the same graph, read off the matching by
Kőnig's theorem, picks out the antichain: the elements neither of whose
copies is in the cover. No two of them are comparable, or the edge
between them would not be covered. And there are at least $n - $
(matching size) of them, because the cover is no larger than the
matching. There can't be more, since each chain holds at most one. That
proves the theorem, and it is how the demo finds the dashed points.</p>
<p>The construction needs the order to be transitive: chains may skip
elements, so $u$ must be linked to every $v$ above it, not only the ones
directly above. For jobs with precedence edges, take the transitive
closure first.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>min_chain_cover(elements, less) {
  bipartite graph: left u -> right v whenever less(u, v)
  M <- maximum matching                        # Kuhn or Hopcroft-Karp
  for each u that is nobody's successor in M {
    chain <- u, next(u), next(next(u)), ...     # follow matched edges
  }
  return the chains                            # there are n - |M| of them
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can draw random points and see the fewest chains under the
dominance order, with a largest antichain circled.</p>
'''
demo_js = ESC + r'''

function dwRun() {
    const n = Math.max(2, Math.min(150, parseInt(document.getElementById('dwn').value, 10) || 30));
    const P = Array.from({ length: n }, () => [Math.random(), Math.random()]);
    const less = (i, j) => i !== j && P[i][0] <= P[j][0] && P[i][1] <= P[j][1];
    const t = performance.now(), { chains, antichain } = minChainCover(n, less), ms = performance.now() - t;
    const S = 380, X = p => 10 + p[0] * (S - 20), Y = p => S - 10 - p[1] * (S - 20), cols = ['blue', 'red', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'navy', 'olive'];
    let svg = '<svg viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg">';
    chains.forEach((c, k) => { const col = cols[k % cols.length]; for (let i = 0; i + 1 < c.length; i++) svg += '<line x1="' + X(P[c[i]]) + '" y1="' + Y(P[c[i]]) + '" x2="' + X(P[c[i + 1]]) + '" y2="' + Y(P[c[i + 1]]) + '" stroke="' + col + '" stroke-width="2"/>';
        for (const u of c) svg += '<circle cx="' + X(P[u]) + '" cy="' + Y(P[u]) + '" r="4" fill="' + col + '"/>'; });
    for (const u of antichain) svg += '<circle cx="' + X(P[u]) + '" cy="' + Y(P[u]) + '" r="9" fill="none" stroke="black" stroke-dasharray="3 2"/>';
    document.getElementById('dwout').innerHTML = svg + '</svg><p>' + n + ' points: <b>' + chains.length + ' chains</b>, and an antichain of ' + antichain.length + ' points (circled). ' + ms.toFixed(1) + ' ms.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>points <input type="number" id="dwn" value="30" min="2" max="150" style="width: 5em;" /></label>
  <button onClick="dwRun()">Random points</button>
  <div id="dwout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2307/1969503">A Decomposition Theorem for Partially Ordered Sets</a> - Dilworth (1950), the theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2033375">Note on Dilworth\'s Decomposition Theorem for Partially Ordered Sets</a> - Fulkerson (1956), the proof by bipartite matching.</li>',
 '<li><a href="../patience-sorting/index.html">Patience Sorting</a> - the dual for sequences: the longest increasing subsequence equals the fewest decreasing piles.</li>',
]
page('dilworth/index.html', "Dilworth's Theorem", body, 'cores/dilworth.js', demo_js, demo_html, 'dwRun();', further)
