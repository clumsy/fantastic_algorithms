import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Find whole numbers so that $x^2$ is exactly one more than $60\,y^2$. You soon have $31$ and $4$,
since $961 = 960 + 1$. With $62$ it is $63$ and $8$. And with $61$? You try for a day, a week, a
year. The smallest solution has ten digits: $1{,}766{,}319{,}049$. How did anyone find that in the
twelfth century?</p>
<p>This post describes how to solve Pell's equation
$$x^2 - n\, y^2 = 1 \tag{1}$$
in positive integers, for an $n$ that is not a square, from the continued fraction of $\sqrt n$. The smallest
solution for $n = 61$ is $x = 1{,}766{,}319{,}049$ and $y = 226{,}153{,}980$, which Bhāskara II
found in the twelfth century and Fermat set as a challenge in 1657. Searching for it would take a long time, while
the continued fraction finds it by going twice through a period of $11$ terms. Every other solution is a power of the smallest one.</p>
<p>The equation
appears whenever $\sqrt n$ is approximated by fractions, in counting lattice points under a slope, and in problems
such as finding all square triangular numbers.</p>
<p>I like it because the solution is hidden in the repeating pattern of
$\sqrt n$'s digits, written as a continued fraction.</p>

<h3 id="the-period-of-sqrt-n">The Period of the Square Root</h3>
<p>The continued fraction $[a_0; a_1, a_2, \dots]$ of a number takes its integer part, then the integer part of the
reciprocal of what is left, and so on, as in <a href="../stern-brocot/index.html">Stern-Brocot Trees and Continued
Fractions</a>. For $\sqrt n$ it can be computed exactly with integers. Write each remainder as $(\sqrt n + m)/d$,
starting from $m = 0$, $d = 1$ and $a = a_0 = \lfloor \sqrt n \rfloor$; then
$$m' = d\,a - m, \qquad d' = \frac{n - m'^2}{d}, \qquad a' = \left\lfloor \frac{a_0 + m'}{d'} \right\rfloor, \tag{2}$$
and $d'$ always divides exactly. Lagrange proved in 1770 that the terms of a quadratic irrational repeat, and for
$\sqrt n$ the period ends with $2 a_0$: $\sqrt 7 = [2; 1, 1, 1, 4, 1, 1, 1, 4, \dots]$. The convergents $p/q$, the
fractions obtained by stopping early, approximate $\sqrt n$ so well that $p^2 - n q^2$ stays small:</p>
<img src="img/sqrt7.svg" alt="the terms of the continued fraction of the square root of 7, 2 then 1, 1, 1, 4 repeating, the convergents 2/1, 3/1, 5/2, 8/3, 37/14, 45/17, 82/31, 127/48, 590/223 below them, and p squared minus 7 q squared: -3, 2, -3, 1, -3, 2, -3, 1, -3, with the 1s in blue at 8/3 and 127/48" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="the-solution">The Solution</h3>
<p>The convergent just before the end of a period has $p^2 - n q^2 = (-1)^k$, where $k$ is the length of the period.
If the period is even, that convergent solves (1) and is its smallest solution; for $\sqrt 7$, whose period has
length $4$, it is $8/3$: $64 - 63 = 1$. If the period is odd, it solves $x^2 - n y^2 = -1$ instead, the
<em>negative</em> Pell equation, and the end of the second period gives (1). For $n = 61$ the period has length $11$,
so the end of the first period gives the solution of $x^2 - 61 y^2 = -1$, $x = 29{,}718$, $y = 3{,}805$, and the end
of the second gives the large solution above.</p>
<p>Every solution is a power of the smallest one $(x_1, y_1)$:
$$x_k + y_k \sqrt n = \big(x_1 + y_1 \sqrt n\big)^k, \tag{3}$$
because multiplying $x + y\sqrt n$ by $x_1 + y_1\sqrt n$ multiplies their norms $x^2 - n y^2$, and both are $1$.
For $n = 7$, squaring $8 + 3\sqrt 7$ gives $127 + 48\sqrt 7$, the next blue entry in the figure.</p>
<p>The demo's code
solved (1) for all $186$ non-square $n$ up to $200$, checked that no smaller solution exists for the $164$ of them
whose $y$ is below $200{,}000$, and for $n$ up to $60$ that every solution with $y \le 3{,}000$ is one of the powers
(3), and that the negative equation is solvable exactly when the period is odd.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>pell(n) {                                     # n not a square
  a0 <- floor(sqrt(n)); (m, d, a) <- (0, 1, a0); period <- []
  repeat {                                    # the period of sqrt(n), exactly
    m <- d * a - m; d <- (n - m * m) / d; a <- floor((a0 + m) / d)
    append a to period
  } until a = 2 * a0
  terms <- a0 followed by the period, twice if its length is odd, without the last term
  (p, q) <- the last convergent of terms       # p_k = a_k * p_{k-1} + p_{k-2}, the same for q
  return (p, q)                               # p^2 - n * q^2 = 1
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter $n$ to see the period of $\sqrt n$ and the smallest solutions of $x^2 - n y^2 = 1$ and, if it exists,
of $x^2 - n y^2 = -1$.</p>
'''
demo_js = ESC + r'''

function peRun() {
    const n = Number(document.getElementById('pen').value), out = document.getElementById('peout');
    if (!Number.isInteger(n) || n < 2 || n > 1e6) { out.textContent = 'Enter an integer from 2 to 1,000,000.'; return; }
    const r = Math.round(Math.sqrt(n));
    if (r * r === n) { out.textContent = n + ' is a square, so x² − ' + n + ' y² = 1 has only x = 1, y = 0.'; return; }
    const { a0, period } = sqrtCF(n), [x, y] = pell(n), neg = negativePell(n);
    const per = period.length > 24 ? period.slice(0, 24).join(', ') + ', ...' : period.join(', ');
    out.textContent = '√' + n + ' = [' + a0 + '; ' + per + '], a period of ' + period.length + '. Smallest solution of x² − ' + n + ' y² = 1: x = ' + x + ', y = ' + y +
        ' (' + x.toString().length + ' digits). ' + (neg ? 'Of x² − ' + n + ' y² = −1: x = ' + neg[0] + ', y = ' + neg[1] + '.' : 'The period is even, so x² − ' + n + ' y² = −1 has no solution.');
}
'''
demo_html = r'''
<div id="demo">
  <p><label>n <input id="pen" type="number" value="61" min="2" style="width: 7em" oninput="peRun()"/></label>
  <button onClick="document.getElementById('pen').value = 991; peRun()">n = 991</button></p>
  <p id="peout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/continued-fractions.html">Continued Fractions</a> - cp-algorithms, convergents, quadratic irrationals and their periods.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/number-theory/ContinuedFractions.h">ContinuedFractions.h</a> - KACTL, best rational approximations.</li>',
]
page('pell-equation/index.html', "Pell's Equation by Continued Fractions", body, 'cores/pell-equation.js', demo_js, demo_html, 'peRun();', further)
