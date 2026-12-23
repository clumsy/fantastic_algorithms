import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three pirates want to share a chest of jewels. No jewel can be cut, and
nobody will take less than the others. Can it be done?</p>
<p>In numbers: split a list of non-negative integers into three groups
with equal sums. Dynamic programming over pairs of group sums finds the
answer. The problem is NP-complete, yet when the numbers are small
the table has only $(S + 1)^2$ cells for a group sum of $S$, so the
algorithm runs in $O(n S^2)$, <em>pseudo-polynomial</em> time. Balancing
the load of three machines is the same problem. It is a case of multiway number
partitioning, not the "3-partition problem" of complexity theory, which
splits numbers into triples. I'm fond of it because the third group needs
no bookkeeping at all.</p>

<h3 id="two-sums-are-enough">Two Sums Are Enough</h3>
<p>If the total is not divisible by $3$, there is no split; otherwise
each group must sum to $S = \text{total} / 3$. Process the numbers one
at a time, keeping the set of pairs $(a, b)$ such that the numbers seen
so far can be placed with sum $a$ in group $1$ and $b$ in group $2$.
Group $3$ holds the rest, so its sum is determined. Each number either
goes to group $1$, to group $2$, or to group $3$, which leaves the pair
unchanged:</p>
<img src="img/reach.svg" alt="reachable sum pairs on a 7 by 7 grid after each of six numbers; the top-right cell is reached" style="display: block; width: 95%; margin: 2em auto;"/>
<p>For $4, 5, 2, 3, 1, 3$, the total is $18$ and $S = 6$. The $4$ leads
to $(4, 0)$, to $(0, 4)$ or, if it goes to group $3$, to $(0, 0)$. With
the $5$ there are seven pairs: these three again, then $(5, 0)$,
$(0, 5)$, $(4, 5)$ and $(5, 4)$. The pairs $(9, 0)$ and $(0, 9)$ are
dropped, since they are over $6$ already. After the last
number the pair $(6, 6)$ is reachable (red), so groups $1$ and $2$ sum
to $6$ and so does group $3$. Remembering, for every reached cell, where
the last number went lets the groups be read back: for example $\{5,
1\}$, $\{4, 2\}$ and $\{3, 3\}$.</p>
<p>Pairs with $a > S$ or $b > S$ can never lead to a solution, so the
table stays $(S + 1)^2$. For $30$ numbers summing to $498$, it has
$27{,}889$ cells per step and the demo's code answered in $6$
milliseconds. With large numbers, $S^2$ is the problem, and meet in the
middle or heuristics take over.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>three_partition(xs) {
  if sum(xs) mod 3 != 0 then return none
  S <- sum(xs) / 3
  reach <- {(0, 0)}
  for x in xs {
    reach <- { (a, b), (a + x, b), (a, b + x) for (a, b) in reach }
             restricted to a <= S and b <= S
  }
  return (S, S) in reach                  # group 3 then sums to S as well
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter numbers, or draw random ones, and split them into
three groups of equal sum.</p>
'''
demo_js = ESC + r'''

function tpRun() {
    const xs = document.getElementById('tpx').value.split(/[\s,]+/).filter(Boolean).map(Number), out = document.getElementById('tpout');
    if (!xs.length || xs.some(x => !Number.isInteger(x) || x < 0)) { out.innerHTML = '<p>enter non-negative integers</p>'; return; }
    const total = xs.reduce((s, x) => s + x, 0);
    if (total / 3 > 3000) { out.innerHTML = '<p>the group sum ' + total / 3 + ' is too large for the table in this demo</p>'; return; }
    const t = performance.now(), g = threePartition(xs), ms = performance.now() - t;
    if (!g) { out.innerHTML = '<p><b>No split</b>: ' + (total % 3 ? 'the total ' + total + ' is not divisible by 3.' : 'the total is ' + total + ', but no three groups of ' + total / 3 + ' exist.') + ' ' + ms.toFixed(1) + ' ms.</p>'; return; }
    const groups = [1, 2, 3].map(k => xs.filter((_, i) => g[i] === k));
    out.innerHTML = '<p><b>Split</b> into three groups of ' + total / 3 + ': ' + groups.map(gr => '{' + gr.join(', ') + '}').join('  ') + '. ' + ms.toFixed(1) + ' ms.</p>';
}
function tpRandom() {
    const xs = Array.from({ length: 30 }, () => 1 + Math.floor(Math.random() * 30));
    while (xs.reduce((s, x) => s + x, 0) % 3) xs[0]++;
    document.getElementById('tpx').value = xs.join(' '); tpRun();
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input type="text" id="tpx" value="4 5 2 3 1 3" size="40" oninput="tpRun()" /></label>
  <button onClick="tpRandom()">30 random numbers</button>
  <div id="tpout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Multiway_number_partitioning">Multiway number partitioning</a> - Wikipedia, on splitting numbers into k groups of near-equal sum.</li>',
 '<li><a href="../meet-in-the-middle/index.html">Meet in the Middle</a> - subset sum when the numbers are large.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - the two-way version, Partition Equal Subset Sum.</li>',
]
page('three-partition/index.html', 'Three-Way Partition', body, 'cores/three-partition.js', demo_js, demo_html, 'tpRun();', further)
