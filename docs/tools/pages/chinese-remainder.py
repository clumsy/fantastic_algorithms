import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Soldiers stand on a square. In rows of three, two are left over. In rows
of five, three are left over, and in rows of seven, two. There are fewer
than $105$ of them. How many are there?</p>
<p>There are $23$, and no other number below $105$ fits. The three
leftovers name the number completely. The Chinese remainder theorem says
that this always works when no two of the row lengths share a factor, for
all numbers below their product, here $3 \cdot 5 \cdot 7 = 105$.</p>
<p>That is useful for more than puzzles. A number with ninety digits can be
replaced by its remainders by twelve primes, each of which fits in a machine
word. You add and multiply those small numbers, and put the large result
together only once, at the end.</p>
<p>RSA implementations decrypt about four times faster in this way, by
working with two half-size primes. Computer algebra systems compute
determinants with it, and some hardware adds without carries. The puzzle,
with things instead of soldiers, is in Sunzi's <em>Mathematical Classic</em>
from the third to fifth century. Garner published the algorithm below in
1959.</p>
<p>I like it because a number can be taken apart into pieces that do not
interact at all, and put back together exactly.</p>

<h3 id="one-remainder-at-a-time">One Remainder at a Time</h3>
<p>You can find the soldiers without trying every number. Get the
remainders right one after the other, and never spoil one that is already
right (✓). Here $x \bmod 3$ is what is left over when $x$ soldiers stand in rows
of three:</p>
<table class="steps">
<thead><tr><th>step</th><th>$x$</th><th>$\operatorname{mod} 3$</th><th>$\operatorname{mod} 5$</th><th>$\operatorname{mod} 7$</th></tr></thead>
<tbody>
<tr><td>start</td><td>2</td><td class="result">2 ✓</td><td>2</td><td>2</td></tr>
<tr><td>+3</td><td>5</td><td class="result">2 ✓</td><td>0</td><td>5</td></tr>
<tr><td>+3</td><td>8</td><td class="result">2 ✓</td><td class="result">3 ✓</td><td>1</td></tr>
<tr><td>+15</td><td>23</td><td class="result">2 ✓</td><td class="result">3 ✓</td><td class="result">2 ✓</td></tr>
</tbody>
</table>
<p>Start at $2$, which is right for rows of three. Adding $3$ makes one more
row and doesn't change what is left over. So walk in steps of $3$ until rows of
five are right as well. That happens at $8$. Now walk in steps of $15$. They
spoil neither of the two, because $15$ is a multiple of both $3$ and $5$. The
first step reaches $23$, and all three are right.</p>
<p>(The $2$ at the start happens to be right for rows of seven too, but the
steps of $3$ spoil that. Only what you have already walked for is safe.)</p>
<p>The next step size would be $105$, which changes none of them. So the
solutions are $23$, $128$, $233$ and so on, and only $23$ is below
$105$.</p>
<p><b>Why the walk always arrives.</b> The first five places on the walk from
$2$ are $2$, $5$, $8$, $11$ and $14$. Their remainders mod $5$ are $2, 0, 3, 1, 4$: every
possible one, each once. This is no accident. If two of the five places had the
same remainder, the distance between them would be a multiple of $5$. But the
distances are $3$, $6$, $9$ and $12$, and none of these is, because $3$ shares
no factor with $5$. So five places have five different remainders, and the one
you need is among them, exactly once.</p>
<p>That is the whole theorem, and only its names are missing. The row lengths
are called moduli, $m_1, \dots, m_k$. Any two of them must be coprime, and
$M$ is the product of them all. Then for any remainders $r_1, \dots, r_k$
with $0 \le r_i < m_i$ there is exactly one number $x$ with $0 \le x < M$ that
leaves the remainder $r_i$ when divided by $m_i$, for every $i$.</p>

<h3 id="a-cell-for-every-number">A Cell for Every Number</h3>
<p>Here is the same fact as a picture. Write every number into a grid: its
remainder mod $3$ picks the row, and its remainder mod $5$ picks the column.
From one number to the next you go one row down and one column right, and
over an edge you come in again on the other side.</p>
<img src="img/grid.svg" alt="left: the numbers 0 to 14 in a 3 by 5 grid by their remainders mod 3 and mod 5, each cell holding one number, 8 highlighted at row 2, column 3; right: 0 to 23 in a 4 by 6 grid by remainders mod 4 and mod 6, with only 12 cells used, two numbers each" style="display: block; width: 100%; max-width: 32em; margin: 2em auto;"/>
<p>On the left, the numbers from $0$ to $14$ fill the $15$ cells, one each.
So you can also read the grid backwards: row $2$ and column $3$ name the
number $8$, where the walk stopped first.</p>
<p>On the right, the moduli $4$ and $6$ share the factor $2$. The path is back
at its start after $12$ numbers instead of $24$. Half of the cells stay empty,
and the others hold two numbers each. This is why the moduli must be
coprime.</p>

<h3 id="computing-with-remainders">Computing with Remainders</h3>
<p>The remainder of a sum or a product depends only on the remainders of its
parts. So you can multiply $23$ by $4$ in three separate columns:</p>
<table class="steps">
<thead><tr><th></th><th>$\operatorname{mod} 3$</th><th>$\operatorname{mod} 5$</th><th>$\operatorname{mod} 7$</th></tr></thead>
<tbody>
<tr><td>$23$</td><td>2</td><td>3</td><td>2</td></tr>
<tr><td>$4$</td><td>1</td><td>4</td><td>4</td></tr>
<tr><td>product</td><td>2</td><td>12</td><td>8</td></tr>
<tr><td>leaves</td><td class="result">2</td><td class="result">2</td><td class="result">1</td></tr>
</tbody>
</table>
<p>The only number below $105$ with the remainders $2$, $2$ and $1$ is $92$, and
that is $23 \cdot 4$. No column needs another one, so each could run
on a processor of its own.</p>
<p>You must know beforehand that the true result is below $M$. Here it had to
be below $105$, since $92$ and $92 + 105$ have the same remainders. If
results can be negative, use the range from $-M/2$ to $M/2$ instead.</p>

<h3 id="garners-algorithm">Garner's Algorithm</h3>
<p>Walking works for small moduli. With moduli of eight digits it could take
millions of steps. Garner's algorithm calculates how many steps are needed
and takes them all at once.</p>
<p>Look at the walk again. It started at $2$, then took $2$ steps of $3$ and
$1$ step of $15$:
$$23 = 2 + 2 \cdot 3 + 1 \cdot 15.$$
The numbers $2$, $2$ and $1$ are like the digits of a decimal number, only that
the places are worth $1$, $3$ and $15$ instead of $1$, $10$ and $100$. Every $x$
from $0$ to $M - 1$ has such digits $v_1, \dots, v_k$, each with
$0 \le v_i < m_i$:
$$x = v_1 + v_2 m_1 + v_3 m_1 m_2 + \dots + v_k m_1 \cdots m_{k-1}. \tag{1}$$</p>
<p><b>The second digit.</b> How many steps of $3$ lead from $2$ to a number
with the remainder $3$ mod $5$? You need $2 + 3 v_2 \equiv 3 \pmod 5$, so
$3 v_2 \equiv 1 \pmod 5$. To divide by $3$ here, multiply by its
inverse, the number that gives $1$ when multiplied by $3$. That is $2$, because
$3 \cdot 2 = 6$ is $1$ mod $5$. So $v_2 = 1 \cdot 2 = 2$.
<a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a>
shows how to find an inverse without trying.</p>
<p><b>The third digit.</b> Now you need $2 + 2 \cdot 3 + v_3 \cdot 3 \cdot 5
\equiv 2 \pmod 7$. Peel off the digits you know, always modulo $7$, where $-2$ is the same as
$5$. The inverse of $3$ is $5$ here, and the inverse of $5$ is $3$:</p>
<table class="steps">
<thead><tr><th>step</th><th>left side</th><th>right side</th></tr></thead>
<tbody>
<tr><td></td><td>$2 + 2 \cdot 3 + v_3 \cdot 3 \cdot 5$</td><td>2</td></tr>
<tr><td>− 2</td><td>$2 \cdot 3 + v_3 \cdot 3 \cdot 5$</td><td>0</td></tr>
<tr><td>÷ 3</td><td>$2 + v_3 \cdot 5$</td><td>0</td></tr>
<tr><td>− 2</td><td>$v_3 \cdot 5$</td><td>5</td></tr>
<tr><td>÷ 5</td><td>$v_3$</td><td class="result">1</td></tr>
</tbody>
</table>
<p>So $x = 2 + 2 \cdot 3 + 1 \cdot 15 = 23$.</p>
<p><b>Every digit.</b> The remainders are given:
$$x \equiv r_i \pmod{m_i} \quad \text{for every } i. \tag{2}$$
Take (1) modulo $m_i$. Every term after the one with $v_i$ contains the factor
$m_i$ and disappears, and by (2) the rest equals $r_i$:
$$v_1 + v_2 m_1 + \dots + v_i m_1 \cdots m_{i-1} \equiv r_i \pmod{m_i}. \tag{3}$$
Subtract $v_1$ from both sides of (3) and divide by $m_1$. What is left has the
same form with one digit less. Do this for every digit you know, and $v_i$
remains. So start with $t = r_i$, and for $j = 1, \dots, i - 1$ replace $t$ by
$$(t - v_j)\, m_j^{-1} \bmod m_i.$$
At the end $t$ is the digit $v_i$. Here $m_j^{-1}$ is the inverse of $m_j$ modulo
$m_i$.</p>
<p>All of this happens with numbers below $m_i$, so for moduli below $2^{26}$ a
machine word is enough. There are $O(k^2)$ such small operations. The inverses
depend only on the moduli, so they can be computed once and kept. Only the sum
(1) at the end needs big numbers.</p>
<p>Twelve primes just below $2^{26}$ have a product of $94$ digits. That is
enough to multiply any two numbers of up to $46$ digits exactly.</p>

<h3 id="gausss-formula">Gauss's Formula</h3>
<p>Garner takes the remainders one after the other. Gauss treats them all alike:
each gets a weight, a number that you can add to raise this one remainder by $1$
and leave the others as they are.</p>
<p>The weight for rows of three must be $1$ mod $3$, and $0$ mod $5$ and mod
$7$. So it is a multiple of $35$. The number $35$ itself is $2$ mod $3$, but $70$ is
$1$, so the weight is $70$. In the same way, rows of five get $21$ and rows of
seven get $15$. Now start from $0$ and add each
weight as often as its remainder says:
$$2 \cdot 70 + 3 \cdot 21 + 2 \cdot 15 = 233.$$
All three remainders are right. They stay right when you take away $105$, and
$233 - 2 \cdot 105 = 23$.</p>
<p>In general, with $M = m_1 m_2 \cdots m_k$ the product of all the moduli, let
$M_i = M / m_i$, the product of all of them except $m_i$. In the example,
$M_1 = 35$. Multiplying $M_i$ by its inverse modulo $m_i$ makes it $1$ mod $m_i$, as
doubling did for $35$. So the weights are
$e_i = M_i \cdot (M_i^{-1} \bmod m_i)$, and
$$x = \sum_i r_i e_i \bmod M.$$</p>
<p>The formula is short, but every weight can be as large as $M$, so it needs big
numbers all the way. All the weights also change when you add a modulus, while
Garner's algorithm only adds one more digit.</p>

<h3 id="any-moduli">Any Moduli</h3>
<p>What if two moduli share a factor? Walk from $2$ in steps of $4$ and watch the
remainders mod $6$: they are $2, 0, 4, 2, 0, 4$ and so on. Some remainders come
again and again, and the others never.</p>
<p>So a number that is $2$ mod $4$ and $4$ mod $6$ exists: the walk finds $10$
after two steps, and then another every $12$. But no number is $2$ mod $4$ and $3$
mod $6$. The first makes it even and the second makes it odd. The remainders must
agree on the shared factor.</p>
<p>In general, two congruences
$$x \equiv r_1 \pmod{m_1} \tag{4}$$
$$x \equiv r_2 \pmod{m_2} \tag{5}$$
have a common solution exactly when $r_1$ and $r_2$ are equal mod
$g = \gcd(m_1, m_2)$. It is then unique modulo $\text{lcm}(m_1, m_2)$. To find
it, calculate the number of steps $t$ again. By (4), $x$ is on the walk from
$r_1$ in steps of $m_1$:
$$x = r_1 + m_1 t \quad \text{for an integer } t. \tag{6}$$
Putting (6) into (5) and subtracting $r_1$ from both sides leaves only $t$
unknown:
$$m_1 t \equiv r_2 - r_1 \pmod{m_2}. \tag{7}$$
Both $m_1$ and $m_2$ are multiples of $g$, so (7) can only hold if $g$ divides
$r_2 - r_1$. That is the condition above. Then divide everything in (7) by $g$:
$$\frac{m_1}{g}\, t \equiv \frac{r_2 - r_1}{g} \pmod{\frac{m_2}{g}}. \tag{8}$$
Now $m_1 / g$ and $m_2 / g$ are coprime, so $m_1 / g$ has an inverse, which
<a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a>
finds. Multiplying (8) by it gives $t$, and (6) gives $x$.</p>
<p>For $x \equiv 2 \pmod 4$ and $x \equiv 4 \pmod 6$, (7) is
$4t \equiv 2 \pmod 6$. Divided by $g = 2$ it is $2t \equiv 1 \pmod 3$, so $t = 2$
and $x = 2 + 4 \cdot 2 = 10$.</p>
<p>With more than two congruences, combine the first two into one, modulo their
least common multiple. Then combine that one with the third, and so on. It is
the walk from the beginning, for any moduli.</p>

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
<p>Enter remainders and moduli to see the walk that Garner's algorithm
calculates: how many steps of which size, and where they lead. Moduli that share
a factor are combined two at a time instead.</p>
<p>Below that, multiply two large numbers through their remainders by twelve
primes just below $2^{26}$. Each row is computed alone, and Garner's algorithm
puts the result together.</p>
'''
demo_js = ESC + r'''

function crSolve() {
    const out = document.getElementById('crout');
    try {
        const pairs = document.getElementById('crin').value.split(',').map(s => s.trim()).filter(Boolean).map(s => s.split(/\s*mod\s*/).map(Number));
        if (!pairs.length || pairs.some(p => p.length !== 2 || !Number.isInteger(p[0]) || !Number.isInteger(p[1]) || p[1] < 2 || p[1] > 2 ** 26)) throw new Error('write pairs like 2 mod 3, separated by commas, with moduli from 2 to 2^26');
        const rs = pairs.map(p => p[0]), ms = pairs.map(p => p[1]), gcd = (x, y) => y ? gcd(y, x % y) : x;
        for (let i = 0; i < ms.length; i++) for (let j = i + 1; j < ms.length; j++) if (gcd(ms[i], ms[j]) > 1) {
            const r = crt(rs, ms), f = gcd(ms[i], ms[j]);
            out.innerHTML = '<p>' + ms[i] + ' and ' + ms[j] + ' share the factor ' + f + ', so they are combined two at a time: ' +
                (r ? 'x ≡ <b>' + r[0] + '</b> (mod ' + r[1] + '), the least common multiple of the moduli.' : 'no solution, because two of the remainders disagree on a shared factor.') + '</p>';
            return;
        }
        const g = garner(rs, ms), gauss = crtGauss(rs, ms);
        let rows = '<table class="crtab"><tr><th>remainder</th><th>modulus</th><th>steps</th><th>of size</th><th>reach</th></tr>';
        let w = 1n, at = 0n;
        ms.forEach((m, i) => { at += BigInt(g.digits[i]) * w; rows += '<tr><td>' + (((rs[i] % m) + m) % m) + '</td><td>' + m + '</td><td>' + g.digits[i] + '</td><td>' + w + '</td><td>' + at + '</td></tr>'; w *= BigInt(m); });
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
  <p><label>remainders <input id="crin" value="2 mod 3, 3 mod 5, 2 mod 7" size="34" onchange="crSolve()" /></label>
  <button onClick="crSolve()">Solve</button></p>
  <div id="crout"></div>
  <p><label>a <input id="cra" value="31415926535897932384626433832795" size="36" /></label><br>
  <label>b <input id="crb" value="27182818284590452353602874713526" size="36" /></label>
  <button onClick="crMultiply()">Multiply by remainders</button></p>
  <div id="crmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/TEC.1959.5219515">The Residue Number System</a> - Garner (1959).</li>',
 '<li>The Art of Computer Programming, Volume 2, section 4.3.2 - Knuth, modular arithmetic and the mixed-radix conversion.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Chinese_remainder_theorem">Chinese remainder theorem</a> - Wikipedia, with Sunzi\'s problem and the history.</li>',
]
page('chinese-remainder/index.html', 'Chinese Remainder Theorem', body, 'cores/chinese-remainder.js', demo_js, demo_html, 'crSolve(); crMultiply();', further)
