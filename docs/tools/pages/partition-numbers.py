import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In how many ways can you split a pile of $4$ stones into smaller piles,
or leave it as it is? In five. For a pile of $100$ stones there are
$190{,}569{,}292$ ways. Nobody could list them, but about a thousand
additions give you the number.</p>
<p>These are the partition numbers: $p(n)$ is the
number of ways to write $n$ as a sum of positive integers when the order
does not matter: $p(4) = 5$, for $4$, $3 + 1$, $2 + 2$, $2 + 1 + 1$ and
$1 + 1 + 1 + 1$. The usual coin-change DP builds the table up to $N$ in
$O(N^2)$; Euler's pentagonal number theorem gives a recurrence with only
about $1.6\sqrt{n}$ terms, so the table costs $O(N \sqrt{N})$. In
programming, partition counts turn up in counting problems directly and
as the number of conjugacy classes of permutations (cycle types), and
the same recurrence trick works for any product of the form
$\prod_k (1 - x^k)^{\pm 1}$. I like it because a product of infinitely
many factors multiplies out to almost nothing.</p>

<h3 id="the-pentagonal-number-theorem">The Pentagonal Number Theorem</h3>
<p>Each part size $k$ can appear any number of times, so the generating
function of partitions is
$$\sum_n p(n) x^n = \prod_{k \ge 1} \frac{1}{1 - x^k}. \tag{1}$$
Euler found, around 1750, that the reciprocal multiplies out to a
sparse series:
$$\prod_{k \ge 1} (1 - x^k) = \sum_{j = -\infty}^{\infty} (-1)^j x^{j(3j - 1)/2} = 1 - x - x^2 + x^5 + x^7 - x^{12} - x^{15} + \dots \tag{2}$$
The exponents $j(3j - 1)/2$ for $j = 0, \pm 1, \pm 2, \dots$ are the
<em>generalised pentagonal numbers</em>, and the signs come in pairs:</p>
<img src="img/pentagonal.svg" alt="the coefficients of the infinite product up to x to the 60: plus one at 0, 5, 7, 22, 26, 51, 57, minus one at 1, 2, 12, 15, 35, 40, zero elsewhere" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Franklin's 1881 proof is combinatorial: the coefficient of $x^n$ counts
partitions of $n$ into distinct parts, $+1$ for an even number of parts
and $-1$ for an odd number. Franklin pairs them off: either take away the
smallest part, say $s$, and add $1$ to each of the $s$ largest parts, or
do the reverse, whichever the shape allows. Paired partitions differ by
one part, so their signs cancel, and only when $n$ is pentagonal is one
shape left over.</p>

<h3 id="the-recurrence">The Recurrence</h3>
<p>The products in (1) and (2) are reciprocals, so the two series multiply to $1$. For $n \ge 1$ the
coefficient of $x^n$ in their product is therefore zero. Collecting it, each term $\pm x^g$ of (2) meets the term
$p(n - g) x^{n - g}$ of (1):
$$p(n) - p(n - 1) - p(n - 2) + p(n - 5) + p(n - 7) - \dots = 0,$$
and moving everything but $p(n)$ to the other side gives
$$p(n) = p(n - 1) + p(n - 2) - p(n - 5) - p(n - 7) + p(n - 12) + p(n - 15) - \dots$$
over the pentagonal numbers up to $n$, with $p(0) = 1$. The first values
are $1, 1, 2, 3, 5$. From them, $p(5) = 5 + 3 - 1 = 7$, then
$p(6) = 7 + 5 - 1 = 11$ and $p(7) = 11 + 7 - 2 - 1 = 15$.</p>
<p>There are about
$2\sqrt{2n/3}$ of them, so the whole table up to $N$ takes
$O(N\sqrt{N})$ additions, and only additions, which keeps it simple
modulo any number. Exact values grow like
$e^{\pi\sqrt{2n/3}} / (4n\sqrt{3})$ (Hardy and Ramanujan, 1918):
$p(1000)$ has $32$ digits, so the demo uses BigInt for exact values. The
table modulo $998{,}244{,}353$ up to $200{,}000$ took under a second in
Node.</p>
<p>The demo's code matched the coin-change DP for every $n$ up to
$1{,}500$, gave the known $p(100) = 190{,}569{,}292$, and satisfies
Ramanujan's congruences: $5$ divides $p(5k + 4)$, $7$ divides $p(7k + 5)$
and $11$ divides $p(11k + 6)$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>partitions(N) {
  p[0] <- 1
  for n = 1 .. N {
    p[n] <- 0
    for k = 1, 2, ... while k * (3 * k - 1) / 2 <= n {
      s <- +1 if k odd else -1
      p[n] += s * p[n - k * (3 * k - 1) / 2]
      if k * (3 * k + 1) / 2 <= n:
        p[n] += s * p[n - k * (3 * k + 1) / 2]
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can compute $p(n)$ exactly, compare it with the
Hardy-Ramanujan estimate, and see the terms of the recurrence for it.
For small $n$ it also lists the partitions.</p>
'''
demo_js = ESC + r'''

function pnRun() {
    const out = document.getElementById('pnout'), n = Math.floor(+document.getElementById('pnn').value);
    if (!(n >= 0) || n > 20000) { out.textContent = 'n must be between 0 and 20,000 for the exact demo.'; return; }
    const t0 = performance.now(), p = partitions(n), ms = performance.now() - t0, v = p[n];
    const terms = [];
    for (let k = 1; k * (3 * k - 1) / 2 <= n; k++) {
        const sign = k % 2 ? '+' : '−';
        for (const g of [k * (3 * k - 1) / 2, k * (3 * k + 1) / 2]) if (g <= n) terms.push(sign + ' p(' + (n - g) + ')');
    }
    const est = n ? hardyRamanujan(n) : 1, digits = v.toString();
    let html = '<p>p(' + n + ') = ' + (digits.length > 80 ? digits.slice(0, 40) + '…' + digits.slice(-20) + ' (' + digits.length + ' digits)' : BigInt(digits).toLocaleString('en-US')) +
        ', computed with the whole table in ' + ms.toFixed(1) + ' ms.</p>';
    if (n) html += '<p>Hardy-Ramanujan estimate: ' + (est < 1e21 ? Math.round(est).toLocaleString('en-US') : est.toPrecision(6)) + ', ' + ((est / Number(v) - 1) * 100).toFixed(2) + '% too high.</p>';
    if (n) html += '<p>' + terms.length + ' terms: p(' + n + ') = ' + (terms.length > 24 ? terms.slice(0, 12).join(' ') + ' … ' + terms.slice(-4).join(' ') : terms.join(' ')).replace(/^\+ /, '') + '.</p>';
    if (n <= 12) {                               // list them, largest part first
        const list = [], go = (left, max, parts) => { if (!left) { list.push(parts.join(' + ') || '0'); return; } for (let k = Math.min(left, max); k >= 1; k--) go(left - k, k, [...parts, k]); };
        go(n, n, []);
        html += '<p>' + list.join(', ') + '.</p>';
    }
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>n <input id="pnn" size="6" value="100"/></label>
  <button onClick="pnRun()">Compute</button>
  <button onClick="document.getElementById('pnn').value = 7; pnRun()">n = 7</button>
  <div id="pnout"></div>
</div>'''
further = [
 '<li>De partitione numerorum - Euler (1753), Novi Commentarii academiae scientiarum Petropolitanae 3, with the pentagonal number theorem.</li>',
 '<li>Sur le développement du produit infini (1 − x)(1 − x²)(1 − x³)… - Franklin (1881), Comptes Rendus 92, the bijective proof.</li>',
 '<li><a rel="external" href="https://doi.org/10.1112/plms/s2-17.1.75">Asymptotic Formulae in Combinatory Analysis</a> - Hardy and Ramanujan (1918).</li>',
]
page('partition-numbers/index.html', 'Partition Numbers by the Pentagonal Theorem', body, 'cores/partition-numbers.js', demo_js, demo_html, 'pnRun();', further)
