import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On a clock with $11$ hours, what is one divided by $3$? There are no
fractions on a clock. But there is a number that does the job: $4$. Three times
$4$ is $12$, and twelve hours after midnight this clock shows $1$.</p>
<p>So multiplying by $4$ undoes multiplying by $3$. Take $5$, times $3$ is $15$,
which the clock shows as $4$. Times $4$ is $16$, and the clock shows $5$ again.
Such a number is called a modular inverse, and it is how you divide when only
remainders are kept.</p>
<p>Finding an inverse is slow: it costs tens to hundreds of times as much as a
multiplication. If you need a million of them, you don't have to pay a million
times. Montgomery's trick finds one inverse, and gets all the others from it with
three multiplications each.</p>
<p>Elliptic curve cryptography relies on this, because adding points needs a
division. Peter Montgomery described the trick in 1987, in his paper on faster
factoring with elliptic curves.</p>
<p>I like it because it pays for one division and gets the rest by
multiplying.</p>

<h3 id="one-inverse">One Inverse</h3>
<p>The simplest way is to try. Go around the clock in steps of $3$ and stop at $1$:
the clock shows $3$, $6$, $9$, and then $1$. That took $4$ steps, so $4$ is the
inverse of $3$. You write $3^{-1} \equiv 4 \pmod{11}$, and $11$ is called the
modulus.</p>
<p>Trying works for $11$. For a modulus with $80$ digits it would never end. Two
faster ways are known.</p>
<p><b>Euclid's way.</b> Divide $11$ by $3$ and go on with what is left over:
$$11 = 3 \cdot 3 + 2, \tag{1}$$
$$3 = 1 \cdot 2 + 1. \tag{2}$$
Now read this backwards. By (2), $1 = 3 - 2$. By (1), the $2$ is $11 - 3 \cdot 3$. Put
that in, and $1 = 3 - (11 - 3 \cdot 3) = 4 \cdot 3 - 11$. The clock doesn't notice the
$11$, so $4 \cdot 3$ is $1$ there. The
<a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a> does exactly
this for numbers of any size, in $O(\log m)$ divisions for a modulus $m$.</p>
<p><b>Fermat's way.</b> If the modulus is a prime $p$, Fermat's little theorem says
$a^{p-1} \equiv 1$ for every $a$ that isn't a multiple of $p$. So $a$ times $a^{p-2}$
is $1$, and $a^{p-2}$ is the inverse. Here $3^9 = 19{,}683$, and that is $4$ modulo
$11$. <a href="../binary-exponentiation/index.html">Binary Exponentiation</a> computes
such a power with about $2 \log_2 p$ multiplications.</p>
<p><b>Sometimes there is none.</b> On a clock with $12$ hours, steps of $3$ show $3, 6,
9, 12$ and then $3$ again. They never reach $1$, because $3$ and $12$ share the factor
$3$. A number $a$ has an inverse modulo $m$ exactly when the two share no factor.</p>

<h3 id="montgomerys-trick">Montgomery's Trick</h3>
<p>Start with two numbers. You want the inverses of $3$ and $5$, but you want to pay for
only one. Multiply them: $3 \cdot 5 = 15$, which is $4$ on the clock. Find the inverse of
that, which is $3$, since $4 \cdot 3 = 12$. So you know one divided by $3 \cdot 5$.</p>
<p>Multiply it by $5$, and the $5$ cancels:
$$\frac{1}{3 \cdot 5} \cdot 5 = \frac13.$$
On the clock that is $3 \cdot 5 = 15$, so the inverse of $3$ is $4$. Multiply it by $3$
instead, and the $3$ cancels. That gives $3 \cdot 3 = 9$, the inverse of $5$. Indeed,
$5 \cdot 9 = 45$ is $1$ on the clock.</p>
<p><b>Three numbers.</b> Take $3$, $5$ and $7$. Multiply them one after the other, and
keep every product on the way: $3$, then $4$, then $4 \cdot 7 = 28$, which is $6$. Find
the inverse of the last one: it is $2$, since $6 \cdot 2 = 12$. That is the only slow
step.</p>
<p>Now walk back. In your hand you always hold the inverse of everything that is still
left:</p>
<table class="steps">
<thead><tr><th>number</th><th>in hand</th><th>times those before</th><th>inverse</th></tr></thead>
<tbody>
<tr><td>7</td><td>2</td><td>$2 \cdot 4$</td><td class="result">8</td></tr>
<tr><td>5</td><td>3</td><td>$3 \cdot 3$</td><td class="result">9</td></tr>
<tr><td>3</td><td>4</td><td></td><td class="result">4</td></tr>
</tbody>
</table>
<p>At first you hold $2$, the inverse of $3 \cdot 5 \cdot 7$. Multiply it by the product of
$3$ and $5$, which you kept: it was $4$. The $3$ and the $5$ cancel, and $8$ is the inverse
of $7$.</p>
<p>Then take the $7$ out of your hand. Multiply the $2$ by $7$, and the $7$ cancels. That is
$14$, or $3$ on the clock, and it is the inverse of $3 \cdot 5$. This is where you were
with two numbers.</p>
<img src="img/batch.svg" alt="the numbers 3, 5 and 7 on a clock with 11 hours. Going right, the products 3, 4 and 6. One inversion turns 6 into 2. Going left, 2 times 7 gives 3, and 3 times 5 gives 4. Below, the inverses 4, 9 and 8" style="display: block; width: 62%; margin: 2em auto;"/>
<p><b>Any number of them.</b> For $a_1, \dots, a_n$, keep the products
$c_i = a_1 a_2 \cdots a_i$. Since $c_i = c_{i-1} a_i$, each step back is
$$a_i^{-1} = c_{i-1} \cdot c_i^{-1}, \qquad c_{i-1}^{-1} = c_i^{-1} \cdot a_i.$$
That is one multiplication per number on the way there and two on the way back, $3(n - 1)$
in all. For a million numbers you pay for one inversion and three million multiplications,
instead of a million inversions.</p>
<p>If one of the numbers has no inverse, the product has none either, and nothing comes out
for any of them. So look for such numbers first, above all for zeros.</p>

<h3 id="all-inverses-up-to-n">All Inverses up to n</h3>
<p>If you want the inverses of $1, 2, 3$ and so on, modulo a prime, it gets even simpler.
Each one comes from an earlier one.</p>
<p>Take $4$ on the clock with $11$ hours, when the inverse of $3$ is already known to be $4$.
Divide: $11 = 2 \cdot 4 + 3$. The clock shows $11$ as $0$, so $2 \cdot 4$ is the same as $-3$.
Divide both sides by $4$ and by $-3$. Then $\frac14$ is $-2 \cdot \frac13$, which is
$-2 \cdot 4 = -8$, or $3$ on the clock. And indeed $4 \cdot 3 = 12$.</p>
<p>For any $i$ below the prime $p$, divide in the same way:
$$p = q i + r. \tag{3}$$
Here $q$ says how often $i$ fits into $p$, and $r$ is what is left over, so it is smaller than
$i$. Modulo $p$ the left side of (3) is $0$:
$$q i + r \equiv 0 \pmod p. \tag{4}$$
Multiply both sides of (4) by $i^{-1} r^{-1}$. That turns $q i$ into $q r^{-1}$, and $r$ into
$i^{-1}$, so $q r^{-1} + i^{-1} \equiv 0$ and
$$i^{-1} \equiv -q \cdot r^{-1} \pmod p.$$
Since $r$ is smaller than $i$, its inverse is already in the table. With one
multiplication per entry, all $n$ inverses take $O(n)$ steps.</p>

<h3 id="dividing-by-factorials">Dividing by Factorials</h3>
<p>In how many ways can you choose $3$ of $6$ people? It is
$6! / (3! \cdot 3!) = 720 / 36 = 20$, which is $9$ modulo $11$.</p>
<p>You can get the $9$ without any large number. On the clock, $6!$ is $5$ and $3!$ is $6$, and
the inverse of $6$ is $2$. So the answer is $5 \cdot 2 \cdot 2 = 20$, or $9$.</p>
<p>In general, $\binom{n}{k} = n! \cdot \frac{1}{k!} \cdot \frac{1}{(n-k)!}$. Prepare the inverses
of all the factorials once. Only the largest one needs an inversion. From there walk down,
since $\frac{1}{(k-1)!} = k \cdot \frac{1}{k!}$. After that, every
binomial coefficient costs two multiplications. For
instance, $\binom{1000}{500}$ has $300$ digits, and modulo $10^9 + 7$ it is $159{,}835{,}829$.</p>

<h3 id="wilsons-theorem">Pairing Inverses: Wilson's Theorem</h3>
<p>Multiply all the numbers from $1$ to $10$ on the clock with $11$ hours. You can do it in your
head, because most of them come in pairs that undo each other: $2 \cdot 6$, $3 \cdot 4$,
$5 \cdot 9$ and $7 \cdot 8$ are all $1$. Only $1$ and $10$ are left over, since each of them is
its own inverse. So the whole product is $10$, or $-1$:</p>
<img src="img/wilson.svg" alt="the residues 1 to 10 modulo 11 on a circle; chords join 2 and 6, 3 and 4, 5 and 9, 7 and 8, each pair multiplying to 1 modulo 11; 1 and 10 are red, their own inverses, so 10 factorial is 1 times 10, which is -1 modulo 11" style="display: block; width: 80%; margin: 2em auto;"/>
<p>This works for every prime $p$. A number $a$ is its own inverse if $a \cdot a$ leaves $1$. Then
$a^2 - 1 = (a - 1)(a + 1)$ is a multiple of $p$, and so one of the two factors is. That leaves only
$a = 1$ and $a = p - 1$, and all the others form pairs. This is Wilson's theorem:
$$(p - 1)! \equiv -1 \pmod p.$$</p>
<p>If $n$ isn't a prime, the product is never $-1$. So the theorem tells primes from other numbers,
but it is useless for that. It takes $n$ multiplications, more than trying all the divisors.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># all inverses of a[1..n] modulo m, with one inversion
batch_inverse(a[1..n], m) {
  # c[i] is the product of the first i numbers
  c[1] <- a[1]
  for i in 2 .. n: c[i] <- c[i - 1] * a[i] mod m
  # the only slow step
  hand <- <a href="../extended-euclid/index.html">inverse</a>(c[n], m)
  for i in n down to 2 {
    out[i] <- hand * c[i - 1] mod m
    # take a[i] out of the hand
    hand <- hand * a[i] mod m
  }
  out[1] <- hand
  return out
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Type some numbers and a modulus. You see the products on the way there, the single inversion,
and the inverses from the walk back.</p>
<p>The chart below inverts up to $16{,}000$ random numbers modulo a prime of $77$ digits, one by one
and with Montgomery's trick. For numbers of this size the trick was about $25$ times as fast in
Node.</p>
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
        let rows = '<table class="mitab"><tr><th>number</th><th>product so far</th><th>inverse</th><th>times number</th></tr>';
        a.forEach((x, i) => rows += '<tr><td>' + x + '</td><td>' + c[i] + '</td><td>' + inv[i] + '</td><td>' + (x * inv[i] % m) + '</td></tr>');
        out.innerHTML = rows + '</table><p>' + a.length + ' inverses from one inversion, of ' + c[c.length - 1] + ', which gives ' + inverseEuclid(c[c.length - 1], m) + ', and ' + cnt.muls + ' multiplications.</p>';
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
  <p><label>numbers <input id="mia" value="3, 5, 7" size="30" onchange="miRun()" /></label>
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
