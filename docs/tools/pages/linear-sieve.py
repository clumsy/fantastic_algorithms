import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Which numbers are prime? Write them all down, cross out every second one, then every third one, then every fifth. What is left are the primes. People have been doing it like that for more than two thousand years.</p>
<p>But look at $30$. You cross it out with the twos, with the threes and with the fives, so three times. Once would have been enough.</p>
<p>Can it be done so that every number is crossed out only once? It can. And you also get something for it that is worth much more. Next to every number there is then its smallest divisor. With that you can take any of these numbers apart in no time.</p>
<p>That is useful wherever you have to take apart many numbers, for example in puzzles and contests with whole numbers.</p>
<p>I like it because a single question, "whose job is this?", saves all the double work.</p>

<h3 id="one-owner-per-composite">Once Each</h3>
<p>The rule is that <b>a number is crossed out by its smallest divisor</b>. So $30$ belongs to the $2$, because $30 = 2 \cdot 15$. The $3$ and the $5$ have to leave it alone.</p>
<p>How do you manage that? Go through the numbers from $2$ on. For each one take the primes you already have, multiply, and cross out the result. But stop as soon as one of the primes divides your number:</p>
<table class="steps words">
<thead><tr><th>number</th><th>cross out</th><th>and stop, because</th></tr></thead>
<tbody>
<tr><td>2, prime</td><td>2 · 2 = 4</td><td>2 divides 2</td></tr>
<tr><td>3, prime</td><td>2 · 3 = 6, 3 · 3 = 9</td><td>3 divides 3</td></tr>
<tr><td>4</td><td>2 · 4 = 8</td><td>2 divides 4</td></tr>
<tr><td>5, prime</td><td>2 · 5 = 10, 3 · 5 = 15, 5 · 5 = 25</td><td>5 divides 5</td></tr>
<tr><td>6</td><td>2 · 6 = 12</td><td>2 divides 6</td></tr>
<tr><td>7, prime</td><td>14, 21, 35, 49</td><td>7 divides 7</td></tr>
<tr><td>8</td><td>2 · 8 = 16</td><td>2 divides 8</td></tr>
<tr><td>9</td><td>2 · 9 = 18, 3 · 9 = 27</td><td>3 divides 9</td></tr>
</tbody>
</table>
<p>No number turns up twice. And if you come to a number that hasn't been crossed out, it is prime.</p>
<p>Why do you stop at the $4$? Next would come $3 \cdot 4 = 12$. But the $4$ has a $2$ in it, so $12$ has one as well, and it belongs to the $2$. A little later it comes, as $2 \cdot 6$.</p>
<img src="img/sieve.svg" alt="the numbers 2 to 49 in rows of eight; primes have a thick frame, and all others are coloured by their smallest divisor, blue for 2, orange for 3, green for 5 and purple for 7"/>

<h3 id="taking-numbers-apart">Take Any Number Apart</h3>
<p>Whenever you cross out a number, write down who did it. This small list is the real treasure. How is $84$ made up?</p>
<table class="steps">
<thead><tr><th>number</th><th>crossed out by</th><th>what is left</th></tr></thead>
<tbody>
<tr><td>84</td><td class="result">2</td><td>42</td></tr>
<tr><td>42</td><td class="result">2</td><td>21</td></tr>
<tr><td>21</td><td class="result">3</td><td>7</td></tr>
<tr><td>7</td><td class="result">7, itself</td><td>1</td></tr>
</tbody>
</table>
<p>So $84 = 2 \cdot 2 \cdot 3 \cdot 7$. You only looked it up four times and never had to try anything. Even for a number near a million it is never more than nineteen times.</p>

<h3 id="multiplicative-functions">How Many Divisors?</h3>
<p>While you are crossing out, you can note down more. For example, by how many numbers is each one divisible? $15$ has the divisors $1, 3, 5$ and $15$, so four.</p>
<p>Now comes $2 \cdot 15 = 30$. There is no $2$ in $15$ yet. So every divisor can be taken with a $2$ or without it, and that makes twice as many, eight. For $2 \cdot 6 = 12$ it is a little different, because there is a $2$ in $6$ already. The $6$ can have no $2$ or one, and the $12$ can have none, one or two. So in place of two choices there are three, and $4$ divisors become $6$.</p>
<p>In the same way you can note down the sum of the divisors, or how many smaller numbers have no divisor in common with it. Each time it takes one short sum, because you already know the result for the smaller number. Up to a million, $720{,}720$ has the most divisors. It has $240$ of them.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you need the numbers for:</p>
<ul>
<li><b>You want to take many numbers apart, or need all their divisors.</b> Take this.</li>
<li><b>You only want the primes.</b> Then take the old way. It crosses out more often, but it goes through memory in equal steps, and computers love that. Up to ten million both take about the same time.</li>
<li><b>Only a single large number.</b> Then a list is no use. Whether it is prime, a <a href="../miller-rabin/index.html">quick test</a> tells you, and <a href="../pollard-rho/index.html">another trick</a> finds its divisors.</li>
<li><b>A thousand million numbers or more.</b> Then the list doesn't fit into memory any more. The old way can be done piece by piece.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Stop after crossing out, not before.</b> With the $4$ you still cross out $2 \cdot 4 = 8$, and only then you stop. Otherwise $8$ is never crossed out and looks like a prime.</p>
<p><b>The list needs room.</b> For each number you store one divisor. For a hundred million numbers that is 400 megabytes. The old way gets by with one bit for each.</p>
<p><b>Mind the end of the list.</b> If the product is larger than the last number, stop too.</p>
<p><b>Begin with 2.</b> The $1$ is no prime. If you let it in, everything gets crossed out by it.</p>
<p>David Gries and Jayadev Misra published the method in 1978. The old way is called the sieve of Eratosthenes.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>sieve(n) {
  smallest[2 .. n] <- 0
  primes <- empty list
  for i in 2 .. n {
    if smallest[i] = 0 {   # nobody has crossed it out
      smallest[i] <- i
      add i to primes
    }
    for each p in primes, as long as p * i &lt;= n {
      smallest[p * i] <- p    # cross it out
      if p divides i: stop   # the rest isn't your job
    }
  }
}

take_apart(m) {
  while m > 1 {
    say smallest[m]
    m <- m / smallest[m]
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Cross out all numbers up to a million and see how often each way has to do it. Then type in a number below. It is taken apart by looking it up in the list. Which number do you know that needs the most steps?</p>
'''
demo_js = ESC + r'''

function lsGrowth() {
    growthChart(document.getElementById('lsgrowth'), { sizes: [100000, 1000000, 10000000],
        make: n => n,
        methods: [{ name: 'once each', run: n => linearSieve(n).primes.length, order: n => n },
                  { name: 'the old way', run: n => eratosthenes(n).length, order: n => n * Math.log(Math.log(n)) }],
        same: (a, b) => a === b });
}

let lsT = null;
function lsSieve() {
    const n = Math.max(2, Math.min(5e7, parseInt(document.getElementById('lsn').value, 10) || 1e6));
    let t = performance.now(); lsT = linearSieve(n); lsT.n = n; const tl = performance.now() - t;
    const st = { writes: 0 }; t = performance.now(); eratosthenes(n, st); const te = performance.now() - t;
    document.getElementById('lsinfo').innerHTML = '<p>' + lsT.primes.length.toLocaleString() + ' primes up to ' + n.toLocaleString() + '. The largest is ' + lsT.primes[lsT.primes.length - 1].toLocaleString() + '.</p><table class="trace"><tr><th></th><th>crossed out</th><th>time</th></tr><tr><td>once each</td><td>' + (n - 1 - lsT.primes.length).toLocaleString() + ' times</td><td>' + tl.toFixed(0) + ' ms</td></tr><tr><td>the old way</td><td>' + st.writes.toLocaleString() + ' times</td><td>' + te.toFixed(0) + ' ms</td></tr></table>';
    lsFactor();
}
function lsFactor() {
    const m = parseInt(document.getElementById('lsm').value, 10), out = document.getElementById('lsout');
    if (!lsT || !(m >= 2 && m <= lsT.n)) { out.innerHTML = '<p>Type in a number from 2 to ' + (lsT ? lsT.n.toLocaleString() : 'the last one') + '.</p>'; return; }
    const f = factorize(m, lsT.spf), g = []; f.forEach(p => { const l = g[g.length - 1]; if (l && l[0] === p) l[1]++; else g.push([p, 1]); });
    out.innerHTML = '<p>' + m.toLocaleString() + ' = ' + g.map(([p, e]) => p + (e > 1 ? '<sup>' + e + '</sup>' : '')).join(' × ') + (f.length === 1 ? '. It is prime.' : '. For that we looked it up ' + f.length + ' times.') + '</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>up to <input type="number" id="lsn" value="1000000" min="2" max="50000000" style="width: 9em;" /></label>
  <button onClick="lsSieve()">Cross out</button>
  <div id="lsinfo"></div>
  <label>take apart <input type="number" id="lsm" value="84" style="width: 9em;" oninput="lsFactor()" /></label>
  <div id="lsout"></div>
  <p>Here both find all primes up to $n$. The new way crosses out less often, and yet the old one is about as quick. But only the new one leaves the list behind.</p>
  <div id="lsgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/359657.359660">A Linear Sieve Algorithm for Finding Prime Numbers</a> - Gries and Misra (1978).</li>',
 '<li><a rel="external" href="https://cp-algorithms.com/algebra/prime-sieve-linear.html">Linear sieve</a> - cp-algorithms.</li>',
 '<li><a href="../pollard-rho/index.html">Pollard\'s Rho</a> - factoring numbers far too large for a table.</li>',
]
page('linear-sieve/index.html', 'Linear Sieve', body, 'cores/linear-sieve.js', demo_js, demo_html, 'lsSieve(); lsGrowth();', further)
