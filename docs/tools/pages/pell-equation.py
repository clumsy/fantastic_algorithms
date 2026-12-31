import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have two square terraces, each with $12$ rows of $12$ paving stones. Take up all the stones, buy one more, and you can lay a single square terrace with $17$ rows of $17$. Count it: $144 + 144 + 1 = 289$, and $17 \cdot 17 = 289$.</p>
<p>That is a lucky accident. Can you do it with seven terraces? Yes. Seven squares of $3 \times 3$ and one more stone make $64$, a square of $8 \times 8$.</p>
<p>And with $61$? An old puzzle tells it with soldiers. Harold's men stood in $61$ equal squares at Hastings. When Harold joined them, they could form one huge square. How many were there at least?</p>
<p>You can try for a year. The large square has $1{,}766{,}319{,}049$ men on each side. In India, Bhāskara found this number in the twelfth century, without any machine.</p>
<p>I like it because such a small question has such an enormous answer, and there is still an easy way to it.</p>

<h3 id="look-for-a-fraction">Look for a Fraction</h3>
<p>For seven terraces you want $x^2 = 7 y^2 + 1$. If you leave out the one stone, $x^2$ is almost $7y^2$. So the fraction $x / y$, times itself, is almost $7$. <b>You are looking for a fraction that is very close to $\sqrt 7 = 2.64575\ldots$</b></p>
<table class="steps">
<thead><tr><th>fraction</th><th>is</th><th>x&sup2;</th><th>7y&sup2;</th><th>difference</th></tr></thead>
<tbody>
<tr><td>2 / 1</td><td>2.0000</td><td>4</td><td>7</td><td>&minus;3</td></tr>
<tr><td>3 / 1</td><td>3.0000</td><td>9</td><td>7</td><td>2</td></tr>
<tr><td>5 / 2</td><td>2.5000</td><td>25</td><td>28</td><td>&minus;3</td></tr>
<tr><td>8 / 3</td><td>2.6667</td><td>64</td><td>63</td><td class="result">1</td></tr>
</tbody>
</table>
<p>Not every good fraction gives a $1$. But one of them does, and there is a way to go through the good ones only.</p>

<h3 id="the-period-of-sqrt-n">The Pattern in a Square Root</h3>
<p>Take a calculator and write down the whole part of $2.64575$. It is $2$. Then turn the rest upside down, $1 / 0.64575$, and do the same again:</p>
<table class="steps">
<thead><tr><th>number</th><th>whole part</th><th>rest</th></tr></thead>
<tbody>
<tr><td>2.64575</td><td>2</td><td>0.64575</td></tr>
<tr><td>1.54858</td><td>1</td><td>0.54858</td></tr>
<tr><td>1.82288</td><td>1</td><td>0.82288</td></tr>
<tr><td>1.21525</td><td>1</td><td>0.21525</td></tr>
<tr><td>4.64575</td><td>4</td><td class="result">0.64575</td></tr>
</tbody>
</table>
<p><b>The rest is the same as at the beginning.</b> So from here on it all comes again: $1, 1, 1, 4, 1, 1, 1, 4$, for ever. Joseph-Louis Lagrange proved in 1770 that this happens for every square root.</p>
<p>These whole parts give you the good fractions, one after another. How that works is in <a href="../stern-brocot/index.html">Stern-Brocot Trees and Continued Fractions</a>. For $\sqrt 7$ they are:</p>
<img src="img/sqrt7.svg" alt="the whole parts 2, 1, 1, 1, 4, 1, 1, 1, 4 for the square root of 7, below them the fractions 2/1, 3/1, 5/2, 8/3, 37/14, 45/17, 82/31, 127/48, 590/223, and the differences, which are 1 at 8/3 and at 127/48"/>

<h3 id="the-solution">The Answer Is at the End of the Pattern</h3>
<p>Stop just before the pattern ends, that is, before the $4$. There the difference is always $1$ or $-1$. For $7$ you are at $8/3$, and it is $1$. So you are done.</p>
<p><b>If it is $-1$, go through the pattern once more.</b> Then it is $1$. For $61$ the pattern has $11$ numbers. After the first time you have $29{,}718$ and $3{,}805$, with a difference of $-1$. After the second time you have the answer for Harold. So it takes $22$ easy steps to find a number with ten digits.</p>
<p><b>Why does the answer get so large?</b> Because of the length of the pattern. For $60$ it has only four numbers, and the answer is $31$ and $4$. For $61$ it has eleven, and you go through twice. Neighbours can be as different as that.</p>

<h3 id="all-the-others">All the Others</h3>
<p>If you have one answer, you have all of them. For seven terraces you go from $x$ and $y$ to the next ones like this:
$$x \to 8x + 21y \qquad y \to 3x + 8y$$</p>
<p>From $8$ and $3$ you get $127$ and $48$. Check it: $127^2 = 16{,}129$ and $7 \cdot 48^2 = 16{,}128$. The next one is $2{,}024$ and $765$. Every answer appears in this list, and none is left out.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>It is more than a puzzle:</p>
<ul>
<li><b>Fractions for a root.</b> $17/12$ is $\sqrt 2$ to within $0.2\%$. The people of Babylon used it. $577/408$ is right to six places.</li>
<li><b>Triangles and squares.</b> You lay $1 + 2 + 3 + \cdots + 8 = 36$ balls in a triangle, and the same number fits into a square of $6 \times 6$. When does that happen again? At $1{,}225$, and this equation finds all of them.</li>
<li><b>Other equations.</b> Many riddles with whole numbers become this one after a little rearranging.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't use a calculator for the real thing.</b> After ten steps its digits are used up. But you can do it all with whole numbers. Write the number in each step as $(\sqrt n + m) / d$. Then $m$ and $d$ are always whole and stay small.</p>
<p><b>The answer itself gets huge.</b> For $n = 991$ it has $30$ digits. Use a type for large whole numbers.</p>
<p><b>Not for $4$, $9$ or $16$ terraces.</b> If $n$ is a square, then $n y^2$ is one as well, and two squares never differ by one, except $0$ and $1$.</p>
<p>In books this is called Pell's equation. John Pell had nothing to do with it. Leonhard Euler mixed him up with somebody else, and the name has stuck.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>one_stone_more(n) {              # n isn't a square
  w <- square root of n, rounded down
  (m, d, a) <- (0, 1, w)
  (x, y) <- (w, 1)               # the fraction now
  (x1, y1) <- (1, 0)             # and before that
  while x^2 - n * y^2 != 1 {
    m <- d * a - m
    d <- (n - m^2) / d           # no remainder
    a <- (w + m) / d, rounded down
    (x, x1) <- (a * x + x1, x)
    (y, y1) <- (a * y + y1, y)
  }
  return x, y
}

next(x, y), from the smallest one (p, q):
  (p * x + n * q * y,  q * x + p * y)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Say how many terraces you have. The page shows the pattern of the root, the smallest answer and the next ones. Try $60$, then $61$, then $62$. For some numbers there is also an answer with one stone too few.</p>
'''
demo_js = ESC + r'''

function peRun() {
    const n = Number(document.getElementById('pen').value), out = document.getElementById('peout');
    if (!Number.isInteger(n) || n < 2 || n > 1e6) { out.textContent = 'Enter a whole number from 2 to 1,000,000.'; return; }
    const r = Math.round(Math.sqrt(n));
    if (r * r === n) { out.textContent = n + ' is a square, and two squares never differ by just one stone.'; return; }
    const { a0, period } = sqrtCF(n), [x, y] = pell(n), neg = negativePell(n);
    const per = period.length > 24 ? period.slice(0, 24).join(', ') + ', ...' : period.join(', ');
    out.textContent = '√' + n + ' = [' + a0 + '; ' + per + '], a pattern of ' + period.length + '. The smallest answer for x² − ' + n + ' y² = 1 is x = ' + x + ', y = ' + y +
        ' (' + x.toString().length + ' digits). ' + (neg ? 'Of x² − ' + n + ' y² = −1: x = ' + neg[0] + ', y = ' + neg[1] + '.' : 'The period is even, so x² − ' + n + ' y² = −1 has no solution.');
}
'''
demo_html = r'''
<div id="demo">
  <p><label>terraces <input id="pen" type="number" value="61" min="2" style="width: 7em" oninput="peRun()"/></label>
  <button onClick="document.getElementById('pen').value = 991; peRun()">991</button></p>
  <p id="peout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/continued-fractions.html">Continued Fractions</a> - cp-algorithms, convergents, quadratic irrationals and their periods.</li>',
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/number-theory/ContinuedFractions.h">ContinuedFractions.h</a> - KACTL, best rational approximations.</li>',
]
page('pell-equation/index.html', "Pell's Equation by Continued Fractions", body, 'cores/pell-equation.js', demo_js, demo_html, 'peRun();', further)
