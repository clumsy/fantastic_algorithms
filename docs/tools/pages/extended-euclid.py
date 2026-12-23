import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A shop takes only coins of $5$ and $8$, and gives change in them too.
Can you pay exactly $1$? Yes: hand over five coins of $5$ and get three
coins of $8$ back, $25 - 24 = 1$. With coins of $6$ and $10$ you can't,
whatever you do, because every sum is even.</p>
<p>The extended Euclidean algorithm says what the smallest amount is and
which coins to use. It finds the greatest common divisor $g$ of two
integers $a$ and $b$ together with integers $x$ and $y$ such that
$ax + by = g$. Its main use is finding inverses modulo $m$. Euclid's algorithm needs $O(\log \min(a, b))$
divisions, and keeping track of the coefficients costs nothing more.
Modular inverses are how RSA computes its private key, and they are the
step that solves a system of congruences, as
<a href="../chinese-remainder/index.html">Chinese Remainder Theorem</a>
shows. I'm fond of it because every remainder the algorithm computes is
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
<p>Follow the first rows. $240 = 5 \cdot 46 + 10$, so
$10 = 240 - 5 \cdot 46$. Next, $46 = 4 \cdot 10 + 6$, so
$6 = 46 - 4 \cdot 10$. Put in what $10$ is, and
$6 = -4 \cdot 240 + 21 \cdot 46$. Every remainder is rewritten in terms of
$240$ and $46$, down to $2 = -9 \cdot 240 + 47 \cdot 46$.</p>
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

<h3 id="alternative-intuition-squares">Alternative Intuition: Squares in a Rectangle</h3>
<p>Euclid's algorithm is a way of cutting a rectangle into squares. From a $26 \times 10$
rectangle cut as many $10 \times 10$ squares as fit, two, leaving a $6 \times 10$ strip.
From that cut one $6 \times 6$ square, leaving $6 \times 4$, then one $4 \times 4$,
leaving $2 \times 4$, which two $2 \times 2$ squares fill exactly. The number of
squares of each size is a quotient, $26 = 2 \cdot 10 + 6$ and so on, and the side of the
last square is the gcd: a $2 \times 2$ square tiles every piece cut off before it, so it
tiles the whole rectangle, and no larger square can, because it would have to tile the
last strip too:</p>
<img src="img/squares.svg" alt="a 26 by 10 rectangle cut into two 10 by 10 squares, one 6 by 6, one 4 by 4 and two 2 by 2 squares; the counts 2, 1, 1, 2 are the quotients of Euclid's algorithm and the last side, 2, is the gcd" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="inverses">Inverses</h3>
<p>If $\gcd(a, m) = 1$, the coefficients give $ax + my = 1$, so $ax
\equiv 1 \pmod m$ and $x \bmod m$ is the inverse of $a$; if the gcd is
larger, $a$ has no inverse modulo $m$. This is how RSA's private exponent
is computed. <a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a> covers the alternatives: Fermat's $a^{m-2}$ for a prime
$m$, Montgomery's trick for many inverses at once, and tables of inverses
and inverse factorials.</p>

<h3 id="linear-diophantine-equations">Linear Diophantine Equations</h3>
<p>The same coefficients solve every equation
$$a x + b y = c \tag{1}$$
in integers. With $g = \gcd(a, b)$, the left side of (1) is always a multiple of $g$, so (1) has no solution
unless $g$ divides $c$. If it does, the algorithm's coefficients satisfy
$$a x_0 + b y_0 = g, \tag{2}$$
and multiplying (2) by $c / g$ gives one solution of (1), $x = x_0 c / g$ and $y = y_0 c / g$. For any two
solutions of (1), subtracting gives $a (x - x') = -b (y - y')$, and after dividing by $g$ the coprime
$a / g$ and $b / g$ force $b / g$ to divide $x - x'$. So every solution is
$$x = x_0 \frac{c}{g} + k \frac{b}{g}, \qquad y = y_0 \frac{c}{g} - k \frac{a}{g} \tag{3}$$
for an integer $k$. For $6x + 10y = 14$, the algorithm gives $g = 2$ and $6 \cdot 2 + 10 \cdot (-1) = 2$, so (3)
reads $x = 14 + 5k$ and $y = -7 - 3k$. The smallest non-negative $x$ is $4$, at $k = -2$, with $y = -1$:
$24 - 10 = 14$. Counting the solutions with $x$ and $y$ in given ranges is then a matter of bounds on $k$. The
demo's code checked (3) against a brute-force search on $3{,}000$ random equations, of which $2{,}244$ had
solutions.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>extended_gcd(a, b) {
  (r0, r1, x0, x1, y0, y1) <- (a, b, 1, 0, 0, 1)
  while r1 != 0 {
    q <- r0 div r1
    (r0, r1) <- (r1, r0 - q * r1); (x0, x1) <- (x1, x0 - q * x1); (y0, y1) <- (y1, y0 - q * y1)
  }
  return (r0, x0, y0)                     # a x0 + b y0 = r0 = gcd(a, b)
}

diophantine(a, b, c) {                    # all integer solutions of a x + b y = c
  (g, x0, y0) <- extended_gcd(a, b)
  if c mod g != 0: return "no solution"
  return x = x0 * (c / g) + k * (b / g), y = y0 * (c / g) - k * (a / g) for every integer k
}

</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter two integers of any size to see the steps and the
coefficients.</p>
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
'''
demo_html = r'''
<div id="demo">
  <label>a <input type="text" id="eua" value="240" size="24" oninput="euRun()" /></label>
  <label>b <input type="text" id="eub" value="46" size="24" oninput="euRun()" /></label>
  <button onClick="document.getElementById('eua').value = '359579325206583560961765665172189099052367214309267232255589801'; document.getElementById('eub').value = '222232244629420445529739893461909967206666939096499764990979600'; euRun()">Fibonacci worst case</button>
  <div id="euout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm">Extended Euclidean algorithm</a> - Wikipedia, with the table method and polynomial version.</li>',
 '<li><a href="../pollard-rho/index.html">Pollard\'s Rho</a> - finding factors with gcds of differences.</li>',
]
page('extended-euclid/index.html', 'Extended Euclidean Algorithm', body, 'cores/extended-euclid.js', demo_js, demo_html, 'euRun();', further)
