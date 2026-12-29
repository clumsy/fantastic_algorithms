import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Six of thirteen people get a ticket. There are $1{,}716$ ways to choose them, and
that number leaves $1$ when you divide it by $5$. You can find the $1$ without ever
seeing the $1{,}716$. Put the people at round tables of five, and count only the
choices that take whole tables.</p>
<p>This works for numbers of any size. In how many ways can you choose $300$ million of
a billion people? The answer has more than $200$ million digits. To find what it
leaves when divided by $7$, you need eleven small steps.</p>
<p>The same idea explains a picture. Colour the odd numbers in Pascal's triangle, and
you get triangles made of triangles made of triangles, for ever.</p>
<p>These numbers of ways are called binomial coefficients, and you write
$\binom{13}{6} = 1716$. Édouard Lucas found the rule in 1878. Ernst Kummer had found
in 1852 how often a prime divides such a number. Programming contests ask for both
again and again.</p>
<p>I like it because a few people at a table explain a fractal.</p>

<h3 id="whole-tables">Whole Tables</h3>
<p>Seat the thirteen people: five at one round table, five at another, and the last
three on single chairs. Now choose six of them.</p>
<p><b>Choices that split a table.</b> Say that two of the five people at the first table
are chosen. Turn this choice by one seat, so that it falls on their neighbours. That is
another choice of six people. Turn it again and again. After five turns you are back at
the first one. So these five choices form a group.</p>
<p>Every choice that splits a table belongs to such a group of five. If it splits both
tables, always turn the first one. A number made of fives leaves nothing when divided by
$5$, so you can forget all these choices.</p>
<p><b>Choices that take whole tables.</b> Now only choices are left in which each table
goes completely or not at all. For six people that means one table and one chair. There
are $2$ tables and $3$ chairs to choose from, so there are $2 \cdot 3 = 6$ ways:</p>
<table class="steps">
<thead><tr><th>choices</th><th>ways</th><th>left over</th></tr></thead>
<tbody>
<tr><td>split a table</td><td>1,710</td><td>0</td></tr>
<tr><td>whole tables</td><td>6</td><td>1</td></tr>
<tr><td>all</td><td>1,716</td><td class="result">1</td></tr>
</tbody>
</table>
<p>What if only four people get a ticket? Four can't fill a table, and there are only three
chairs. So every choice splits a table, and the number of ways must be a multiple of $5$.
It is: $715 = 5 \cdot 143$.</p>
<p><b>Why it must be a prime.</b> Take a table with four seats, and choose two people who
sit opposite each other. After two turns the same two are chosen again, so this group has
only two choices and not four. With a prime number of seats that can't happen. Then a
group always has as many choices as the table has seats.</p>

<h3 id="lucas-theorem">Lucas' Theorem</h3>
<p>Look at how the numbers were cut up. Thirteen people are $2$ fives and $3$ ones, and six
are $1$ five and $1$ one. These are the digits of $13$ and $6$ in base $5$:</p>
<table class="steps">
<thead><tr><th></th><th>fives</th><th>ones</th></tr></thead>
<tbody>
<tr><td>13 people</td><td>2</td><td>3</td></tr>
<tr><td>6 tickets</td><td>1</td><td>1</td></tr>
<tr><td>ways</td><td class="result">2</td><td class="result">3</td></tr>
</tbody>
</table>
<p>In each column you choose the lower number from the upper one: $1$ of $2$ tables, and $1$
of $3$ chairs. Then you multiply.</p>
<p>For more people you need larger tables. $63$ people fill $2$ tables of $25$ and $2$ tables
of $5$, and $3$ sit on chairs. Choose $31$ of them, which is $25 + 5 + 1$. So you take $1$ of
the $2$ large tables, $1$ of the $2$ small ones and $1$ of the $3$ chairs. That is
$2 \cdot 2 \cdot 3 = 12$, which leaves $2$ when divided by $5$. The full number is
$916{,}312{,}070{,}471{,}295{,}267$, and it leaves $2$ as well.</p>
<p>In general, write $n$ and $k$ in base $p$ for a prime $p$, with the digits $n_i$ and $k_i$.
Then
$$\binom{n}{k} \equiv \prod_i \binom{n_i}{k_i} \pmod p.$$
If a digit of $k$ is larger than the digit of $n$ above it, there is no way to choose, and
that factor is $0$. Then $p$ divides $\binom{n}{k}$.</p>
<p>All the small binomials are made of numbers below $p$. So a table of the factorials below
$p$ is enough, and you divide with
<a href="../modular-inverse/index.html">Modular Inverses and Montgomery’s Trick</a>. For
$n = 10^{18}$ and $p = 7$ there are $22$ digits, and so $22$ small steps.</p>
<p><b>In books</b> you find the round table as a formula. Multiply out $(1 + x)^5$, and you get
$1 + 5x + 10x^2 + 10x^3 + 5x^4 + x^5$. Modulo $5$ only $1 + x^5$ is left. So the table goes not at
all or completely, and everything in between comes in fives.</p>

<h3 id="a-fractal-from-odd-numbers">A Fractal from Odd Numbers</h3>
<p>Row $6$ of Pascal's triangle is $1, 6, 15, 20, 15, 6, 1$. Only four of these numbers are
odd. Which ones?</p>
<p>Odd means that dividing by $2$ leaves $1$, so take $p = 2$ and write everything in binary.
$6$ is $110$. A digit $1$ of $k$ is only allowed where $6$ has a $1$ too. So $k$ can be $000$,
$010$, $100$ or $110$, which is $0$, $2$, $4$ or $6$. These are the four odd places.</p>
<p>Now compare the rows $0$ to $15$ with the rows $16$ to $31$. The later ones have one more
digit in front, a $1$. There $k$ may have a $0$ or a $1$, and for the other digits nothing
changes. So the first sixteen rows appear twice, side by side, with a gap in between. The same
happens at every power of $2$, and that makes the fractal:</p>
<img src="img/pascal.svg" alt="Pascal's triangle modulo 2 for rows 0 to 31, showing Sierpinski's triangle, and modulo 3 for rows 0 to 26, with residues 1 in blue and 2 in red, also self-similar" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="counting-the-carries">Counting the Carries</h3>
<p>For $4$ of $13$ people the number of ways, $715$, is a multiple of $5$. How many times can you
divide it by $5$? Add the $4$ who are chosen and the $9$ who are not, in base $5$:</p>
<table class="steps">
<thead><tr><th></th><th>fives</th><th>ones</th></tr></thead>
<tbody>
<tr><td>chosen, 4</td><td>0</td><td>4</td></tr>
<tr><td>not chosen, 9</td><td>1</td><td>4</td></tr>
<tr><td>all, 13</td><td>2</td><td>3</td></tr>
</tbody>
</table>
<p>In the last column, $4 + 4 = 8$. That is $3$ and one five to carry. There is one carry, and
$5$ divides $715$ once. This always works, and it is called Kummer's theorem: the prime $p$
divides $\binom{n}{k}$ as many times as there are carries when you add $k$ and $n - k$ in
base $p$.</p>
<p><b>Why carries?</b> Remember that $\binom{13}{4} = \frac{13!}{4! \cdot 9!}$. The fives in $13!$
come from $5$ and $10$, so there are two. In $9!$ there is one, from $5$, and in $4!$ there is
none. So one five is left over in the fraction. A carry is just that: a full five in the whole
that is in neither of the two parts. With $25$, $125$ and so on it is the same.</p>
<p>Take $1$ of $25$ people. In base $5$ that is $1 + 44 = 100$, with two carries. And there are $25$
ways, which you can divide by $5$ twice.</p>

<h3 id="powers-of-a-prime">Powers of a Prime</h3>
<p>What does $715$ leave when divided by $25$? Now a table of five isn't enough, but you can take
the fives out first.</p>
<p>Kummer's theorem says that there is one. The rest is $13!$ without its fives, divided by $4!$ and
$9!$ without theirs. Modulo $25$ these are $7$, $24$ and $1$. Since $24$ is the same as $-1$,
dividing $7$ by it gives $-7$, or $18$. Put the five back: $5 \cdot 18 = 90$, which leaves $15$. And
$715 = 28 \cdot 25 + 15$.</p>
<p>How do you get $n!$ without its fives when $n$ has $18$ digits? Two things help:</p>
<ul>
<li>Modulo $25$, the numbers repeat after $25$. So multiply the numbers of one block that aren't
multiples of $5$, and raise the result to the number of blocks.</li>
<li>The multiples $5, 10, 15, \dots$ without one five each are $1, 2, 3, \dots$ up to $n / 5$. That
is the same question for a smaller number.</li>
</ul>
<p>For any prime power $p^e$, let $n!_p$ be $n!$ without its factors $p$. Let $B$ be the product of one
full block, and $R$ that of the last one, which may be incomplete:
$$n!_p \equiv B^{\lfloor n / p^e \rfloor} \cdot R \cdot \lfloor n / p \rfloor!_p \pmod{p^e}.$$
With a table of the products in one block, this takes $O(\log_p n)$ steps.</p>

<h3 id="any-modulus">Any Modulus</h3>
<p>What is the last digit of $\binom{13}{6}$? Ten is not a prime, but it is $2 \cdot 5$. Modulo $5$ the
answer was $1$. Modulo $2$ it is $0$, since $13$ is $1101$ in binary, $6$ is $0110$, and the $6$ has a $1$
where the $13$ has a $0$. Only one digit is even and leaves $1$ when divided by $5$: it is $6$. And indeed
the number is $1716$.</p>
<p>So for any modulus, split it into powers of primes and solve each. Then the
<a href="../chinese-remainder/index.html">Chinese Remainder Theorem</a> puts the answers together.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># C(n, k) mod p for a prime p
binom_mod_p(n, k, p) {
  r <- 1
  while n > 0 or k > 0 {
    # the last digits in base p
    a <- n mod p; b <- k mod p
    if b > a: return 0
    r <- r * C(a, b) mod p
    n <- n / p; k <- k / p
  }
  return r
}

# C(n, k) mod any m
binom_mod(n, k, m) {
  for each prime power p^e in m {
    solve mod p^e
  }
  join by the Chinese remainder theorem
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter $n$, $k$ and a modulus. For each prime in the modulus you see the digits of both numbers, how many
carries there are, and what is left over. Each prime power in the modulus can be at most a million, because
the table for it has that many entries.</p>
'''
demo_js = ESC + r'''

function luRun() {
    const out = document.getElementById('luout'), ns = document.getElementById('lun').value.trim(), ks = document.getElementById('luk').value.trim(), m = Math.floor(+document.getElementById('lum').value);
    if (!/^\d+$/.test(ns) || !/^\d+$/.test(ks)) { out.textContent = 'n and k must be whole numbers.'; return; }
    if (!(m >= 1) || m > 1e12) { out.textContent = 'The modulus must be between 1 and 10^12.'; return; }
    const n = BigInt(ns), k = BigInt(ks), fs = factorise(m);
    if (fs.some(([p, e]) => p ** e > 1e6)) { out.textContent = 'Each prime power in the modulus must be at most 1,000,000 for the demo (its table has that many entries).'; return; }
    const digits = (x, p) => { const d = []; do { d.push(x % BigInt(p)); x /= BigInt(p); } while (x > 0n); return d; };
    let html = '';
    for (const [p, e] of fs) {
        const dn = digits(n, p), dk = digits(k, p), L = Math.max(dn.length, dk.length), v = k <= n ? carries(n, k, p) : 0;
        const show = L <= 24;
        const res = e === 1 ? binomModPrime(n, k, p) : binomModPrimePower(n, k, p, e);
        const say = (d) => [...Array(L)].map((_, i) => d[L - 1 - i] ?? 0n).join(' · ');
        html += '<p><strong>mod ' + p + (e > 1 ? '<sup>' + e + '</sup>' : '') + '</strong>: ' + (show ? 'in base ' + p + ', n is ' + say(dn) + ' and k is ' + say(dk) + '. ' : '') +
            (k > n ? 'k is larger than n, so there is no way to choose: 0.' : (v ? v + (v === 1 ? ' carry' : ' carries') + ', so ' + p + ' divides C(n, k) ' + (v === 1 ? 'once' : v + ' times') : 'No carry, so ' + p + ' does not divide C(n, k)') + '. It leaves ' + res + '.') + '</p>';
    }
    html += '<p>C(n, k) mod ' + m + ' = <strong>' + binomMod(n, k, m) + '</strong>' + (fs.length > 1 ? ', joined by the Chinese remainder theorem.' : '.') + '</p>';
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label style="white-space: nowrap">n <input id="lun" size="22" value="13"/></label>
  <label style="white-space: nowrap">k <input id="luk" size="12" value="6"/></label>
  <label style="white-space: nowrap">m <input id="lum" size="10" value="10"/></label>
  <button onClick="luRun()">Compute</button>
  <button onClick="[['lun', '1000000000000000000'], ['luk', 12], ['lum', 142857]].forEach(([id, x]) => document.getElementById(id).value = x); luRun()">Huge numbers</button>
  <div id="luout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2307/2369308">Théorie des fonctions numériques simplement périodiques</a> - Lucas (1878), with the theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1515/crll.1852.44.93">Über die Ergänzungssätze zu den allgemeinen Reciprocitätsgesetzen</a> - Kummer (1852), with the carries theorem.</li>',
 '<li>Binomial Coefficients Modulo Prime Powers - Granville (1997), Canadian Mathematical Society Conference Proceedings 20.</li>',
]
page('lucas-theorem/index.html', "Lucas' Theorem and Binomials Modulo m", body, 'cores/lucas-theorem.js', demo_js, demo_html, 'luRun();', further)
