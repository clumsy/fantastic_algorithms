import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Is this number of three hundred digits prime? You can't try all the
possible divisors. The universe wouldn't last long enough. But you can
question the number, and ask things that every prime gets right. One
wrong answer, and it is exposed.</p>
<p>That's the Miller-Rabin primality test. It takes milliseconds and
never tries to factor the number. Each round picks a base $a$ and checks a property
every prime has; a composite number fails it for at least three
quarters of the bases. So $k$ random rounds leave a chance below $4^{-k}$
of calling a composite prime, and for numbers below $3.3 \times 10^{24}$
a fixed set of $13$ bases makes the test exact. It is how RSA and
Diffie-Hellman keys get their primes. Miller gave a deterministic version
in 1976 that relies on the generalised Riemann hypothesis, and Rabin
made it a randomised test in 1980. I'm fond of it because it turns
"probably prime" into a statement with an error bar you can make as
small as you like.</p>

<h3 id="square-roots-of-one">Square Roots of One</h3>
<p>Fermat's little theorem says $a^{n-1} \equiv 1 \pmod n$ for a prime
$n$ and any $a$ it doesn't divide, so a base where this fails proves $n$
composite. But some composites, the Carmichael numbers such as $561 = 3
\cdot 11 \cdot 17$, satisfy it for every base coprime to them. Miller-Rabin
adds a second property of primes: modulo a prime, the only square roots
of $1$ are $1$ and $-1$, since $x^2 - 1 = (x - 1)(x + 1)$ and a prime
divides a product only by dividing a factor.</p>
<p>Modulo $15$, for example, $4^2 = 16 \equiv 1$, although $4$ is neither
$1$ nor $-1$. No prime would allow that, so $15$ is not a prime, and we
know it without having found a divisor.</p>
<p>Write $n - 1 = 2^s d$ with $d$ odd, and compute $a^d$, then square
it $s$ times to reach $a^{n-1}$. For a prime the sequence either starts
at $1$, or reaches $-1$ at some point, after which it is $1$. If it
reaches $1$ any other way, the number before was a square root of $1$
other than $\pm 1$, and $n$ is composite; if it never reaches $1$, Fermat
already fails. For $561$ and $a = 2$:</p>
<img src="img/witness.svg" alt="the sequence 263, 166, 67, 1, 1 of repeated squares of 2 to the 35 modulo 561; 67 squared is 1 although 67 is not plus or minus 1" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="how-many-liars">How Many Liars</h3>
<p>A base that lets a composite pass is a <em>strong liar</em> for it.
Monier and Rabin proved that a composite odd $n > 9$ has at most
$\varphi(n)/4$ strong liars, fewer than a quarter of the bases. Below
$3{,}000$ the largest share found by the demo's code was $23.7\%$, for
$1891 = 31 \cdot 61$; most composites have far fewer liars. With $k$
independent random bases, a composite survives with probability below
$4^{-k}$, and in practice much less.</p>
<p>For numbers of bounded size, fixed bases suffice. Checked
exhaustively, the first $13$ primes as bases are correct for every $n <
3.3 \times 10^{24}$: the smallest composite they all miss is
$3{,}317{,}044{,}064{,}679{,}887{,}385{,}961{,}981$, which the demo's code
calls prime with those bases alone and composite once random bases are
added. One round costs a modular exponentiation, $O(\log n)$
multiplications, so the whole test is $O(k \log^3 n)$ with schoolbook
multiplication. Agrawal, Kayal and Saxena found a deterministic
polynomial test in 2002, but it is far slower in practice.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>is_witness(a, n) {                        # does a prove n composite?
  write n - 1 = 2^s * d with d odd
  x <- a^d mod n
  if x = 1 or x = n - 1 then return false
  repeat s - 1 times {
    x <- x^2 mod n
    if x = n - 1 then return false
    if x = 1 then return true               # a square root of 1 other than ±1
  }
  return true                               # a^(n-1) != 1: Fermat fails
}

is_probable_prime(n, k) = no base among k random a in [2, n-2] is a witness
</code></pre>

<h3 id="demo">Demo</h3>
<p>Test any number, see the squaring sequence for each fixed base, and
count the strong liars of a small composite.</p>
'''
demo_js = ESC + r'''

function mrRun() {
    const out = document.getElementById('mrout');
    let n;
    try { n = BigInt(document.getElementById('mrn').value.trim()); } catch (e) { out.innerHTML = '<p>Enter a whole number.</p>'; return; }
    if (n < 5n || n % 2n === 0n) { out.innerHTML = '<p>' + n + ' is ' + (isProbablePrime(n) ? 'prime' : 'not prime') + '; the squaring sequences need an odd n ≥ 5.</p>'; return; }
    const t = performance.now(), prime = isProbablePrime(n, 8), ms = performance.now() - t;
    let d = n - 1n, s = 0; while ((d & 1n) === 0n) { d >>= 1n; s++; }
    const rows = SMALL_PRIMES.filter(a => a < n - 1n).slice(0, 6).map(a => {
        const tr = [], w = isWitness(a, n, tr), short = x => { const v = x === n - 1n ? '−1' : String(x); return v.length > 14 ? v.slice(0, 6) + '…' + v.slice(-6) : v; };
        return '<tr><td>' + a + '</td><td style="font-family: monospace;">' + tr.map(short).join(' → ') + '</td><td>' + (w ? '<b style="color: red;">witness</b>' : 'passes') + '</td></tr>';
    }).join('');
    out.innerHTML = '<p>n − 1 = 2^' + s + ' · ' + (String(d).length > 30 ? String(d).slice(0, 12) + '…' : d) + '. <b>' + (prime ? 'Prime' : 'Composite') + '</b> (13 fixed bases and 8 random ones, ' + ms.toFixed(1) + ' ms).</p><table class="trace"><tr><th>a</th><th>a^d, then squares</th><th></th></tr>' + rows + '</table>';
}
function mrLiars() {
    const n = BigInt(document.getElementById('mrl').value || 0), out = document.getElementById('mrlout');
    if (n < 9n || n > 200000n || n % 2n === 0n || isProbablePrime(n)) { out.textContent = 'Enter an odd composite from 9 to 200,000.'; return; }
    const f = liarFraction(n);
    out.textContent = Math.round(f * Number(n - 3n)) + ' of the ' + (n - 3n) + ' bases from 2 to n − 2 are strong liars for ' + n + ': ' + (100 * f).toFixed(2) + '%, below the bound of 25%.';
}
'''
demo_html = r'''
<div id="demo">
  <label>n <input type="text" id="mrn" value="561" size="40" oninput="mrRun()" /></label>
  <button onClick="document.getElementById('mrn').value = (2n ** 127n - 1n).toString(); mrRun()">2^127 − 1</button>
  <button onClick="document.getElementById('mrn').value = '3317044064679887385961981'; mrRun()">Fools 13 bases</button>
  <div id="mrout"></div>
  <label>liars of <input type="number" id="mrl" value="1891" style="width: 7em;" oninput="mrLiars()" /></label>
  <p id="mrlout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/S0022-0000(76)80043-8">Riemann\'s Hypothesis and Tests for Primality</a> - Miller (1976), the deterministic test under the generalised Riemann hypothesis.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0022-314X(80)90084-0">Probabilistic Algorithm for Testing Primality</a> - Rabin (1980), the randomised test and the bound on liars.</li>',
 '<li><a rel="external" href="https://doi.org/10.1090/mcom/3134">Strong Pseudoprimes to Twelve Prime Bases</a> - Sorenson and Webster (2016), the deterministic range for small prime bases.</li>',
 '<li><a href="../pollard-rho/index.html">Pollard\'s Rho</a> - once a number is known to be composite, finding a factor.</li>',
]
page('miller-rabin/index.html', 'Miller-Rabin Primality Test', body, 'cores/miller-rabin.js', demo_js, demo_html, 'mrRun(); mrLiars();', further)
