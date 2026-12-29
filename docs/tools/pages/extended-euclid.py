import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A shop takes only coins of $5$ and $8$, and gives change in them too. Can you pay exactly $1$? Yes: hand over
two coins of $8$ and get three coins of $5$ back, because $16 - 15 = 1$. With coins of $6$ and $10$ you can't,
whatever you do, because every sum is even.</p>
<p>The extended Euclidean algorithm tells you the smallest amount that you can pay, and which coins you need for it. It is
Euclid's old way to find the greatest common divisor, and it writes down a little more on the way.</p>
<p>It sounds like a game, but every RSA key is made with it. It finds the number that undoes a multiplication on a
clock, and with that you can divide there.</p>
<p>I like it because nothing has to be guessed. Every line of the calculation is an amount that you can already pay.</p>

<h3 id="paying-one">Paying One</h3>
<p>You have coins of $8$ and of $5$, as many as you like, and so has the shop. Which amounts can you pay?</p>
<p>The first two are easy: $8$ and $5$. Hand over an $8$ and get a $5$ back, and you have paid $3$. So now you can pay $5$ and $3$.
Take the difference again, and you can pay $2$. And the difference of $3$ and $2$ is $1$.</p>
<p>Write down how many coins it takes each time. A minus means that you get them back:</p>
<table class="steps">
<thead><tr><th>pay</th><th></th><th>8s</th><th>5s</th></tr></thead>
<tbody>
<tr><td>8</td><td></td><td>1</td><td>0</td></tr>
<tr><td>5</td><td></td><td>0</td><td>1</td></tr>
<tr><td>3</td><td>8 − 5</td><td>1</td><td>−1</td></tr>
<tr><td>2</td><td>5 − 3</td><td>−1</td><td>2</td></tr>
<tr><td>1</td><td>3 − 2</td><td class="result">2</td><td class="result">−3</td></tr>
</tbody>
</table>
<p>Every row is the row two above it minus the row above it, and that is true for the coins as well. In the last row, two
eights minus three fives make $1$.</p>

<h3 id="as-often-as-it-fits">As Often as It Fits</h3>
<p>With coins of $240$ and $46$ you can take the $46$ away five times before the rest gets smaller than $46$. You
can do that in one go. So first ask how often the smaller number fits into the larger one:</p>
<table class="steps">
<thead><tr><th>pay</th><th>fits</th><th>240s</th><th>46s</th></tr></thead>
<tbody>
<tr><td>240</td><td></td><td>1</td><td>0</td></tr>
<tr><td>46</td><td>5</td><td>0</td><td>1</td></tr>
<tr><td>10</td><td>4</td><td>1</td><td>−5</td></tr>
<tr><td>6</td><td>1</td><td>−4</td><td>21</td></tr>
<tr><td>4</td><td>1</td><td>5</td><td>−26</td></tr>
<tr><td>2</td><td>2</td><td class="result">−9</td><td class="result">47</td></tr>
</tbody>
</table>
<p>$46$ fits into $240$ five times, and $10$ is left. $10$ fits into $46$ four times, and $6$ is left. For the coins do the
same: $0 - 4 \cdot 1 = -4$ and $1 - 4 \cdot (-5) = 21$. In the end $2$ fits into $4$ exactly, and there you stop.</p>
<p><b>Why is $2$ the smallest?</b> Go up the first column. $2$ fits into $4$, so it fits into $6$, which is $4 + 2$. So it
fits into $10$, into $46$ and into $240$. Then every amount you can pay is a multiple of $2$, and there is nothing smaller.</p>
<p>So $2$ divides both numbers, and no larger number does. It is their greatest common divisor, and you write
$\gcd(240, 46) = 2$. In general, for any $a$ and $b$ you get whole numbers $x$ and $y$ with
$$a x + b y = \gcd(a, b).$$
They are called Bézout coefficients, after Étienne Bézout.</p>
<p><b>How long does it take?</b> Not long, because the numbers shrink fast. The worst case is a pair of neighbours in the Fibonacci
sequence, where the smaller one always fits only once. Even for two of them with $63$ digits it takes $299$ steps. In general there
are $O(\log \min(a, b))$ steps. Gabriel Lamé proved this in 1844.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>The puzzle with the two jugs is the same thing with water. You have a jug for $5$ litres and one for $3$, without any marks, and
a tap. How do you measure $4$ litres? Fill the large jug, pour it into the small one, and empty the small one whenever it is
full. After filling twice and emptying twice, $4$ litres are left: $2 \cdot 5 - 2 \cdot 3 = 4$. With jugs for $4$ and $6$ litres you
never get an odd amount. The film <em>Die Hard with a Vengeance</em> made this puzzle famous in 1995:</p>
<img src="img/jugs.svg" alt="two jugs of 5 and 3 litres over eight steps: start, fill 5, pour 5 into 3, empty 3, pour, fill 5, pour, empty 3; the large jug holds 0, 5, 2, 2, 0, 5, 4, 4 and the small one 0, 0, 3, 0, 2, 2, 3, 0; the 5 is filled twice and the 3 emptied twice, so 4 = 2 times 5 minus 2 times 3" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="alternative-intuition-squares">Alternative Intuition: Squares in a Rectangle</h3>
<p>Take a rectangle of $26$ by $10$ and cut off squares, always as large as possible. First two of $10$ by $10$, then one of $6$ by
$6$, one of $4$ by $4$, and two of $2$ by $2$. Then nothing is left. How many squares there are of each size tells how often one
number fits into the other. And the side of the last square is the greatest common divisor. It fits into every square before it,
so it fits into the whole rectangle:</p>
<img src="img/squares.svg" alt="a 26 by 10 rectangle cut into two 10 by 10 squares, one 6 by 6, one 4 by 4 and two 2 by 2 squares; the counts 2, 1, 1, 2 are the quotients of Euclid's algorithm and the last side, 2, is the gcd" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="inverses">Inverses</h3>
<p>On a clock with $8$ hours, which number times $5$ gives $1$? We know it already. Two eights minus three fives are $1$. On this clock
an $8$ is nothing, so $-3$ times $5$ is $1$. And $-3$ is the same as $5$. Check it: $5 \cdot 5 = 25$, which is three rounds
and $1$.</p>
<p>This number is called the inverse of $5$ modulo $8$. Multiplying by it undoes multiplying by $5$, so it is how you divide on a
clock. The secret key of <a href="../rsa/index.html">RSA</a> is found in this way.</p>
<p>On a clock with $10$ hours, $6$ has no inverse. With tens and sixes you can't pay $1$. In general $a$ has an inverse
modulo $m$ exactly when $\gcd(a, m) = 1$. <a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a>
shows other ways to find it, and how to get very many at once.</p>

<h3 id="every-way-to-pay">Every Way to Pay</h3>
<p>How do you pay $14$ with coins of $6$ and $10$? The algorithm says that $2 \cdot 6 - 1 \cdot 10 = 2$. You need seven times as
much, so take seven times as many coins: $14$ sixes, and $7$ tens back. That is right, but it is a lot of coins.</p>
<p><b>Swap some of them.</b> Five sixes are worth as much as three tens. So hand over five sixes less, and get three tens less
back:</p>
<table class="steps">
<thead><tr><th>6s</th><th>10s</th><th>together</th></tr></thead>
<tbody>
<tr><td>14</td><td>−7</td><td>84 − 70</td></tr>
<tr><td>9</td><td>−4</td><td>54 − 40</td></tr>
<tr><td>4</td><td>−1</td><td>24 − 10</td></tr>
<tr><td>−1</td><td>2</td><td>20 − 6</td></tr>
</tbody>
</table>
<p>All of these are $14$, and there are no other ways than to go on like this in both directions. An odd amount can't be paid at
all.</p>
<p><b>In general</b> you look for whole numbers with $a x + b y = c$. Let $g = \gcd(a, b)$, and let $x_0$ and $y_0$ be what the
algorithm finds. If $g$ doesn't divide $c$, there is no solution. Otherwise there is one for every whole number $k$:
$$x = x_0 \frac{c}{g} + k \frac{b}{g}, \qquad y = y_0 \frac{c}{g} - k \frac{a}{g}$$
Such equations are called Diophantine, after Diophantus of Alexandria.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># each row: an amount r, paid with x times a and y times b
extended_gcd(a, b) {
  (r0, x0, y0) <- (a, 1, 0)
  (r1, x1, y1) <- (b, 0, 1)
  while r1 != 0 {
    q <- r0 div r1
    next <- (r0 - q * r1, x0 - q * x1, y0 - q * y1)
    (r0, x0, y0) <- (r1, x1, y1)
    (r1, x1, y1) <- next
  }
  # a * x0 + b * y0 = r0 = gcd(a, b)
  return (r0, x0, y0)
}

# all whole numbers with a * x + b * y = c
diophantine(a, b, c) {
  (g, x0, y0) <- extended_gcd(a, b)
  if c mod g != 0: return "no solution"
  for every whole number k:
    x = x0 * (c / g) + k * (b / g)
    y = y0 * (c / g) - k * (a / g)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose two coins, and see how to pay the smallest amount with them. The numbers may
be as large as you like.</p>
'''
demo_js = ESC + r'''

function euRun() {
    const out = document.getElementById('euout');
    let a, b;
    try { a = BigInt(document.getElementById('eua').value.trim()); b = BigInt(document.getElementById('eub').value.trim()); }
    catch (e) { out.innerHTML = '<p>Enter two integers.</p>'; return; }
    const steps = [], [g, x, y] = extendedGcd(a, b, steps), shown = steps.length <= 14 ? steps : steps.slice(0, 6).concat([null], steps.slice(-6));
    const rows = shown.map(s => s ? '<tr><td>' + s.r + '</td><td>' + (s.q === null ? '' : s.q) + '</td><td>' + s.x + '</td><td>' + s.y + '</td></tr>' : '<tr><td colspan="4">… ' + (steps.length - 12) + ' more rows …</td></tr>').join('');
    out.innerHTML = '<p style="word-break: break-all;">gcd = <b>' + g + '</b> = (' + a + ') · (' + x + ') + (' + b + ') · (' + y + '), after ' + Math.max(0, steps.length - 2) + ' steps. It is the smallest amount, and the greatest common divisor.</p>' +
        '<table class="trace" style="word-break: break-all;"><tr><th>pay</th><th>fits</th><th>a</th><th>b</th></tr>' + rows + '</table>';
}
'''
demo_html = r'''
<div id="demo">
  <label>coin a <input type="text" id="eua" value="8" size="24" oninput="euRun()" /></label>
  <label>coin b <input type="text" id="eub" value="5" size="24" oninput="euRun()" /></label>
  <button onClick="document.getElementById('eua').value = '359579325206583560961765665172189099052367214309267232255589801'; document.getElementById('eub').value = '222232244629420445529739893461909967206666939096499764990979600'; euRun()">Fibonacci worst case</button>
  <button onClick="document.getElementById('eua').value = '240'; document.getElementById('eub').value = '46'; euRun()">240 and 46</button>
  <div id="euout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Extended_Euclidean_algorithm">Extended Euclidean algorithm</a> - Wikipedia, with the table method and polynomial version.</li>',
 '<li><a href="../pollard-rho/index.html">Pollard\'s Rho</a> - finding factors with gcds of differences.</li>',
]
page('extended-euclid/index.html', 'Extended Euclidean Algorithm', body, 'cores/extended-euclid.js', demo_js, demo_html, 'euRun();', further)
