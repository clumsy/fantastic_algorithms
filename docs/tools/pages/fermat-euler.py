import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Today is Monday. Which day is it in $2^{100}$ days? The number has $31$
digits, but you don't need them. Divide the powers of $2$ by $7$, and the
remainders are $2, 4, 1, 2, 4, 1$ and so on, a circle of three. Since
$100 = 3 \cdot 33 + 1$, the remainder is $2$, and it is a Wednesday.</p>
<p>This post describes Fermat's little theorem, $a^{p-1} \equiv 1 \pmod p$
for a prime $p$ and any $a$ it does not divide, and Euler's extension
$a^{\varphi(n)} \equiv 1 \pmod n$ for any $a$ coprime to $n$. Pierre de
Fermat stated the first in a letter in 1640 without proof. Leonhard Euler
proved it in 1736 and generalised it in 1763 with the function
$\varphi$ that now bears his name.</p>
<p>Together with
<a href="../binary-exponentiation/index.html">Binary Exponentiation</a>
they are the arithmetic behind much of the cryptography and number
theory on this site. <a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a> are $a^{p-2}$, <a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> starts from Fermat's congruence, RSA decrypts because of Euler's,
and Shamir's secret sharing and X25519 divide by the same trick.</p>
<p>I like
the theorem because its proof is a single observation about multiplying
every residue by $a$.</p>

<h3 id="why-it-holds">Why It Holds</h3>
<p>Modulo a prime $p$, multiplying the nonzero residues
$1, 2, \ldots, p - 1$ by $a$ only shuffles them, since $ax \equiv ay$
forces $x \equiv y$. Modulo $7$, multiplying $1, 2, 3, 4, 5, 6$ by $3$ gives
$3, 6, 2, 5, 1, 4$, the same six numbers. So the products of the two lists are equal:
$a^{p-1}(p-1)! \equiv (p-1)!$, and $(p-1)!$ can be cancelled because it
is coprime to $p$. The same argument with only the $\varphi(n)$ residues
coprime to $n$ gives Euler's theorem.</p>
<p>A second view explains more. The powers $1, a, a^2, \ldots$ eventually
return to $1$. The least $k$ with $a^k \equiv 1$ is the <em>order</em> of
$a$, and the powers form a cycle of that length. Lagrange's theorem says
the order divides the number of units, $p - 1$, so $a^{p-1}$ is a whole
number of trips around the cycle. Modulo $7$, $3$ visits all six nonzero
residues, while $2$ only reaches $1, 2, 4$:</p>
<img src="img/powers.svg" alt="the residues 1 to 6 modulo 7 on two circles: multiplying by 3 visits 1, 3, 2, 6, 4, 5 and returns to 1, order 6; multiplying by 2 visits only 1, 2, 4, order 3, leaving 3, 5 and 6 unvisited" style="display: block; width: 90%; margin: 2em auto;"/>
<p>A residue whose order is all of $p - 1$, like $3$ here, is a
<em>primitive root</em>, and every prime has $\varphi(p - 1)$ of them. The
order of the base sets the size of the group that Diffie-Hellman works
in, which is why it uses a generator of a large subgroup.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>A counting argument proves the theorem in the form $a^p \equiv a \pmod p$, which
holds for every $a$. Make strings of $p$ beads using $a$ colours, so there are $a^p$
strings. Set aside the $a$ strings of a single colour, which leaves $a^p - a$.
Now close each string into a necklace and group together the strings that are
rotations of each other. Rotating a string one step at a time returns it to itself
after $d$ steps, where $d$ divides $p$. Since $p$ is prime, $d$ is $1$ or $p$, and
$d = 1$ would mean one colour. So every group has exactly $p$ strings, and $p$
divides $a^p - a$. With $3$ beads in $2$ colours, the $6$ two-colour strings form
$2$ groups of $3$. With $4$ beads, which is not prime, the alternating string comes
back after $2$ steps, and the $14$ strings do not split evenly:</p>
<img src="img/necklaces.svg" alt="left: with 3 beads in 2 colours, the 6 two-colour strings form 2 rotation groups of exactly 3, and the 2 one-colour strings are set aside; right: with 4 beads, the 14 two-colour strings form groups of 4, 4, 4 and 2, because the alternating string repeats after 2 rotations, so 4 does not divide 14" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Dividing by $a$ gives $a^{p-1} \equiv 1$ when $p$ does not divide $a$. Counting
the groups instead of the strings is <a href="../burnside/index.html">Burnside’s Lemma and Pólya Counting</a>: there are $(a^p - a)/p + a$ necklaces of $p$ beads in $a$ colours.</p>

<h3 id="adding-up-phi">Adding Up φ</h3>
<p>Euler's function has a property that a row of fractions makes plain:
the values $\varphi(d)$ over the divisors $d$ of $n$ add up to $n$. Write
$\frac{1}{n}, \frac{2}{n}, \dots, \frac{n}{n}$ and reduce each to lowest
terms. Every denominator is a divisor $d$ of $n$, and the fractions
with denominator $d$ are exactly $\frac{a}{d}$ with $a$ coprime to $d$,
$\varphi(d)$ of them. No fraction is lost or counted twice, so
$\sum_{d \mid n} \varphi(d) = n$. For $n = 12$:
$1 + 1 + 2 + 2 + 2 + 4 = 12$. Gauss used this to prove that primitive roots
exist. Among the $p - 1$ nonzero residues modulo a prime, at most
$\varphi(d)$ have order $d$, for each divisor $d$ of $p - 1$. The
identity says these bounds add up to $p - 1$ exactly, so every bound is
reached, including $\varphi(p - 1)$ elements of order $p - 1$:</p>
<img src="img/fractions.svg" alt="the fractions 1/12 to 12/12 reduced to lowest terms and sorted by denominator: 1/1; 1/2; 1/3, 2/3; 1/4, 3/4; 1/6, 5/6; 1/12, 5/12, 7/12, 11/12; the counts are phi of 1, 2, 3, 4, 6 and 12, which add up to 12" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="squares-and-reciprocity">Squares and Reciprocity</h3>
<p>Fermat also decides which residues are squares. For an odd prime $p$
and $a$ not divisible by $p$, the number $a^{(p-1)/2}$ squares to
$a^{p-1} \equiv 1$, so it is $\pm 1$. It is $+1$ exactly when $a$ is a
square modulo $p$. That is <em>Euler's criterion</em>, and its value is
the <em>Legendre symbol</em> $(a \mid p)$, computed by one fast
exponentiation. Squares turn up in square roots modulo $p$ and in primality tests.
Quadratic reciprocity links the two questions "is $q$ a square modulo
$p$?" and "is $p$ a square modulo $q$?" for odd primes $p \ne q$: the
answers are the same unless both primes are $3$ modulo $4$, and then they
are opposite.</p>
<p>Gotthold Eisenstein's proof of 1844 is a picture. Draw the box
$0 &lt; x &lt; p/2$, $0 &lt; y &lt; q/2$ and the diagonal $y = qx/p$. No
lattice point lies on the diagonal, because $p$ and $q$ are coprime.
Eisenstein's lemma, which comes from Euler's criterion, says that
$(q \mid p)$ is $-1$ to the number of lattice points below the diagonal,
and $(p \mid q)$ is $-1$ to the number above it. Together they are all
$\frac{p-1}{2} \cdot \frac{q-1}{2}$ points of the box, so
$$(p \mid q)(q \mid p) = (-1)^{\frac{p-1}{2} \cdot \frac{q-1}{2}},$$
which is $-1$ only when both halves are odd. For $p = 7$ and $q = 11$,
$8$ points lie below and $7$ above. So $11$ is a square modulo $7$,
since $11 \equiv 4 = 2^2$, and $7$ is not a square modulo $11$. The script
that draws the figure checked Euler's criterion against squaring for every residue modulo
every odd prime below $200$, and both counts against the Legendre
symbols for every pair of those primes:</p>
<img src="img/reciprocity.svg" alt="the box 0 < x < 7/2, 0 < y < 11/2 with its 15 lattice points and the diagonal y = 11x/7; 8 points below it in blue give (11 | 7) = +1, and 7 points above it in red give (7 | 11) = -1" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="what-it-is-used-for">What It Is Used For</h3>
<ul>
<li><em>Inverses</em>: $a \cdot a^{p-2} = a^{p-1} \equiv 1$, so
$a^{-1} \equiv a^{p-2} \pmod p$, about $2\log_2 p$ multiplications by
square and multiply, with no extended Euclid.</li>
<li><em>Shrinking exponents</em>: $a^e \equiv a^{e \bmod (p-1)} \pmod p$,
so a huge exponent such as $2^{10^{18}}$ modulo a prime costs no more than
a small one.</li>
<li><em>Primality tests</em>: if $a^{n-1} \not\equiv 1 \pmod n$, then $n$ is
composite, a proof that never finds a factor. The converse fails for
<em>Carmichael numbers</em>, composites such as
$561 = 3 \cdot 11 \cdot 17$ that pass for every base coprime to them.
Miller-Rabin closes that gap by also checking the square roots of $1$
along the way.</li>
<li><em>RSA</em>: with $n = pq$, $\varphi(n) = (p - 1)(q - 1)$. A public
exponent $e$ and a private $d$ with $ed \equiv 1 \pmod{\varphi(n)}$ give
$(m^e)^d = m^{1 + k\varphi(n)} \equiv m$. The textbook key $p = 61$,
$q = 53$, $e = 17$ has $d = 2{,}753$.</li>
</ul>
<p>The demo's code checked Fermat's congruence and the inverse
$a^{p-2}$ for $2{,}000$ random primes and bases, and Euler's theorem with
the order dividing $\varphi(n)$ for $1{,}231$ coprime pairs. It counted
$\varphi(p - 1)$ primitive roots for every prime up to $659$. It found the
seven Carmichael numbers below $10{,}000$ by Korselt's criterion, $561$,
$1{,}105$, $1{,}729$, $2{,}465$, $2{,}821$, $6{,}601$ and $8{,}911$, and
confirmed that they fool the Fermat test for every coprime base it
tried.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fermat:   a^(p-1) = 1 (mod p)        for prime p, p not dividing a
euler:    a^phi(n) = 1 (mod n)       for gcd(a, n) = 1
phi(n) = n * product over primes q | n of (1 - 1/q)

inverse(a, p) = pow(a, p - 2, p)
order(a, n) {                        # the least k with a^k = 1
  k <- phi(n)
  for each prime q | k: while q | k and pow(a, k/q, n) = 1: k <- k / q
  return k
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can draw the cycle of powers of any base modulo any number,
find its order and Euler's $\varphi$, and run the Fermat test on a number
to see whether it is caught or fooled.</p>
'''
demo_js = ESC + r'''

function feRun() {
    let a, n;
    try { a = BigInt(document.getElementById('fea').value.trim()); n = BigInt(document.getElementById('fen').value.trim()); } catch (e) { document.getElementById('feout').textContent = 'Whole numbers only.'; return; }
    const out = document.getElementById('feout');
    if (n < 2n || n > 200n || a < 1n) { out.textContent = 'Use a modulus from 2 to 200 so the circle fits, and a base of at least 1.'; return; }
    const ph = phi(n), units = []; for (let k = 1n; k < n; k++) if (gcd(k, n) === 1n) units.push(k);
    const W = 360, cx = 180, cy = 180, R = 150, N = Number(n), pos = k => [cx + R * Math.sin(2 * Math.PI * Number(k) / N), cy - R * Math.cos(2 * Math.PI * Number(k) / N)];
    const cyc = []; if (gcd(a, n) === 1n) { let x = 1n; do { cyc.push(x); x = x * a % n; } while (x !== 1n && cyc.length <= N); }
    const on = new Set(cyc.map(String)), r = N > 40 ? 3 : 11;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    cyc.forEach((x, i) => { const [x1, y1] = pos(x), [x2, y2] = pos(cyc[(i + 1) % cyc.length]); svg += '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="red" stroke-opacity="0.7"/>'; });
    for (let k = 0n; k < n; k++) { const [x, y] = pos(k), u = gcd(k, n) === 1n; svg += '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="white" stroke="' + (on.has(String(k)) ? 'red' : u ? 'black' : 'gray') + '" stroke-opacity="' + (u ? 1 : 0.4) + '"/>' + (N <= 40 ? '<text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" font-size="10" fill="black">' + k + '</text>' : ''); }
    document.getElementById('fefig').innerHTML = svg + '</svg>';
    if (!cyc.length) { out.textContent = 'gcd(' + a + ', ' + n + ') = ' + gcd(a, n) + ', so ' + a + ' has no inverse modulo ' + n + ' and its powers never return to 1. φ(' + n + ') = ' + ph + '.'; return; }
    out.innerHTML = 'φ(' + n + ') = ' + ph + ' units. The powers of ' + a + ' cycle through ' + cyc.join(', ') + ': order ' + cyc.length + ', which divides ' + ph + ', so ' + a + '<sup>' + ph + '</sup> ≡ 1.' +
        (BigInt(cyc.length) === ph ? ' Every unit is a power of ' + a + ': it is a primitive root.' : '') + ' Inverse of ' + a + ': ' + powMod(a, ph - 1n, n) + '.';
}
function feTest() {
    let n; try { n = BigInt(document.getElementById('fet').value.trim()); } catch (e) { document.getElementById('fetout').textContent = 'A whole number, please.'; return; }
    const out = document.getElementById('fetout');
    if (n < 3n || n > 10n ** 12n) { out.textContent = 'Use 3 to 10^12.'; return; }
    const bases = [2n, 3n, 5n, 7n, 11n, 13n].filter(b => b < n), fails = bases.filter(b => gcd(b, n) === 1n && !fermatTest(n, b));
    const prime = isPrimeSmall(n), carm = !prime && n < 10n ** 9n && isCarmichael(n);
    out.textContent = n + ' is ' + (prime ? 'prime' : 'composite (' + [...factor(n)].map(([p, e]) => p + (e > 1 ? '^' + e : '')).join(' · ') + ')') + '. ' +
        (fails.length ? 'Base ' + fails[0] + ' proves it composite: ' + fails[0] + '^(' + (n - 1n) + ') ≢ 1 mod ' + n + '.' : 'Every base in ' + bases.join(', ') + ' coprime to it passes the Fermat test' + (prime ? ', as for every prime.' : carm ? ': a Carmichael number, which fools Fermat for every coprime base.' : '.'));
}
'''
demo_html = r'''
<div id="demo">
  <label>base a <input id="fea" size="4" value="3"/></label>
  <label>modulus n <input id="fen" size="4" value="7"/></label>
  <button onClick="feRun()">Powers</button>
  <div id="fefig"></div>
  <p id="feout"></p>
  <label>n <input id="fet" size="14" value="561"/></label>
  <button onClick="feTest()">Fermat test</button>
  <p id="fetout"></p>
</div>'''
further = [
 '<li>Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio - Euler (1736), Commentarii Academiae Scientiarum Petropolitanae 8, the first published proof of Fermat\'s little theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2972687">On Composite Numbers P Which Satisfy the Fermat Congruence a^(P-1) ≡ 1 mod P</a> - Carmichael (1912), American Mathematical Monthly, the numbers that fool the Fermat test.</li>',
 '<li>A Computational Introduction to Number Theory and Algebra - Shoup (second edition 2008), chapters 2 and 6, free online.</li>',
]
page('fermat-euler/index.html', "Fermat's Little Theorem and Euler's Theorem", body, 'cores/fermat-euler.js', demo_js, demo_html, 'feRun(); feTest();', further)
