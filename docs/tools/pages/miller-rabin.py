import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Your computer needs a prime number with three hundred digits, because it wants to make a key. It draws one at random. But is it prime?</p>
<p>For small numbers you try all divisors. Is $91$ divisible by $2$, by $3$, by $5$, by $7$? Yes, by $7$. With three hundred digits that is hopeless. All computers on earth together wouldn't get anywhere before the sun burns out.</p>
<p>So don't look for a divisor. <em>Question</em> the number. There are things that every prime gets right. If the number gives one wrong answer, it is exposed. If it gets twenty of them right, you can believe it.</p>
<p>It takes a few milliseconds. Whenever a key is made on your phone, this test has been running.</p>
<p>I like it because you end up knowing that a number has divisors, without having seen a single one.</p>

<h3 id="the-first-question">The First Question</h3>
<p>Take a <a href="../modular-inverse/index.html">clock</a> with as many hours as the number you want to test. For $7$ it has seven hours. Begin with $2$ and keep doubling, until you have multiplied six twos, one less than there are hours. That gives $2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 \cdot 2 = 64$, and on the clock with seven hours that is $1$.</p>
<p>Do the same with a few others:</p>
<table class="steps">
<thead><tr><th>number</th><th>twos</th><th>product</th><th>on the clock</th></tr></thead>
<tbody>
<tr><td>5</td><td>4</td><td>16</td><td class="result">1</td></tr>
<tr><td>7</td><td>6</td><td>64</td><td class="result">1</td></tr>
<tr><td>9</td><td>8</td><td>256</td><td>4</td></tr>
<tr><td>11</td><td>10</td><td>1,024</td><td class="result">1</td></tr>
<tr><td>13</td><td>12</td><td>4,096</td><td class="result">1</td></tr>
<tr><td>15</td><td>14</td><td>16,384</td><td>4</td></tr>
</tbody>
</table>
<p>For the primes it is always $1$. That is no accident, and <a href="../fermat-euler/index.html">Fermat</a> knew it in 1640. So $9$ and $15$ are exposed. They can't be prime, and nobody had to look for a divisor.</p>
<p>And large numbers? You don't need three hundred digits' worth of twos one by one. You <a href="../binary-exponentiation/index.html">square again and again</a>, and after about a thousand steps you are there.</p>

<h3 id="square-roots-of-one">The Second Question</h3>
<p>Some numbers slip through. $561$ is $3 \cdot 11 \cdot 17$, and still it answers the first question with $1$. It does so not only for $2$, but for almost every number you begin with. So you need a harder question.</p>
<p>Here it is. <b>Which hours give $1$ when you square them?</b> On a clock with $7$ hours these are $1$ and $6$. That is always so with primes, the first hour and the last, and no others. On a clock with $15$ hours there are more. $4 \cdot 4 = 16$ is $1$ too, although $4$ is neither the first nor the last. A prime would never allow that.</p>
<p>So on the way to the $1$, watch where you come from. For $561$ you need $560$ twos, and $560$ is $35$ doubled four times. Begin with $35$ twos, which is $263$ on this clock, and square four times:</p>
<img src="img/witness.svg" alt="five boxes joined by arrows marked square: 263, 166, 67, 1 and 1; the first 1 is red, because 67 before it is neither 1 nor 560"/>
<p>From $67$ you come to $1$. But $67$ is neither $1$ nor $560$. So $561$ has given itself away.</p>

<h3 id="how-many-liars">How Sure Are You?</h3>
<p>You don't have to begin with $2$. You can take $3$, or $1{,}000$, or any other number, and each one is a new question. Some of them are answered correctly even by numbers that aren't prime. But never many. It has been proved that <b>at least three of four questions expose the number.</b></p>
<p>So ask twenty random questions. A number that isn't prime gets through all of them with a chance of less than one in a million million. It is more likely that your computer makes a mistake because of a cosmic ray.</p>
<p>And for numbers with up to $24$ digits it has even been checked that thirteen fixed questions are enough. Begin with $2, 3, 5, 7$ and so on up to $41$, and the answer is certain.</p>

<h3 id="making-a-key">Making a Key</h3>
<p>How do you find a prime with three hundred digits? You draw a number at random and ask. If it fails, you draw another one. Doesn't that take for ever?</p>
<p>No. Among numbers of that size about one in $700$ is prime. If you leave out the even ones, it is one in $350$. Most of the others fail at the first question. So after a few hundred tries you have one, and that takes about a second.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you want to know:</p>
<ul>
<li><b>One large number, prime or not.</b> Take this.</li>
<li><b>A small number.</b> Up to a million or so, just try the divisors up to its square root.</li>
<li><b>All primes up to ten million.</b> Don't ask each one. Use <a href="../linear-sieve/index.html">a sieve</a>.</li>
<li><b>You want the divisors.</b> This test doesn't tell you. See <a href="../pollard-rho/index.html">Pollard's rho</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Your numbers get too large in between.</b> If the number has $19$ digits, its square has $38$. That doesn't fit into $64$ bits, and you get nonsense without a warning.</p>
<p><b>Ask at random if somebody else has chosen the number.</b> If they know your questions, they can build a number that answers just these. It has been done to real programs.</p>
<p><b>"Not prime" is certain, "prime" is not.</b> The number has been caught, or it has not been caught <em>yet</em>. With twenty questions the difference doesn't matter in practice.</p>
<p><b>Even numbers and very small ones.</b> Treat them separately at the beginning.</p>
<p>In books a question that exposes the number is a witness, and one that doesn't is a liar. Numbers like $561$ are Carmichael numbers. Gary Miller found the second question in 1976, and in 1980 Michael Rabin showed that you can ask at random.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>exposed(a, n) {          # a question to the number n
  half n - 1 until it is odd: d, and s times halved
  x <- a^d on the clock with n hours
  if x is 1 or n - 1: return no
  repeat s - 1 times {
    x <- x * x on the clock
    if x = n - 1: return no
    if x = 1: return yes      # but from elsewhere
  }
  return yes                  # it never was right
}

probably_prime(n) {
  if n is small or even: look it up
  ask 20 random questions a from 2 to n - 2
  return yes if none has exposed it
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Put in a number and see how it answers. A question that exposes it is marked. Try $561$, then a prime near it such as $563$. The second button has a number that gets the first thirteen questions right and is caught only by a random one. Below that you can count how many questions a small number would survive.</p>
'''
demo_js = ESC + r'''

function mrRun() {
    const out = document.getElementById('mrout');
    let n;
    try { n = BigInt(document.getElementById('mrn').value.trim()); } catch (e) { out.innerHTML = '<p>Enter a whole number.</p>'; return; }
    if (n < 5n || n % 2n === 0n) { out.innerHTML = '<p>' + n + ' is ' + (isProbablePrime(n) ? 'prime' : 'not prime') + '. For the questions you need an odd number from 5 on.</p>'; return; }
    const t = performance.now(), prime = isProbablePrime(n, 8), ms = performance.now() - t;
    let d = n - 1n, s = 0; while ((d & 1n) === 0n) { d >>= 1n; s++; }
    const rows = SMALL_PRIMES.filter(a => a < n - 1n).slice(0, 6).map(a => {
        const tr = [], w = isWitness(a, n, tr), short = x => { const v = x === n - 1n ? '−1' : String(x); return v.length > 14 ? v.slice(0, 6) + '…' + v.slice(-6) : v; };
        return '<tr><td>' + a + '</td><td style="font-family: monospace;">' + tr.map(short).join(' → ') + '</td><td>' + (w ? '<b style="color: red;">exposed</b>' : 'right') + '</td></tr>';
    }).join('');
    out.innerHTML = '<p>This number is <b>' + (prime ? 'prime' : 'not prime') + '</b>. It took ' + ms.toFixed(1) + ' ms to ask up to 21 questions. The last hour is written as −1.</p><table class="trace"><tr><th>begin with</th><th>' + (String(d).length > 12 ? String(d).slice(0, 6) + '…' : d) + ' of them, then squared up to ' + s + (s === 1 ? ' time' : ' times') + '</th><th></th></tr>' + rows + '</table>';
}
function mrLiars() {
    const n = BigInt(document.getElementById('mrl').value || 0), out = document.getElementById('mrlout');
    if (n < 9n || n > 200000n || n % 2n === 0n || isProbablePrime(n)) { out.textContent = 'Take an odd number from 9 to 200,000 that isn\'t prime.'; return; }
    const f = liarFraction(n);
    out.textContent = 'Of ' + (n - 3n) + ' possible questions, ' + n + ' gets ' + Math.round(f * Number(n - 3n)) + ' right. That is ' + (100 * f).toFixed(2) + '%, and more than 25% is impossible.';
}
'''
demo_html = r'''
<div id="demo">
  <label>number <input type="text" id="mrn" value="561" size="40" oninput="mrRun()" /></label>
  <button onClick="document.getElementById('mrn').value = (2n ** 127n - 1n).toString(); mrRun()">2^127 − 1</button>
  <button onClick="document.getElementById('mrn').value = '3317044064679887385961981'; mrRun()">Gets thirteen right</button>
  <div id="mrout"></div>
  <label>count for <input type="number" id="mrl" value="1891" style="width: 7em;" oninput="mrLiars()" /></label>
  <p id="mrlout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/S0022-0000(76)80043-8">Riemann\'s Hypothesis and Tests for Primality</a> - Miller (1976), the deterministic test under the generalised Riemann hypothesis.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0022-314X(80)90084-0">Probabilistic Algorithm for Testing Primality</a> - Rabin (1980), the randomised test and the bound on liars.</li>',
 '<li><a rel="external" href="https://doi.org/10.1090/mcom/3134">Strong Pseudoprimes to Twelve Prime Bases</a> - Sorenson and Webster (2016), the deterministic range for small prime bases.</li>',
 '<li><a href="../pollard-rho/index.html">Pollard\'s Rho</a> - once a number is known to be composite, finding a factor.</li>',
]
page('miller-rabin/index.html', 'Miller-Rabin Primality Test', body, 'cores/miller-rabin.js', demo_js, demo_html, 'mrRun(); mrLiars();', further)
