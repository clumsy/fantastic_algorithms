import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Put $23$ people in a room, and two of them probably share a birthday,
although there are $365$ days to choose from. Repeats come much sooner
than you'd think. Pollard's rho algorithm factors numbers with this.</p>
<p>It finds a factor $p$ of a composite number $n$ in about $\sqrt{p}$
steps, using almost no memory. Trial division needs about $p$ steps to reach the same factor.
For a $64$-bit number whose smallest factor has $31$ bits, that is
tens of thousands of steps instead of two billion divisions. I'm fond
of it because it factors numbers using the birthday paradox and <a href="../cycle-detection/index.html">Floyd's and Brent's Cycle Detection</a>, and
never needs to know $p$.</p>

<h3 id="a-walk-modulo-a-hidden-factor">A Walk Modulo a Hidden Factor</h3>
<p>Iterate a simple pseudo-random map such as $x \mapsto x^2 + 1 \bmod
n$ from $x_0 = 2$. Whatever the sequence does modulo $n$, it also does
modulo the unknown factor $p$, because reducing modulo $p$ commutes
with squaring and adding. Modulo $p$ there are only $p$ possible
values, so by the birthday paradox the sequence repeats after about
$\sqrt{p}$ steps, and from then on it cycles. Drawn as a path it looks
like the Greek letter $\rho$. Here is $n = 8383 = 83 \times 101$,
showing each $x_i$ reduced modulo $83$:</p>
<img src="img/rho.svg" alt="the sequence 2, 5, 26, 13, 4, 17, 41, 22, 70 modulo 83, which returns to 4" style="display: block; width: 85%; margin: 2em auto;"/>
<p>After a tail of $4$ steps the values cycle with period $5$: $x_9
\equiv x_4 \pmod{83}$, although $x_9 \neq x_4$ as numbers modulo $n$.</p>

<h3 id="seeing-the-collision">Seeing the Collision</h3>
<p>We cannot reduce modulo $p$ without knowing it. It's like a clock
whose hand you can't see: two moments look different, and yet the hand
is in the same place. But when $x_i
\equiv x_j \pmod p$, the difference $x_i - x_j$ is a multiple of $p$,
so $\gcd(|x_i - x_j|, n)$ is divisible by $p$. Usually the gcd is then
exactly $p$, a factor of $n$.</p>
<p>Comparing all pairs would need memory for the whole sequence.
Floyd's cycle detection compares only $x_i$ with $x_{2i}$: a tortoise
moves one step and a hare two, and once both are on the cycle the hare
catches up. In the example the gcd first exceeds $1$ at $i = 5$,
comparing $x_5$ with $x_{10}$, and equals $83$. If the gcd is $n$
itself, the walk collided modulo every factor at once; retry with a
different constant in $x^2 + c$.</p>
<p>Factoring needs one more ingredient, a fast primality test, to know
when to stop splitting. The demo's code uses Miller-Rabin with the
first $13$ primes as bases, which gives exact answers for every
number below $3.3 \times 10^{24}$. For $2147483629 \times 2147483647
\approx 4.6 \times 10^{18}$, a product of two $31$-bit primes, it took
$27{,}081$ steps and $10$ milliseconds in Node; $\sqrt{p}$ is
$46{,}341$. Brent's variant speeds this up by replacing most gcds with
one multiplication each.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>rho(n) {
  for c in 1, 2, ... {
    let x = 2, y = 2, d = 1
    while d = 1 {
      x <- f(x); y <- f(f(y))          # f(x) = x^2 + c mod n
      d <- gcd(|x - y|, n)
    }
    if d != n then return d
  }
}

factor(n) = if <a href="../miller-rabin/index.html">is_prime</a>(n) then [n] else factor(d) ++ factor(n / d), with d = rho(n)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can factor any integer (up to about $25$ digits works
well). The step count is the total number of tortoise steps over all
the splits.</p>
'''
demo_js = ESC + r'''

function prRun() {
    const raw = document.getElementById('prn').value.replace(/[\s,_]/g, ''), out = document.getElementById('prout');
    if (!/^\d+$/.test(raw) || raw.length > 40) { out.innerHTML = '<p>enter a positive integer of at most 40 digits</p>'; return; }
    const n = BigInt(raw);
    if (n < 2n) { out.innerHTML = '<p>' + raw + ' has no prime factors</p>'; return; }
    const st = { steps: 0 }, t = performance.now(), f = factor(n, st), ms = performance.now() - t;
    const grouped = []; f.forEach(p => { const g = grouped[grouped.length - 1]; if (g && g[0] === p) g[1]++; else grouped.push([p, 1]); });
    const small = f[0];
    out.innerHTML = '<p>' + escapeHtml(raw) + ' = <b>' + grouped.map(([p, e]) => p + (e > 1 ? '<sup>' + e + '</sup>' : '')).join(' × ') + '</b></p><p>' +
        (f.length === 1 ? 'Prime (Miller-Rabin), no walk needed. ' : st.steps === 0 ? 'Every factor was a prime below 10, found by trial division; no walk needed. ' : st.steps.toLocaleString() + ' steps of the walk; √(smallest factor) ≈ ' + Math.round(Math.sqrt(Number(small))).toLocaleString() + '. ') +
        ms.toFixed(1) + ' ms.</p>';
}
function prExample(s) { document.getElementById('prn').value = s; prRun(); }
'''
demo_html = r'''
<div id="demo">
  <label>n <input type="text" id="prn" value="8383" size="30" /></label>
  <button onClick="prRun()">Factor</button><br/>
  <button onClick="prExample('4611685975477714963')">two 31-bit primes</button>
  <button onClick="prExample('998244359987710471')">998244353 × 1000000007</button>
  <button onClick="prExample('18446744073709551617')">2^64 + 1</button>
  <button onClick="prExample('1000000000000000000000000')">10^24</button>
  <div id="prout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01933667">A Monte Carlo Method for Factorization</a> - Pollard (1975), the original paper.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01933190">An Improved Monte Carlo Factorization Algorithm</a> - Brent (1980), with batched gcds and his cycle-finding method.</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/factorization.html">Integer factorization</a> - cp-algorithms, comparing trial division, Pollard\'s p − 1 and rho.</li>',
]
page('pollard-rho/index.html', "Pollard's Rho", body, 'cores/pollard-rho.js', demo_js, demo_html, 'prRun();', further)
