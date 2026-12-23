import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On a clock with $7$ hours, what is one divided by $3$? There are no
fractions there, but there is a number that does the job: $5$, because
$3 \cdot 5 = 15$ is $1$ on that clock. Multiplying by $5$ undoes
multiplying by $3$.</p>
<p>Such a number is a modular inverse: for $a$ and $m$
with $\gcd(a, m) = 1$, the number $a^{-1}$ with $a \cdot a^{-1} \equiv 1
\pmod m$. It makes division possible modulo $m$. One inverse costs a
run of the extended Euclidean algorithm, or a modular exponentiation
when $m$ is prime, both $O(\log m)$ steps and both much slower than a
multiplication.</p>
<p>Montgomery's trick inverts $n$ numbers for the price of
<em>one</em> inversion and $3(n - 1)$ multiplications. Elliptic curve
cryptography relies on it, since adding points needs a division
modulo $p$, and so do batch signature checks and the many fractions of
combinatorics modulo a prime.</p>
<p>For all inverses of $1, \dots, n$ modulo a
prime there is an even simpler linear recurrence, and inverse
factorials give binomial coefficients in $O(1)$ each. Peter Montgomery
described the trick in 1987, in his paper on speeding up factorisation
with elliptic curves.</p>
<p>I like it because it pays for one division and
gets the rest by multiplying.</p>

<h3 id="one-inverse">One Inverse</h3>
<p>The <a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a> finds $x, y$ with $ax + my = \gcd(a, m)$. When the gcd is
$1$, reducing modulo $m$ leaves $ax \equiv 1$, so $x \bmod m$ is the
inverse, and if the gcd is larger no inverse exists. That works for any
modulus in $O(\log m)$ divisions. For a prime $p$, Fermat's little
theorem $a^{p-1} \equiv 1$ gives $a^{-1} = a^{p-2}$, computed by
<a href="../binary-exponentiation/index.html">Binary Exponentiation</a> in about $2 \log_2 p$ multiplications. Euler's
theorem extends that to $a^{\varphi(m) - 1}$ for any $m$, if $\varphi(m)$
is known. Either way, an inversion costs tens to hundreds of times a
multiplication.</p>

<h3 id="montgomerys-trick">Montgomery's Trick</h3>
<p>To invert $a_1, \dots, a_n$, first compute the prefix products
$c_i = a_1 a_2 \cdots a_i$, which takes $n - 1$ multiplications. Invert
only the last one, $c_n^{-1}$. Then walk back: since
$c_i = c_{i-1} a_i$,
$$a_i^{-1} = c_{i-1} \cdot c_i^{-1}, \qquad c_{i-1}^{-1} = c_i^{-1} \cdot a_i,$$
two multiplications per step, $2(n - 1)$ in all. At the end, $c_1^{-1}$
is $a_1^{-1}$ itself. If any $a_i$ has no inverse, neither has $c_n$, and
the single inversion reports it; then the culprit has to be found
separately.</p>
<img src="img/batch.svg" alt="four numbers 3, 5, 4, 7 modulo 11: prefix products 3, 4, 5, 2 computed left to right, one inversion of 2 giving 6, then a walk back right to left producing the inverses 8, 3, 9, 4" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="all-inverses-up-to-n">All Inverses up to n</h3>
<p>When the numbers are $1, 2, \dots, n$ and the modulus is a prime
$p > n$, divide $p$ by $i$:
$$p = q i + r, \qquad q = \lfloor p / i \rfloor, \quad r = p \bmod i < i. \tag{1}$$
Reading (1) modulo $p$, the left side is $0$:
$$q i + r \equiv 0 \pmod p. \tag{2}$$
Multiplying both sides of (2) by $i^{-1} r^{-1}$ turns $q i$ into $q r^{-1}$ and $r$ into $i^{-1}$, so
$q r^{-1} + i^{-1} \equiv 0$. Moving $q r^{-1}$ across and writing $q$ and $r$ out from (1):
$$i^{-1} \equiv -\left\lfloor \frac{p}{i} \right\rfloor \cdot (p \bmod i)^{-1} \pmod p,$$
and $p \bmod i$ is smaller than $i$, so its inverse is already in the
table. One multiplication per entry: all $n$ inverses in $O(n)$.</p>
<p>Modulo $11$, take $i = 4$: $11 = 2 \cdot 4 + 3$. The inverse of $3$ is
$4$, already known, so the inverse of $4$ is $-2 \cdot 4 = -8$, which is
$3$. And indeed $4 \cdot 3 = 12$, which is $1$ modulo $11$.</p>
<p>Binomial coefficients modulo a prime need $1 / k!$ instead. Compute
$n!$, invert it once, and walk down with
$1/(k - 1)! = k \cdot 1/k!$: another single inversion. Then
$\binom{n}{k} = n! \cdot (1/k!) \cdot (1/(n-k)!)$ costs two
multiplications. $\binom{1000}{500} \bmod (10^9 + 7) = 159835829$.</p>

<h3 id="wilsons-theorem">Pairing Inverses: Wilson's Theorem</h3>
<p>Modulo a prime $p$, every nonzero residue has exactly one inverse, so the
residues $1, \dots, p - 1$ fall into pairs $\{a, a^{-1}\}$ that multiply to
$1$. A residue is its own inverse only if $a^2 \equiv 1$, that is
$p \mid (a - 1)(a + 1)$, which leaves $a = 1$ and $a = p - 1$. Multiply
all the residues together: each pair contributes $1$, and the two loners
contribute $1 \cdot (p - 1)$. That is Wilson's theorem,
$$(p - 1)! \equiv -1 \pmod p.$$
For a composite $n$ the product is not $-1$, because a factor $d$ of $n$
divides both $(n - 1)!$ and $n$. So the theorem is a primality test,
but a useless one, since computing a factorial modulo $n$ takes $n$
multiplications. Modulo $11$ the pairs are $2 \cdot 6$, $3 \cdot 4$,
$5 \cdot 9$ and $7 \cdot 8$, and $10! = 3{,}628{,}800 \equiv 10$:</p>
<img src="img/wilson.svg" alt="the residues 1 to 10 modulo 11 on a circle; chords join 2 and 6, 3 and 4, 5 and 9, 7 and 8, each pair multiplying to 1 modulo 11; 1 and 10 are red, their own inverses, so 10 factorial is 1 times 10, which is -1 modulo 11" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>batch_inverse(a[1..n], m) {
  c[1] <- a[1]
  for i in 2 .. n: c[i] <- c[i - 1] * a[i] mod m      # prefix products
  t <- inverse(c[n], m)                                # the only inversion
  for i in n down to 2 {
    out[i] <- t * c[i - 1] mod m                       # a[i]^-1
    t <- t * a[i] mod m                                # c[i - 1]^-1
  }
  out[1] <- t
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter numbers and a modulus to see the prefix products, the single
inversion and the walk back, with the multiplications counted. The
growth chart inverts $n$ random numbers modulo the 255-bit prime
$2^{255} - 19$, one by one with extended Euclid and with Montgomery's
trick. Both grow linearly; the gap between the lines is the cost of an
inversion against three multiplications, about $25$ times in Node for
numbers this size.</p>
'''
demo_js = ESC + r'''

function miRun() {
    const out = document.getElementById('miout');
    try {
        const m = BigInt(document.getElementById('mim').value.trim());
        const a = document.getElementById('mia').value.split(/[\s,]+/).filter(Boolean).map(s => BigInt(s));
        if (m < 2n || !a.length) throw new Error('a modulus of at least 2 and some numbers');
        const cnt = {}, inv = batchInverse(a, m, cnt);
        if (!inv) {
            const bad = a.filter(x => inverseEuclid(x, m) === null);
            throw new Error('no inverse for ' + bad.join(', ') + ': ' + (bad.length > 1 ? 'they share' : 'it shares') + ' a factor with ' + m + ', so the product has no inverse either');
        }
        const c = []; a.forEach((x, i) => c.push(i ? c[i - 1] * x % m : x % m));
        let rows = '<table class="mitab"><tr><th>i</th><th>a</th><th>prefix product c</th><th>a<sup>-1</sup></th><th>check a &middot; a<sup>-1</sup></th></tr>';
        a.forEach((x, i) => rows += '<tr><td>' + (i + 1) + '</td><td>' + x + '</td><td>' + c[i] + '</td><td>' + inv[i] + '</td><td>' + (x * inv[i] % m) + '</td></tr>');
        out.innerHTML = rows + '</table><p>' + a.length + ' inverses with 1 inversion (of ' + c[c.length - 1] + ', giving ' + inverseEuclid(c[c.length - 1], m) + ') and ' + cnt.muls + ' multiplications; one by one would take ' + a.length + ' inversions.</p>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
const MI_P = (1n << 255n) - 19n;                 // the prime of Curve25519
function miGrowth() {
    growthChart(document.getElementById('migrowth'), { sizes: [1000, 4000, 16000],
        make: n => Array.from({ length: n }, () => { let x = 0n; for (let k = 0; k < 8; k++) x = (x << 32n) | BigInt(Math.floor(Math.random() * 2 ** 32)); return x % MI_P || 1n; }),
        methods: [{ name: "Montgomery's trick", run: a => batchInverse(a, MI_P).reduce((s, v) => (s + v) % MI_P, 0n), order: n => n },
                  { name: 'one by one (Euclid)', run: a => a.map(x => inverseEuclid(x, MI_P)).reduce((s, v) => (s + v) % MI_P, 0n), order: n => n }],
        same: (x, y) => x === y });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<style>.mitab { border-collapse: collapse; font-size: 0.8em; margin: 0.5em 0; } .mitab td, .mitab th { padding: 0.1em 0.6em; text-align: right; }</style>
<div id="demo">
  <p><label>numbers <input id="mia" value="3, 5, 4, 7" size="30" onchange="miRun()" /></label>
  <label>modulus <input id="mim" value="11" size="12" onchange="miRun()" /></label>
  <button onClick="miRun()">Invert all</button>
  <button onClick="document.getElementById('mia').value = '2 3 4 5 6 7 8 9 10 11 12'; document.getElementById('mim').value = '1000000007'; miRun()">mod 10^9 + 7</button></p>
  <div id="miout"></div>
  <div id="migrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1987-0866113-7">Speeding the Pollard and Elliptic Curve Methods of Factorization</a> - Montgomery (1987), where the trick appears.</li>',
 '<li><a href="../linear-sieve/index.html">Linear Sieve</a> - another table over 1..n filled in one pass.</li>',
]
page('modular-inverse/index.html', 'Modular Inverses and Montgomery\u2019s Trick', body, 'cores/modular-inverse.js', demo_js, demo_html, 'miRun(); miGrowth();', further)
