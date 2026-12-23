import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In a class, $18$ children play football, $15$ swim and $8$ do both. How many
do at least one of the two? Not $33$, because those $8$ have been counted
twice. Take them off once, and it is $25$.</p>
<p>With more than two groups you go on in the same way. This is the inclusion-exclusion principle. The size of a union of sets
is the sum of their sizes, minus the sizes of all pairwise intersections, plus all
triple intersections, and so on with alternating signs:
$$|A_1 \cup \cdots \cup A_k| = \sum_i |A_i| - \sum_{i &lt; j} |A_i \cap A_j| + \sum_{i &lt; j &lt; l} |A_i \cap A_j \cap A_l| - \cdots$$
It is most useful the other way round. To count the things that have
<em>none</em> of several bad properties, it is often easy to count the things that have
<em>at least</em> a given set of them. The principle then turns those easy counts into
the hard one.</p>
<p>That counts permutations with no fixed point, onto functions, numbers coprime to $m$, and
colourings of a graph. It is the 2D formula of <a href="../prefix-sums/index.html">Prefix Sums and Difference Arrays</a>, and its fast version over all subsets is the Möbius transform in
<a href="../subset-convolution/index.html">Subset Transforms and Fast Subset Convolution</a>.</p>
<p>I like it because
the proof is one line about counting a single element.</p>

<h3 id="each-element-once">Each Element Counted Once</h3>
<p>Take an element that lies in exactly $j \ge 1$ of the sets. The singles count it
$j$ times, the pairs $\binom j2$ times, the triples $\binom j3$ times. The alternating
sum is
$$\binom j1 - \binom j2 + \binom j3 - \cdots = 1 - (1 - 1)^j = 1$$
by the binomial theorem: $(1 - 1)^j = \sum_i (-1)^i \binom ji = 1 - \binom j1 + \binom j2 - \cdots$, which is $0$
for $j \ge 1$, so the alternating sum is $1$ minus it. An element in none of the sets is counted $0$ times. So the
formula counts every element of the union exactly once:</p>
<img src="img/venn.svg" alt="three overlapping circles A, B and C; the regions in one set are labelled 1, the regions in two sets 2 minus 1, and the centre 3 minus 3 plus 1, so each is counted once" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Turned around, with $N$ things in all and $N(S)$ of them having every property in $S$,
the number with none of the properties is
$$\sum_{S \subseteq \{1..k\}} (-1)^{|S|} N(S).$$
This is where the work goes in practice: choose properties so that $N(S)$ is a
simple formula.</p>
<p>How many numbers from $1$ to $100$ are divisible by none of $2$, $3$ and
$5$? Take off the multiples of each, put back those of $6$, $10$ and $15$, and
take off those of $30$: $100 - 50 - 33 - 20 + 16 + 10 + 6 - 3 = 26$.</p>
<p>Cutting the sum short gives bounds. Stopping after an odd number of levels overcounts the union,
and after an even number undercounts it (the Bonferroni inequalities). The first level alone is the union bound
$P(\cup A_i) \le \sum P(A_i)$ that many probability arguments rest on.</p>

<h3 id="classic-counts">Five Counts</h3>
<ul>
<li><em>Derangements</em>: permutations of $n$ items with no item left in place. Let property $i$ be
"$i$ stays put". Fixing any $j$ chosen items leaves $(n - j)!$ permutations, so
$$D_n = \sum_{j=0}^n (-1)^j \binom nj (n-j)! = n! \sum_{j=0}^n \frac{(-1)^j}{j!},$$
the nearest integer to $n!/e$. About $37\%$ of random permutations, such as the ones of <a href="../sattolo/index.html">Fisher-Yates and Sattolo</a>, leave nobody in place, whatever
$n$ is.</li>
<li><em>Onto functions</em>: maps from $n$ items to $k$ boxes leaving no box empty.
With property $i$ "box $i$ is empty",
$\sum_j (-1)^j \binom kj (k-j)^n$. Divided by $k!$ this is the Stirling number
${n \brace k}$, the number of ways to split $n$ items into $k$ unlabelled groups.</li>
<li><em>Coprime numbers</em>: how many of $1..N$ share no factor with $m$? The
properties are "divisible by $p$" for each prime $p$ of $m$. A set of them holds for
$\lfloor N / \prod p\rfloor$ numbers. Any $m$ below $2^{32}$ has at most $9$ distinct primes,
so at most $512$ terms. With $N = m$ this is Euler's
$\varphi(m) = m \prod (1 - 1/p)$.</li>
<li><em>Coprime pairs</em>: summing over every $d$ instead of every set of primes, the
sign of $d$ is the Möbius function $\mu(d)$: $(-1)^k$ for a product of $k$
distinct primes, $0$ if a square divides $d$. <a href="../linear-sieve/index.html">Linear Sieve</a> computes it for every $d$ up to $N$. The pairs
$a, b \le N$ with $\gcd(a, b) = 1$ number $\sum_d \mu(d) \lfloor N/d\rfloor^2$.
Up to $10^6$ they are a share $0.6079271$ of all pairs, matching the limit
$6/\pi^2$ to $7$ digits.</li>
<li><em>Stars and bars</em>: the solutions of $x_1 + \dots + x_k = n$ in integers $x_i \ge 0$. Write $n$ stars
in a row and place $k - 1$ bars among them; the stars before the first bar are $x_1$, those between the first
two bars are $x_2$, and so on, so there are $\binom{n + k - 1}{k - 1}$ solutions. With an upper bound
$x_i \le u$, let property $i$ be "$x_i \ge u + 1$". Taking $u + 1$ from each of $j$ chosen variables first
leaves a sum of $n - j(u + 1)$, so the count is
$\sum_j (-1)^j \binom kj \binom{n - j(u + 1) + k - 1}{k - 1}$. Three dice show a total of $10$ when
$x_i = $ face $- 1$ adds up to $7$ with $x_i \le 5$: $\binom 92 - 3 \binom 32 = 36 - 9 = 27$ of the
$216$ throws.</li>
</ul>

<h3 id="colouring">Colouring a Graph in 2^n Steps</h3>
<p>Can the vertices of a graph be coloured with $k$ colours so that no edge joins two of
the same colour? Each colour class is an independent set, and the graph is
$k$-colourable exactly when $k$ independent sets cover all of $V$. Counting ordered
$k$-tuples of independent sets with no vertex left uncovered, by inclusion-exclusion
over the vertices left out, gives
$$c_k = \sum_{S \subseteq V} (-1)^{n - |S|}\, i(S)^k.$$
Here $i(S)$ counts the independent sets inside $S$. All $2^n$ values of $i$ are one
sum-over-subsets (zeta) transform, so the test runs in $O(2^n n)$ time instead of
trying all $k^n$ colourings. Björklund, Husfeldt and Koivisto (2009) found this, and it
is still the fastest known way to find the chromatic number exactly. The demo's code
works modulo a large prime, because the counts overflow. It matched brute force on $300$ random
graphs, and a $19$-cycle took $163$ ms.</p>
<p>The same tests checked union sizes and the Bonferroni bounds on $1{,}000$ random
families of sets. Derangements matched brute force up to $n = 8$ and $\text{round}(n!/e)$
up to $18$, onto functions matched all $k^n$ functions, and the coprime counts
matched $\gcd$ on $1{,}500$ cases.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>count_none(properties 1..k) {         # things with none of the k properties
  total <- 0
  for each subset S of {1..k}
    total <- total + (-1)^|S| * N(S)   # N(S): things with at least the properties in S
  return total
}
coprime_up_to(N, m) {
  p <- distinct primes of m
  return sum over subsets S of p of (-1)^|S| * floor(N / product(S))
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a number $m$ and a limit $N$ and see the alternating sum that counts
the numbers up to $N$ coprime to $m$, term by term. Below that, you can edit a graph and
find its chromatic number by inclusion-exclusion; the ring colours show one colouring.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function ieCoprime() {
    const N = Math.floor(Number(document.getElementById('ien').value)), m = Math.floor(Number(document.getElementById('iem').value)), out = document.getElementById('ieout');
    if (!(N >= 1 && N <= 1e15 && m >= 1 && m <= 1e12)) { out.textContent = 'N from 1 to 10^15, m from 1 to 10^12.'; return; }
    const ps = distinctPrimes(m), terms = [];
    for (let mask = 0; mask < 1 << ps.length; mask++) { let prod = 1, k = 0; ps.forEach((p, i) => { if (mask >> i & 1) { prod *= p; k++; } }); terms.push([k % 2 ? -1 : 1, prod, Math.floor(N / prod)]); }
    terms.sort((a, b) => a[1] - b[1]);
    const total = coprimeUpTo(N, m), show = terms.slice(0, 16);
    out.innerHTML = '<p>Primes of ' + m.toLocaleString('en-US') + ': ' + (ps.join(', ') || 'none') + '. ' + terms.length + ' terms:</p><p style="font-size: 0.9em;">' +
        show.map(([s, p, c], i) => (i ? (s > 0 ? ' + ' : ' − ') : '') + '⌊' + N.toLocaleString('en-US') + (p > 1 ? '/' + p.toLocaleString('en-US') : '') + '⌋').join('') + (terms.length > show.length ? ' …' : '') + '</p><p>= ' +
        show.map(([s, p, c], i) => (i ? (s > 0 ? ' + ' : ' − ') : '') + c.toLocaleString('en-US')).join('') + (terms.length > show.length ? ' …' : '') + ' = <b>' + total.toLocaleString('en-US') + '</b> numbers up to ' + N.toLocaleString('en-US') + ' coprime to ' + m.toLocaleString('en-US') + '.</p>';
}
function ieColour() {
    const { names, E } = gdParse(document.getElementById('iegraph').value, false), out = document.getElementById('iegout'), n = names.length;
    if (!n || n > 18) { out.textContent = 'Edges as "u v", separated by commas, at most 18 vertices.'; return; }
    const e2 = E.filter(([u, v]) => u !== v), t0 = performance.now(), chi = chromaticNumber(n, e2), ms = performance.now() - t0;
    // one colouring with chi colours, found greedily by backtracking for the picture
    const col = new Int32Array(n).fill(-1), adj = Array.from({ length: n }, () => []); e2.forEach(([u, v]) => { adj[u].push(v); adj[v].push(u); });
    const go = v => { if (v === n) return true; for (let c = 0; c < chi; c++) if (adj[v].every(w => col[w] !== c)) { col[v] = c; if (go(v + 1)) return true; } col[v] = -1; return false; };
    go(0);
    const loops = E.length - e2.length;
    out.innerHTML = gdDraw(names, e2, { edgeColor: () => 'gray', nodeStroke: v => GD_PALETTE[col[v] % GD_PALETTE.length] }) +
        '<p>Chromatic number ' + chi + ': ' + (chi > 1 ? (chi - 1) + ' colours fail and ' : '') + chi + ' colour' + (chi === 1 ? '' : 's') + ' succeed, each test one sum over all ' + (1 << n).toLocaleString('en-US') + ' subsets (' + ms.toFixed(0) + ' ms).' + (loops ? ' Loops ignored.' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  N <input id="ien" value="1000000" size="12"/> m <input id="iem" value="30030" size="12"/>
  <button onClick="ieCoprime()">Count coprime</button>
  <div id="ieout"></div>
  <textarea id="iegraph" rows="3" cols="60">0 1, 1 2, 2 3, 3 4, 4 0, 0 5, 1 6, 2 7, 3 8, 4 9, 5 7, 7 9, 9 6, 6 8, 8 5</textarea><br/>
  <button onClick="ieColour()">Chromatic number</button>
  <button onClick="document.getElementById('iegraph').value='a b, b c, c d, d a, a c, b d, e a, e b';ieColour()">K4 and one more</button>
  <div id="iegout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/070683933">Set Partitioning via Inclusion-Exclusion</a> - Björklund, Husfeldt and Koivisto (2009), colouring and covering in 2^n steps.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF00531932">On the Foundations of Combinatorial Theory I: Theory of Möbius Functions</a> - Rota (1964), inclusion-exclusion on any partial order.</li>',
]
page('inclusion-exclusion/index.html', 'Inclusion-Exclusion', body, 'cores/inclusion-exclusion.js', demo_js, demo_html, 'ieCoprime(); ieColour();', further)
