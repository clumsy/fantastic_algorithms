import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>This post describes the extended Euclidean algorithm, which finds the
greatest common divisor $g$ of two integers $a$ and $b$ together with
integers $x$ and $y$ such that $ax + by = g$, and the two things it is
mostly used for: inverses modulo $m$, and the Chinese remainder theorem,
which solves several congruences at once. Euclid's algorithm needs
$O(\log \min(a, b))$ divisions, and keeping track of the coefficients
costs nothing more. Modular inverses are how RSA computes its private
key, and the Chinese remainder theorem is how it speeds up decryption
and how big-number libraries multiply by working modulo several small
primes. I'm fond of it because every remainder the algorithm computes is
already written as a combination of $a$ and $b$; the algorithm only has
to remember how.</p>

<h3 id="bezout-coefficients">Bézout Coefficients</h3>
<p>Euclid's algorithm replaces the pair $(a, b)$ with $(b, a \bmod b)$
until the second number is $0$; the first is then the gcd. Each new
remainder is $r_{i+1} = r_{i-1} - q_i r_i$ with $q_i = \lfloor r_{i-1} /
r_i \rfloor$. Write every remainder as a combination $r_i = a x_i + b
y_i$, starting from $a = a \cdot 1 + b \cdot 0$ and $b = a \cdot 0 + b
\cdot 1$. The same subtraction applied to the coefficients keeps the
equation true, $x_{i+1} = x_{i-1} - q_i x_i$ and likewise for $y$, so the
row of the gcd comes with its coefficients:</p>
<img src="img/steps.svg" alt="a table of remainders 240, 46, 10, 6, 4, 2, 0 with quotients and coefficients; the row of 2 shows 240 times -9 plus 46 times 47" style="display: block; width: 60%; margin: 2em auto;"/>
<p>The number of steps is at most about $\log_\varphi \min(a, b)$, with
the golden ratio $\varphi \approx 1.618$: Lamé's theorem, whose worst
case is two consecutive Fibonacci numbers, where every quotient is $1$.
For the $63$-digit $F_{301}$ and $F_{300}$ the demo's code made $299$
division steps.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>The puzzle of the two jugs is Bézout's identity with water. With an
unmarked $5$-litre jug, an unmarked $3$-litre jug and a tap, how do you
measure $4$ litres? Keep filling the large jug, pouring it into the small
one, and emptying the small one whenever it is full. After two fills and two
emptyings, $4$ litres are left. Every amount that can be measured is some
number of fills minus some number of emptyings, $5x - 3y$, so the amounts
that can be measured are exactly the multiples of $\gcd(5, 3) = 1$ that fit in the
large jug. With jugs of $4$ and $6$ litres, no sequence of pours ever gives an
odd amount. The film <em>Die Hard with a Vengeance</em> made the $3$ and $5$
version famous in 1995:</p>
<img src="img/jugs.svg" alt="two jugs of 5 and 3 litres over eight steps: start, fill 5, pour 5 into 3, empty 3, pour, fill 5, pour, empty 3; the large jug holds 0, 5, 2, 2, 0, 5, 4, 4 and the small one 0, 0, 3, 0, 2, 2, 3, 0; the 5 is filled twice and the 3 emptied twice, so 4 = 2 times 5 minus 2 times 3" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="inverses">Inverses</h3>
<p>If $\gcd(a, m) = 1$, the coefficients give $ax + my = 1$, so $ax
\equiv 1 \pmod m$ and $x \bmod m$ is the inverse of $a$; if the gcd is
larger, $a$ has no inverse modulo $m$. This is how RSA's private exponent
is computed. The <a href="../modular-inverse/index.html">modular
inverses</a> post covers the alternatives: Fermat's $a^{m-2}$ for a prime
$m$, Montgomery's trick for many inverses at once, and tables of inverses
and inverse factorials.</p>

<h3 id="the-chinese-remainder-theorem">The Chinese Remainder Theorem</h3>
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
modulo $m_2 / g$, which the extended algorithm provides, and multiplying
by it gives $t$. Putting $t$ back into (3) gives $x$. For
$x \equiv 2 \pmod 3$ and $x \equiv 3 \pmod 5$, (4) is $3t \equiv 1 \pmod 5$,
so $t = 2$ and $x = 2 + 3 \cdot 2 = 8$.
Folding the congruences in one at a time solves any number of
them, with coprime moduli or not. The puzzle in Sunzi's
<em>Mathematical Classic</em> asks for a number with remainders $2, 3,
2$ modulo $3, 5, 7$; the answer is $23$, modulo $105$. When the moduli
are pairwise coprime, a number can also be computed entirely in
residues and rebuilt at the end; the <a href="../chinese-remainder/index.html">Chinese
remainder theorem</a> post does that with Garner's algorithm.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>extended_gcd(a, b) {
  (r0, r1, x0, x1, y0, y1) <- (a, b, 1, 0, 0, 1)
  while r1 != 0 {
    q <- r0 div r1
    (r0, r1) <- (r1, r0 - q * r1); (x0, x1) <- (x1, x0 - q * x1); (y0, y1) <- (y1, y0 - q * y1)
  }
  return (r0, x0, y0)                     # a x0 + b y0 = r0 = gcd(a, b)
}

crt([r_i], [m_i]) {
  x <- 0; M <- 1
  for each (r, m) {
    (g, p, _) <- extended_gcd(M, m)
    if (r - x) mod g != 0 then return none
    x <- x + M * ((r - x) / g * p mod (m / g)); M <- lcm(M, m)
  }
  return x mod M
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter two integers of any size to see the steps and the
coefficients, and a list of congruences <code>r mod m</code> to solve
them together.</p>
'''
demo_js = ESC + r'''

function euRun() {
    const out = document.getElementById('euout');
    let a, b;
    try { a = BigInt(document.getElementById('eua').value.trim()); b = BigInt(document.getElementById('eub').value.trim()); }
    catch (e) { out.innerHTML = '<p>Enter two integers.</p>'; return; }
    const steps = [], [g, x, y] = extendedGcd(a, b, steps), shown = steps.length <= 14 ? steps : steps.slice(0, 6).concat([null], steps.slice(-6));
    const rows = shown.map(s => s ? '<tr><td>' + s.r + '</td><td>' + (s.q === null ? '' : s.q) + '</td><td>' + s.x + '</td><td>' + s.y + '</td></tr>' : '<tr><td colspan="4">… ' + (steps.length - 12) + ' more rows …</td></tr>').join('');
    out.innerHTML = '<p style="word-break: break-all;">gcd = <b>' + g + '</b> = (' + a + ') · (' + x + ') + (' + b + ') · (' + y + '), after ' + Math.max(0, steps.length - 2) + ' division steps.</p>' +
        '<table class="trace" style="word-break: break-all;"><tr><th>r</th><th>q</th><th>x</th><th>y</th></tr>' + rows + '</table>';
}
function euCrt() {
    const out = document.getElementById('crtout'), pairs = document.getElementById('crt').value.split(',').map(s => s.trim()).filter(Boolean).map(s => s.split(/\s*mod\s*|\s+/));
    try {
        const rs = pairs.map(p => BigInt(p[0])), ms = pairs.map(p => BigInt(p[1]));
        if (!ms.length || ms.some(m => m < 1n)) throw 0;
        const r = crt(rs, ms);
        out.textContent = r ? 'x = ' + r[0] + ' (mod ' + r[1] + ')' : 'No solution: two of the congruences contradict each other.';
    } catch (e) { out.textContent = 'Enter congruences like "2 mod 3, 3 mod 5".'; }
}
'''
demo_html = r'''
<div id="demo">
  <label>a <input type="text" id="eua" value="240" size="24" oninput="euRun()" /></label>
  <label>b <input type="text" id="eub" value="46" size="24" oninput="euRun()" /></label>
  <button onClick="document.getElementById('eua').value = '359579325206583560961765665172189099052367214309267232255589801'; document.getElementById('eub').value = '222232244629420445529739893461909967206666939096499764990979600'; euRun()">Fibonacci worst case</button>
  <div id="euout"></div>
  <label>congruences <input type="text" id="crt" value="2 mod 3, 3 mod 5, 2 mod 7" size="36" oninput="euCrt()" /></label>
  <p id="crtout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm">Extended Euclidean algorithm</a> - Wikipedia, with the table method and polynomial version.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Chinese_remainder_theorem">Chinese remainder theorem</a> - Wikipedia, with Sunzi\'s problem and the history.</li>',
 '<li><a href="../pollard-rho/index.html">Pollard\'s Rho</a> - finding factors with gcds of differences.</li>',
]
page('extended-euclid/index.html', 'Extended Euclid and the Chinese Remainder Theorem', body, 'cores/extended-euclid.js', demo_js, demo_html, 'euRun(); euCrt();', further)
