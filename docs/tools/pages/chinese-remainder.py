import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Soldiers stand on a square. In rows of three, two are left over. In rows
of five, three are left over, and in rows of seven, two. How many are
there? If you know that there are fewer than $105$, only one number fits:
$23$.</p>
<p>The Chinese remainder theorem says why there is just one. This post
describes it and the two ways to use it as an algorithm: Gauss's formula, and Garner's algorithm, which
rebuilds a large number from its remainders using only small-number
arithmetic.</p>
<p>The theorem says that for pairwise coprime moduli
$m_1, \dots, m_k$ with product $M$, a number in $[0, M)$ is determined by
its remainders modulo each $m_i$, and every combination of remainders
belongs to exactly one such number. That turns one computation modulo a
huge $M$ into $k$ independent computations modulo small numbers, which
fit in machine words and can run in parallel.</p>
<p>Computer algebra systems
compute determinants and polynomial gcds this way, multi-modular
number-theoretic transforms multiply huge integers, RSA implementations
decrypt about four times faster by working modulo $p$ and $q$
separately, and residue number systems do carry-free arithmetic in
hardware. The theorem is in Sunzi's <em>Mathematical Classic</em> from
the third to fifth century; Garner published his algorithm in 1959.</p>
<p>I
like it because a number can be taken apart into pieces that do not
interact at all, and put back together exactly.</p>
<p>Moduli that share a factor need one more step, which the last
section adds: a system then has a solution only when the remainders
agree on the shared factor, and it is unique modulo the least common
multiple.</p>

<h3 id="counting-in-two-clocks">Counting in Two Clocks</h3>
<p>Count $0, 1, 2, \dots$ and write each number in a grid by its
remainder modulo $3$ (the row) and modulo $5$ (the column). Each step
moves one row down and one column right, wrapping around both edges.
The walk comes back to the start only after a number of steps divisible
by both $3$ and $5$, that is $15$: so the first $15$ numbers land in $15$
different cells, and fill the grid. With moduli $4$ and $6$, which share
the factor $2$, the walk returns after $\text{lcm}(4, 6) = 12$ steps and
only half of the $24$ cells are ever reached. Coprimality is exactly
what makes the map from numbers to remainder pairs a bijection.</p>
<img src="img/grid.svg" alt="left: the numbers 0 to 14 in a 3 by 5 grid by their remainders mod 3 and mod 5, each cell holding one number, 8 highlighted at row 2, column 3; right: 0 to 23 in a 4 by 6 grid by remainders mod 4 and mod 6, with only 12 cells used, two numbers each" style="display: block; width: 75%; margin: 2em auto;"/>
<p>Since the map respects addition and multiplication, so that the
remainders of $a + b$ and $ab$ are the sums and products of the
remainders, any computation made of additions, subtractions and
multiplications can be done on remainders. Only the final answer must be
reconstructed, and it must be known to lie in $[0, M)$, or in a symmetric
range for signed results.</p>

<h3 id="gausss-formula">Gauss's Formula</h3>
<p>With $M = m_1 m_2 \cdots m_k$ the product of all the moduli, let $M_i = M / m_i$, the product of all of them
except $m_i$. Then
$e_i = M_i \cdot (M_i^{-1} \bmod m_i)$ is $1$ modulo $m_i$ and $0$
modulo every other $m_j$, and
$$x = \sum_i r_i e_i \bmod M$$
has every remainder right.</p>
<p>For the moduli $3, 5, 7$ the weights are $e_1 = 35 \cdot 2 = 70$,
$e_2 = 21 \cdot 1 = 21$ and $e_3 = 15 \cdot 1 = 15$. The $70$, for
instance, leaves $1$ modulo $3$ and nothing modulo $5$ or $7$. So the
soldiers number $2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 233$, which is $23$
modulo $105$.</p>
<p>The formula is short, but each term is a number as
large as $M$, so it needs big-number arithmetic throughout, and the
weights $e_i$ change whenever a modulus is added.</p>

<h3 id="garners-algorithm">Garner's Algorithm</h3>
<p>Garner writes $x$ in a mixed radix instead:
$$x = v_1 + v_2 m_1 + v_3 m_1 m_2 + \dots + v_k m_1 \cdots m_{k-1}, \qquad 0 \le v_i < m_i. \tag{1}$$
The remainders are known:
$$x \equiv r_i \pmod{m_i} \quad \text{for every } i. \tag{2}$$
Reducing (1) modulo $m_1$ kills every term after the first, and by (2) the result is $r_1$, so
$v_1 = r_1$. Reducing (1) modulo $m_2$ kills every term after the second, and by (2) the result is $r_2$:
$r_2 \equiv v_1 + v_2 m_1 \pmod{m_2}$. Subtracting $v_1$ and multiplying by the inverse of $m_1$ gives
$v_2 = (r_2 - v_1)\, m_1^{-1} \bmod m_2$.
In general $v_i$ comes from $r_i$ by subtracting each earlier digit and
multiplying by the inverse of its radix, all modulo $m_i$:
$$t \leftarrow r_i; \quad t \leftarrow (t - v_j)\, m_j^{-1} \bmod m_i \text{ for } j = 1, \dots, i - 1; \quad v_i \leftarrow t.$$
For the soldiers, $v_1 = 2$, then $v_2 = (3 - 2) \cdot 2 \bmod 5 = 2$, and
$v_3 = 1$, so $x = 2 + 2 \cdot 3 + 1 \cdot 15 = 23$.</p>
<p>Every operation is on numbers below $m_i$, so with moduli below $2^{26}$
they fit in machine arithmetic. That is $O(k^2)$ small operations, and
the $O(k^2)$ inverses $m_j^{-1} \bmod m_i$ depend only on the moduli and
can be computed once. The digits also compare numbers without building
them, most significant digit first, and the last step, the sum, is the
only one that needs big numbers. With twelve primes just below $2^{26}$
the product $M$ has $94$ digits, enough for exact products of numbers
up to $46$ digits each.</p>

<h3 id="any-moduli">Any Moduli</h3>
<p>Two congruences
$$x \equiv r_1 \pmod{m_1} \tag{1}$$
$$x \equiv r_2 \pmod{m_2} \tag{2}$$
have a common solution exactly when $r_1 \equiv r_2 \pmod g$ for
$g = \gcd(m_1, m_2)$, and it is unique modulo $\text{lcm}(m_1, m_2)$. To
find it, read (1) as "$x$ is $r_1$ plus some multiple of $m_1$":
$$x = r_1 + m_1 t \quad \text{for an integer } t. \tag{3}$$
Putting (3) into (2) gives $r_1 + m_1 t \equiv r_2 \pmod{m_2}$, and
subtracting $r_1$ from both sides leaves one congruence in the single
unknown $t$:
$$m_1 t \equiv r_2 - r_1 \pmod{m_2}. \tag{4}$$
Both $m_1 t$ and $m_2$ are multiples of $g$, so (4) can only hold if $g$
divides $r_2 - r_1$, which is the condition above. Dividing (4) through by
$g$ gives $\frac{m_1}{g} t \equiv \frac{r_2 - r_1}{g} \pmod{\frac{m_2}{g}}$,
where $m_1 / g$ and $m_2 / g$ are coprime. So $m_1 / g$ has an inverse
modulo $m_2 / g$, which
<a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a>
provides, and multiplying
by it gives $t$. Putting $t$ back into (3) gives $x$. For
$x \equiv 2 \pmod 3$ and $x \equiv 3 \pmod 5$, (4) is $3t \equiv 1 \pmod 5$,
so $t = 2$ and $x = 2 + 3 \cdot 2 = 8$.
Folding the congruences in one at a time, each into the solution of
the ones before, solves any number of them, with coprime moduli or not. The puzzle in Sunzi's
<em>Mathematical Classic</em> asks for a number with remainders $2, 3,
2$ modulo $3, 5, 7$; it is the puzzle of the soldiers, and
the answer is $23$, modulo $105$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>garner(r[1..k], m[1..k]) {            # m pairwise coprime
  for i in 1 .. k {
    t <- r[i] mod m[i]
    for j in 1 .. i - 1: t <- (t - v[j]) * <a href="../modular-inverse/index.html">inverse</a>(m[j], m[i]) mod m[i]
    v[i] <- t
  }
  return v[1] + v[2] * m[1] + v[3] * m[1] * m[2] + ...
}

crt(r[1..k], m[1..k]) {               # any moduli; none when two congruences contradict
  x <- 0; M <- 1
  for i in 1 .. k {
    (g, p, _) <- <a href="../extended-euclid/index.html">extended_gcd</a>(M, m[i])     # M * p = g (mod m[i])
    if (r[i] - x) mod g != 0: return none
    x <- x + M * ((r[i] - x) / g * p mod (m[i] / g)); M <- M / g * m[i]
  }
  return x mod M                      # unique modulo M = lcm(m[1..k])
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter congruences to see Garner's digits and the number they make
(moduli that share a factor go through the general solver instead), or multiply two numbers through their residues modulo
twelve primes just below $2^{26}$: each prime's product is computed
alone, and Garner puts the answer back together.</p>
'''
demo_js = ESC + r'''

function crSolve() {
    const out = document.getElementById('crout');
    try {
        const pairs = document.getElementById('crin').value.split(',').map(s => s.trim()).filter(Boolean).map(s => s.split(/\s*mod\s*/).map(Number));
        if (!pairs.length || pairs.some(p => p.length !== 2 || !Number.isInteger(p[0]) || !Number.isInteger(p[1]) || p[1] < 2 || p[1] > 2 ** 26)) throw new Error('write residue mod modulus pairs, separated by commas, with moduli from 2 to 2^26');
        const rs = pairs.map(p => p[0]), ms = pairs.map(p => p[1]), gcd = (x, y) => y ? gcd(y, x % y) : x;
        for (let i = 0; i < ms.length; i++) for (let j = i + 1; j < ms.length; j++) if (gcd(ms[i], ms[j]) > 1) {
            const r = crt(rs, ms), f = gcd(ms[i], ms[j]);
            out.innerHTML = '<p>' + ms[i] + ' and ' + ms[j] + ' share the factor ' + f + ', so Garner does not apply; folding the congruences in one at a time: ' +
                (r ? 'x ≡ <b>' + r[0] + '</b> (mod ' + r[1] + '), the least common multiple of the moduli.' : 'no solution, two of the congruences disagree on a shared factor.') + '</p>';
            return;
        }
        const g = garner(rs, ms), gauss = crtGauss(rs, ms);
        let rows = '<table class="crtab"><tr><th>i</th><th>r</th><th>m</th><th>digit v</th><th>radix</th></tr>';
        let w = 1n;
        ms.forEach((m, i) => { rows += '<tr><td>' + (i + 1) + '</td><td>' + (((rs[i] % m) + m) % m) + '</td><td>' + m + '</td><td>' + g.digits[i] + '</td><td>' + w + '</td></tr>'; w *= BigInt(m); });
        out.innerHTML = rows + '</table><p>x = ' + g.digits.map((d, i) => d + (i ? ' &middot; ' + ms.slice(0, i).join(' &middot; ') : '')).join(' + ') + ' = <b>' + g.x + '</b>, the only solution below ' + gauss.M + ' (Gauss agrees: ' + (gauss.x === g.x) + ')</p>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
const CR_PRIMES = primesBelow(1 << 26, 12);
function crMultiply() {
    const out = document.getElementById('crmout');
    try {
        const a = BigInt(document.getElementById('cra').value.trim()), b = BigInt(document.getElementById('crb').value.trim());
        const M = CR_PRIMES.reduce((p, m) => p * BigInt(m), 1n);
        if (a < 0n || b < 0n) throw new Error('non-negative numbers only');
        if (a * b >= M) throw new Error('the product has to stay below the product of the primes, a ' + M.toString().length + '-digit number');
        const r = rnsMultiply(a, b, CR_PRIMES);
        let rows = '<table class="crtab"><tr><th>prime</th><th>a mod p</th><th>b mod p</th><th>product mod p</th></tr>';
        CR_PRIMES.forEach((p, i) => rows += '<tr><td>' + p + '</td><td>' + r.ra[i] + '</td><td>' + r.rb[i] + '</td><td>' + r.rc[i] + '</td></tr>');
        out.innerHTML = rows + '</table><p class="crbig">a &times; b = ' + r.x + '<br>BigInt agrees: ' + (r.x === a * b) + '</p>';
    } catch (e) { out.innerHTML = '<p style="color: red;">' + escapeHtml(String(e.message || e)) + '</p>'; }
}
'''
demo_html = r'''
<style>.crtab { border-collapse: collapse; font-size: 0.8em; margin: 0.5em 0; } .crtab td, .crtab th { padding: 0.1em 0.6em; text-align: right; } .crbig { overflow-wrap: anywhere; }</style>
<div id="demo">
  <p><label>congruences <input id="crin" value="2 mod 3, 3 mod 5, 2 mod 7" size="34" onchange="crSolve()" /></label>
  <button onClick="crSolve()">Solve</button></p>
  <div id="crout"></div>
  <p><label>a <input id="cra" value="31415926535897932384626433832795" size="36" /></label><br>
  <label>b <input id="crb" value="27182818284590452353602874713526" size="36" /></label>
  <button onClick="crMultiply()">Multiply in residues</button></p>
  <div id="crmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TEC.1959.5219515">The Residue Number System</a> - Garner (1959).</li>',
 '<li>The Art of Computer Programming, Volume 2, section 4.3.2 - Knuth, modular arithmetic and the mixed-radix conversion.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Chinese_remainder_theorem">Chinese remainder theorem</a> - Wikipedia, with Sunzi\'s problem and the history.</li>',
]
page('chinese-remainder/index.html', 'Chinese Remainder Theorem', body, 'cores/chinese-remainder.js', demo_js, demo_html, 'crSolve(); crMultiply();', further)
