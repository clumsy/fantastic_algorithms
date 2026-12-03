import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>This post describes the linear sieve of Gries and Misra, which finds
all primes up to $n$ and, for every number, its smallest prime factor,
in $O(n)$ time. The sieve of Eratosthenes crosses out each composite
once per prime factor, $O(n \log \log n)$ in total. The linear sieve
crosses each composite out exactly once. The table of smallest factors
is the real prize: with it, any number up to $n$ factors in $O(\log n)$
steps, which is what number-theory contest problems need. I'm fond of it
because one comparison decides who is responsible for each
composite.</p>

<h3 id="one-owner-per-composite">One Owner per Composite</h3>
<p>Every composite $m$ can be written in exactly one way as $m = p
\cdot i$ with $p$ its smallest prime factor, and then $p \leq$ the
smallest prime factor of $i$. So loop over $i$ from $2$ to $n$; for
each prime $p$ found so far, cross out $p \cdot i$ and record $p$ as its
smallest factor, but stop as soon as $p$ exceeds $i$'s own smallest
factor. Each composite is reached once, by its owner:</p>
<img src="img/sieve.svg" alt="numbers 2 to 71: primes outlined, composites shaded by their smallest prime factor" style="display: block; width: 75%; margin: 2em auto;"/>
<p>For example $i = 15$, whose smallest factor is $3$, crosses out
$2 \cdot 15 = 30$ and $3 \cdot 15 = 45$, but not $5 \cdot 15 = 75$,
which belongs to $3 \cdot 25$.</p>
<p>Up to $10^6$, Eratosthenes writes to its table $2{,}122{,}048$ times;
the linear sieve writes $921{,}501$ times, once per composite. In
practice the classic sieve's simple inner loop is just as fast for
finding primes: both took about $45$ milliseconds up to $10^7$ in
Node. The linear sieve wins when you also want the factor table, or
values of multiplicative functions such as Euler's $\varphi$, which it
can fill in the same loop.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>linear_sieve(n) {
  spf[2..n] <- 0; primes <- []
  for i in 2 .. n {
    if spf[i] = 0 { spf[i] <- i; append i to primes }
    for p in primes while p <= spf[i] and p * i <= n:
      spf[p * i] <- p
  }
}

factor(m) = while m > 1: output spf[m]; m <- m / spf[m]
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can sieve up to $n$ and factor any number up to it.</p>
'''
demo_js = ESC + r'''

function lsGrowth() {
    growthChart(document.getElementById('lsgrowth'), { sizes: [100000, 1000000, 10000000],
        make: n => n,
        methods: [{ name: 'linear sieve', run: n => linearSieve(n).primes.length, order: n => n },
                  { name: 'Eratosthenes', run: n => eratosthenes(n).length, order: n => n * Math.log(Math.log(n)) }],
        same: (a, b) => a === b });
}

let lsT = null;
function lsSieve() {
    const n = Math.max(2, Math.min(5e7, parseInt(document.getElementById('lsn').value, 10) || 1e6));
    let t = performance.now(); lsT = linearSieve(n); lsT.n = n; const tl = performance.now() - t;
    const st = { writes: 0 }; t = performance.now(); eratosthenes(n, st); const te = performance.now() - t;
    document.getElementById('lsinfo').innerHTML = '<p>' + lsT.primes.length.toLocaleString() + ' primes up to ' + n.toLocaleString() + ', the largest ' + lsT.primes[lsT.primes.length - 1].toLocaleString() + '. Linear sieve ' + tl.toFixed(0) + ' ms, ' + (n - 1 - lsT.primes.length).toLocaleString() + ' writes; Eratosthenes ' + te.toFixed(0) + ' ms, ' + st.writes.toLocaleString() + ' writes.</p>';
    lsFactor();
}
function lsFactor() {
    const m = parseInt(document.getElementById('lsm').value, 10), out = document.getElementById('lsout');
    if (!lsT || !(m >= 2 && m <= lsT.n)) { out.innerHTML = '<p>enter a number from 2 to ' + (lsT ? lsT.n.toLocaleString() : 'n') + '</p>'; return; }
    const f = factorize(m, lsT.spf), g = []; f.forEach(p => { const l = g[g.length - 1]; if (l && l[0] === p) l[1]++; else g.push([p, 1]); });
    out.innerHTML = '<p>' + m.toLocaleString() + ' = ' + g.map(([p, e]) => p + (e > 1 ? '<sup>' + e + '</sup>' : '')).join(' × ') + (f.length === 1 ? ' (prime)' : '') + ', in ' + f.length + (f.length === 1 ? ' lookup' : ' lookups') + '.</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>n <input type="number" id="lsn" value="1000000" min="2" max="50000000" style="width: 9em;" /></label>
  <button onClick="lsSieve()">Sieve</button>
  <div id="lsinfo"></div>
  <label>factor <input type="number" id="lsm" value="720720" style="width: 9em;" oninput="lsFactor()" /></label>
  <div id="lsout"></div>
  <p>The growth chart times both methods on all primes up to n; the linear sieve also records every number's smallest prime factor, and $\\log \\log n$ grows so slowly that the two lines stay almost parallel.</p>
  <div id="lsgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/359657.359660">A Linear Sieve Algorithm for Finding Prime Numbers</a> - Gries and Misra (1978).</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/prime-sieve-linear.html">Linear sieve</a> - cp-algorithms.</li>',
 '<li><a href="../pollard-rho/index.html">Pollard\'s Rho</a> - factoring numbers far too large for a table.</li>',
]
page('linear-sieve/index.html', 'The Linear Sieve', body, 'cores/linear-sieve.js', demo_js, demo_html, 'lsSieve(); lsGrowth();', further)
