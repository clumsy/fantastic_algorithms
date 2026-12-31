import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Today is Monday. Which day is it in $2^{100}$ days? The number has $31$ digits, but you don't need them. A week has seven days, so
all that counts is what is left over when you divide by $7$. And for the powers of $2$ that is $2, 4, 1, 2, 4, 1$ and so on, a circle of
three. You will see in a minute that it is a Wednesday.</p>
<p>The powers of every number go round in a circle like this. Fermat's little theorem tells you how long the circle is. After that a huge
power is no harder than a small one.</p>
<p>It is good for more than calendars. With it you can divide on a clock, show that a number isn't a prime without finding a divisor,
and see why RSA works.</p>
<p>Pierre de Fermat wrote it down in a letter in 1640 and left out the proof. Leonhard Euler found one almost a hundred years later.</p>
<p>I like it because a circle with three places gets rid of a number with $31$ digits.</p>

<h3 id="which-day-is-it">Which Day Is It?</h3>
<p>Start with small powers. In two days it is Wednesday, in four days Friday. Eight days are one week and a day:</p>
<table class="steps">
<thead><tr><th>days</th><th>left over</th><th>day</th></tr></thead>
<tbody>
<tr><td>2</td><td>2</td><td>Wednesday</td></tr>
<tr><td>4</td><td>4</td><td>Friday</td></tr>
<tr><td>8</td><td>1</td><td>Tuesday</td></tr>
<tr><td>16</td><td>2</td><td>Wednesday</td></tr>
<tr><td>32</td><td>4</td><td>Friday</td></tr>
<tr><td>64</td><td>1</td><td>Tuesday</td></tr>
</tbody>
</table>
<p><b>You never need the large numbers.</b> Take what was left over in the row above and double it. $4$ doubled is $8$, and that leaves
$1$. As soon as you are at $1$, everything comes again from the start.</p>
<p>So one round takes three steps. $100$ is $33$ rounds and one step more. Then $2^{100}$ leaves the same as $2^1$, which is $2$, and it is a
Wednesday.</p>

<h3 id="back-after-six-steps">Back After Six Steps</h3>
<p>What if you start with another number than $2$? Here are the first six powers of $1$ to $6$, and always what is left over when you divide
by $7$:</p>
<table class="steps">
<thead><tr><th></th><th>1st</th><th>2nd</th><th>3rd</th><th>4th</th><th>5th</th><th>6th</th></tr></thead>
<tbody>
<tr><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td>1</td><td class="result">1</td></tr>
<tr><td>2</td><td>2</td><td>4</td><td>1</td><td>2</td><td>4</td><td class="result">1</td></tr>
<tr><td>3</td><td>3</td><td>2</td><td>6</td><td>4</td><td>5</td><td class="result">1</td></tr>
<tr><td>4</td><td>4</td><td>2</td><td>1</td><td>4</td><td>2</td><td class="result">1</td></tr>
<tr><td>5</td><td>5</td><td>4</td><td>6</td><td>2</td><td>3</td><td class="result">1</td></tr>
<tr><td>6</td><td>6</td><td>1</td><td>6</td><td>1</td><td>6</td><td class="result">1</td></tr>
</tbody>
</table>
<p>Look at the last column. After six steps every number is at $1$. Some have been there before, $2$ after three steps and $6$ after
two. Then six steps are two or three whole rounds. The numbers $3$ and $5$ need all six:</p>
<img src="img/powers.svg" alt="the numbers 1 to 6 on two circles: times 3 goes through 3, 2, 6, 4, 5 and 1, six steps and all the numbers; times 2 goes through 2, 4 and 1 only, three steps, and never gets to 3, 5 and 6" style="display: block; width: 90%; margin: 2em auto;"/>
<p><b>This is Fermat's little theorem.</b> Six is one less than seven, and it is like this for every prime $p$. If $p$ doesn't divide
$a$, then after $p - 1$ steps you are back at $1$:
$$a^{p-1} \equiv 1 \pmod p$$
The sign with three lines says that both sides leave the same when you divide by $p$. How many steps a number really needs is called its
order.</p>

<h3 id="what-you-can-do-with-it">What You Can Do with It</h3>
<p><b>Shorten a power.</b> What does $5^{2026}$ leave when you divide by $7$? Every six steps you are back at $1$, and $2026$ is $337$ times
six and four more. So take $5^4$. The table says $2$.</p>
<p><b>Divide.</b> On a clock with $7$ hours, how do you divide by $3$? The $6$th power of $3$ leaves $1$, so $3$ times its $5$th power leaves
$1$. That $5$th power is $5$. So multiply by $5$, and you have divided by $3$. Try it with $6$: $6 \cdot 5 = 30$ leaves $2$, and that is a third
of $6$. In general you divide by $a$ when you multiply by $a^{p-2}$. <a href="../modular-inverse/index.html">Modular Inverses and
Montgomery’s Trick</a> has more ways.</p>
<p><b>Show that a number isn't a prime.</b> Is $91$ one? If it is, then $2^{90}$ must leave $1$. It leaves $64$. So $91$ isn't a prime, and you
know it without having found $7 \cdot 13$. This works for numbers with hundreds of digits, whose divisors nobody can find.</p>
<p><b>But some numbers cheat.</b> $561$ is $3 \cdot 11 \cdot 17$, and still $a^{560}$ leaves $1$ for every $a$ that has no divisor in common
with it. There are seven such numbers below $10{,}000$, the Carmichael numbers. The
<a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> looks more closely and catches them too.</p>
<p><b>Keep a secret.</b> In <a href="../rsa/index.html">RSA</a> two powers take you round the circle and back to the message.</p>
<p>All of this needs large powers. <a href="../binary-exponentiation/index.html">Binary Exponentiation</a> finds them in a few
steps.</p>

<h3 id="why-it-holds">Why It Works</h3>
<p>Multiply each of the numbers $1$ to $6$ by $3$, and keep what is left over after dividing by $7$. You get $3, 6, 2, 5, 1$ and $4$. These
are the same six numbers in another order.</p>
<p><b>So both rows have the same product.</b> The first is $1 \cdot 2 \cdot 3 \cdot 4 \cdot 5 \cdot 6 = 720$. The second is $720$ with six more
threes in it. They leave the same when you divide by $7$, so the six threes don't change anything. That means $3^6$ leaves $1$.</p>
<p><b>Why are they always the same numbers?</b> If two of them came out equal, $3$ times their difference would be a multiple of $7$. But $7$
divides neither $3$ nor the difference. This is where you need a prime.</p>

<h3 id="when-it-is-not-a-prime">When It Isn't a Prime</h3>
<p>What is the last digit of $7^{222}$? Now you divide by $10$, and $10$ is no prime. The last digits of the powers of $7$ are $7, 9, 3, 1$
and then the same again. One round takes four steps, and $222$ is $55$ rounds and two steps. So the last digit is $9$.</p>
<p><b>Where does the four come from?</b> The numbers below $10$ that have no divisor in common with it are $1, 3, 7$ and $9$. There are four of
them, and after four steps each of them is at $1$. The others never get there. The powers of $2$ end in $2, 4, 8, 6$, and that is even for ever.</p>
<p>Euler gave this count a name, $\varphi(10) = 4$, and showed that it works for every $n$. If $a$ and $n$ have no common divisor, then
$$a^{\varphi(n)} \equiv 1 \pmod n.$$
For a prime it is $p - 1$ again. For a product of two primes it is $(p - 1)(q - 1)$, so $\varphi(10) = 1 \cdot 4$.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>You can also see it with beads. String three beads, each black or white. There are $2^3 = 8$ ways. Put the two with a single colour
aside, and six are left.</p>
<p>Now move the first bead to the end, again and again. After three moves you have the string that you started with. So the six fall into groups
of three, and $3$ divides $2^3 - 2$. With a prime number of beads and $a$ colours it is always like this, and $p$ divides $a^p - a$.</p>
<p>With four beads it goes wrong. Black, white, black, white comes back after only two moves, and $14$ isn't a multiple of $4$:</p>
<img src="img/necklaces.svg" alt="left: with 3 beads in 2 colours, the 6 two-colour strings form 2 rotation groups of exactly 3, and the 2 one-colour strings are set aside; right: with 4 beads, the 14 two-colour strings form groups of 4, 4, 4 and 2, because the alternating string repeats after 2 rotations, so 4 does not divide 14" style="display: block; width: 90%; margin: 2em auto;"/>
<p>If you count the groups, you know how many different necklaces there are. <a href="../burnside/index.html">Burnside’s Lemma and Pólya
Counting</a> does that for every number of beads.</p>

<h3 id="squares-and-reciprocity">Is It a Square?</h3>
<p>On the clock with $7$ hours, $1, 2$ and $4$ are squares: $1 \cdot 1 = 1$, $3 \cdot 3$ leaves $2$, and $2 \cdot 2 = 4$. How can you tell without
trying?</p>
<p><b>Stop halfway.</b> Look at the $3$rd column of the table. It is $1$ for $1, 2$ and $4$, and $6$ for the others. $6$ is the same as
$-1$. It is like this for every prime but $2$: $a^{(p-1)/2}$ is $1$ if $a$ is a square, and $-1$ if it isn't. This is Euler's criterion.
<a href="../square-roots-mod-p/index.html">Square Roots Modulo p</a> then finds the root.</p>
<p><b>Two primes know about each other.</b> $11$ leaves $4$ on the clock with $7$ hours, so it is a square there. Is $7$ a square on the clock with
$11$ hours? The answers are always the same, unless both primes leave $3$ when you divide by $4$. Here both do, so it isn't.</p>
<p>Gotthold Eisenstein found a picture for this in 1844. Draw a box, half of $7$ wide and half of $11$ high, and its diagonal. Count the points
with whole numbers. There are $8$ below the diagonal. That is even, so $11$ is a square. There are $7$ above it. That is odd, so $7$ isn't:</p>
<img src="img/reciprocity.svg" alt="the box 0 < x < 7/2, 0 < y < 11/2 with its 15 lattice points and the diagonal y = 11x/7; 8 points below it in blue give (11 | 7) = +1, and 7 points above it in red give (7 | 11) = -1" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="adding-up-phi">How Many Go All the Way Round?</h3>
<p>$3$ and $5$ go through all six numbers before they are back. Such numbers are called primitive roots. Does every prime have some? Diffie-Hellman
wants to know, because there it takes a number with a long way round.</p>
<p>Gauss answered this with a row of fractions. Write $\frac{1}{12}, \frac{2}{12}$ and so on up to $\frac{12}{12}$, and shorten them. Each
number that divides $12$ turns up as a denominator, $6$ for example in $\frac{1}{6}$ and $\frac{5}{6}$. For a denominator $d$ there are
$\varphi(d)$ fractions. Together they are the twelve that you started with:</p>
<img src="img/fractions.svg" alt="the fractions 1/12 to 12/12 reduced to lowest terms and sorted by denominator: 1/1; 1/2; 1/3, 2/3; 1/4, 3/4; 1/6, 5/6; 1/12, 5/12, 7/12, 11/12; the counts are phi of 1, 2, 3, 4, 6 and 12, which add up to 12" style="display: block; width: 85%; margin: 2em auto;"/>
<p>In the same way sort the numbers $1$ to $p - 1$ by the steps they need. At most $\varphi(d)$ of them need $d$ steps. As these add up to
exactly $p - 1$, none of the groups can be smaller. So $\varphi(p - 1)$ numbers go all the way round. For $7$ that is
$\varphi(6) = 2$, the $3$ and the $5$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># what a^e leaves when divided by the prime p,
# which doesn't divide a
big_power(a, e, p) = pow(a, e mod (p - 1), p)

# multiply by this to divide by a
inverse(a, p) = pow(a, p - 2, p)

# false: n is certainly not a prime
maybe_prime(n, a) = (pow(a, n - 1, n) = 1)

# how many of 1..n have no divisor in common with n
phi(n) = n * product of (1 - 1/q) over primes q | n

# the length of the circle of a
order(a, n) {
  k <- phi(n)
  for each prime q that divides k {
    while q | k and pow(a, k / q, n) = 1: k <- k / q
  }
  return k
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a number and a clock, and watch the powers go round. Then test whether a number may be a prime.
Try $561$ as well, which cheats.</p>
'''
demo_js = ESC + r'''

function feRun() {
    let a, n;
    try { a = BigInt(document.getElementById('fea').value.trim()); n = BigInt(document.getElementById('fen').value.trim()); } catch (e) { document.getElementById('feout').textContent = 'Whole numbers only.'; return; }
    const out = document.getElementById('feout');
    if (n < 2n || n > 200n || a < 1n) { out.textContent = 'Take a clock with 2 to 200 hours, so that it fits, and a number from 1 on.'; return; }
    const ph = phi(n), units = []; for (let k = 1n; k < n; k++) if (gcd(k, n) === 1n) units.push(k);
    const W = 360, cx = 180, cy = 180, R = 150, N = Number(n), pos = k => [cx + R * Math.sin(2 * Math.PI * Number(k) / N), cy - R * Math.cos(2 * Math.PI * Number(k) / N)];
    const cyc = []; if (gcd(a, n) === 1n) { let x = 1n; do { cyc.push(x); x = x * a % n; } while (x !== 1n && cyc.length <= N); }
    const on = new Set(cyc.map(String)), r = N > 40 ? 3 : 11;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    cyc.forEach((x, i) => { const [x1, y1] = pos(x), [x2, y2] = pos(cyc[(i + 1) % cyc.length]); svg += '<line x1="' + x1 + '" y1="' + y1 + '" x2="' + x2 + '" y2="' + y2 + '" stroke="red" stroke-opacity="0.7"/>'; });
    for (let k = 0n; k < n; k++) { const [x, y] = pos(k), u = gcd(k, n) === 1n; svg += '<circle cx="' + x + '" cy="' + y + '" r="' + r + '" fill="white" stroke="' + (on.has(String(k)) ? 'red' : u ? 'black' : 'gray') + '" stroke-opacity="' + (u ? 1 : 0.4) + '"/>' + (N <= 40 ? '<text x="' + x + '" y="' + (y + 4) + '" text-anchor="middle" font-size="10" fill="black">' + k + '</text>' : ''); }
    document.getElementById('fefig').innerHTML = svg + '</svg>';
    if (!cyc.length) { out.textContent = gcd(a, n) + ' divides both ' + a + ' and ' + n + '. So the powers of ' + a + ' never get to 1, and you can\'t divide by ' + a + ' on this clock.'; return; }
    out.innerHTML = 'The powers of ' + a + ' go through ' + cyc.slice(1).concat(cyc[0]).join(', ') + ', a circle of ' + cyc.length + (cyc.length === 1 ? ' step' : ' steps') + '. φ(' + n + ') = ' + ph + (BigInt(cyc.length) === ph ? ' too' : ', and that is ' + ph / BigInt(cyc.length) + ' rounds') + '. So ' + a + '<sup>' + ph + '</sup> leaves 1.' +
        ' To divide by ' + a + ', multiply by ' + powMod(a, ph - 1n, n) + '.';
}
function feTest() {
    let n; try { n = BigInt(document.getElementById('fet').value.trim()); } catch (e) { document.getElementById('fetout').textContent = 'A whole number, please.'; return; }
    const out = document.getElementById('fetout');
    if (n < 3n || n > 10n ** 12n) { out.textContent = 'Use 3 to 10^12.'; return; }
    const bases = [2n, 3n, 5n, 7n, 11n, 13n].filter(b => b < n), fails = bases.filter(b => gcd(b, n) === 1n && !fermatTest(n, b));
    const prime = isPrimeSmall(n), carm = !prime && n < 10n ** 9n && isCarmichael(n);
    out.textContent = n + ' is ' + (prime ? 'a prime' : 'not a prime (' + [...factor(n)].map(([p, e]) => p + (e > 1 ? '^' + e : '')).join(' · ') + ')') + '. ' +
        (fails.length ? fails[0] + '^' + (n - 1n) + ' leaves ' + powMod(fails[0], n - 1n, n) + ' and not 1, so it can\'t be a prime.' : 'a^' + (n - 1n) + ' leaves 1 for every a in ' + bases.filter(b => gcd(b, n) === 1n).join(', ') + (prime ? ', as it must.' : carm ? '. It cheats: this is a Carmichael number.' : '. It cheats for these.'));
}
'''
demo_html = r'''
<div id="demo">
  <label>number <input id="fea" size="4" value="3"/></label>
  <label>hours on the clock <input id="fen" size="4" value="7"/></label>
  <button onClick="feRun()">Go round</button>
  <div id="fefig"></div>
  <p id="feout"></p>
  <label>is it a prime? <input id="fet" size="14" value="91"/></label>
  <button onClick="feTest()">Test</button>
  <p id="fetout"></p>
</div>'''
further = [
 '<li>Theorematum Quorundam ad Numeros Primos Spectantium Demonstratio - Euler (1736), Commentarii Academiae Scientiarum Petropolitanae 8, the first published proof of Fermat\'s little theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2972687">On Composite Numbers P Which Satisfy the Fermat Congruence a^(P-1) ≡ 1 mod P</a> - Carmichael (1912), American Mathematical Monthly, the numbers that fool the Fermat test.</li>',
 '<li>A Computational Introduction to Number Theory and Algebra - Shoup (second edition 2008), chapters 2 and 6, free online.</li>',
]
page('fermat-euler/index.html', "Fermat's Little Theorem and Euler's Theorem", body, 'cores/fermat-euler.js', demo_js, demo_html, 'feRun(); feTest();', further)
