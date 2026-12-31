import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In London there are two people with exactly the same number of hairs on their heads. How can one know that without counting? Nobody has more than a few hundred thousand hairs, and London has nine million people. There
are not enough numbers for everyone to have their own.</p>
<p>That is the whole principle. If there are more pigeons than holes, two must share one. It sounds too simple to be useful. But it tells you that no program can make every file smaller, that a random walk must run in a circle, and
how long the numbers for your orders have to be.</p>
<p>Peter Dirichlet used it in 1834 and called it the drawer principle.</p>
<p>I like it because you only count, and the count points straight at the answer.</p>

<h3 id="a-guaranteed-repeat">Six Numbers</h3>
<p>Write down any six numbers, for example $4, 9, 1, 7, 5, 3$. I claim that some of them in a row add up to a multiple of $6$. I haven't even looked at yours.</p>
<p>Add them up from the left, and always take what is left over when you divide by $6$:</p>
<table class="steps">
<thead><tr><th>added</th><th>total</th><th>left over</th></tr></thead>
<tbody>
<tr><td></td><td>0</td><td>0</td></tr>
<tr><td>4</td><td>4</td><td>4</td></tr>
<tr><td>9</td><td>13</td><td>1</td></tr>
<tr><td>1</td><td>14</td><td class="result">2</td></tr>
<tr><td>7</td><td>21</td><td>3</td></tr>
<tr><td>5</td><td>26</td><td class="result">2</td></tr>
<tr><td>3</td><td>29</td><td>5</td></tr>
</tbody>
</table>
<p>There are seven totals, but only six different things can be left over. So two totals must leave the same. Here it is the $2$, after the $1$ and after the $5$. What you added in between is $7 + 5 = 12$, a multiple of $6$.</p>
<p><b>It works for every list.</b> With $n$ numbers there are $n + 1$ totals and only $n$ different remainders. And you find the place in one pass, if you write down where you have seen each remainder first. This is the same trick as in
<a href="../prefix-sums/index.html">Prefix Sums and Difference Arrays</a>.</p>

<h3 id="what-it-proves">What You Can Prove with It</h3>
<p><b>No program can make every file smaller.</b> There are $8$ files with three bits. But only $7$ files are shorter, namely $4$ with two bits, $2$ with one bit and the empty one. So two of the eight would become the same small file, and you
couldn't get both back. Every program that makes some files shorter makes others longer.</p>
<p><b>Every walk ends in a circle.</b> Take a rule that turns each number below $1{,}000$ into another one, and use it again and again. After $1{,}000$ steps at the latest you are at a number where you have been before. From then on everything
repeats. <a href="../cycle-detection/index.html">Floyd's and Brent's Cycle Detection</a> finds the circle.</p>

<h3 id="the-birthday-paradox">Twenty-Three People</h3>
<p>For two people to have the same birthday for certain, you need $366$ of them, or $367$ because of leap years. How many do you need so that it is only likely?</p>
<table class="steps">
<thead><tr><th>people</th><th>pairs</th><th>same birthday</th></tr></thead>
<tbody>
<tr><td>10</td><td>45</td><td>12 %</td></tr>
<tr><td>23</td><td>253</td><td class="result">51 %</td></tr>
<tr><td>40</td><td>780</td><td>89 %</td></tr>
<tr><td>57</td><td>1,596</td><td>99 %</td></tr>
</tbody>
</table>
<p>With $23$ people it is already more likely than not. Most people guess far more.</p>
<p><b>Count the pairs and not the people.</b> Each of the $23$ has $22$ others, and that makes $253$ pairs. Each pair has a chance of one in $365$. With so many chances one of them comes true. Twice as many people make four times as many pairs.</p>
<p><b>In general</b> with $n$ places it becomes likely after about $1.18 \sqrt{n}$ things. The chance that $k$ things are all in different places is about $e^{-k(k-1)/2n}$.</p>

<h3 id="how-long-must-a-number-be">How Long Must a Number Be?</h3>
<p>You give every order a random number, and two orders must never get the same. How many digits do you need?</p>
<table class="steps">
<thead><tr><th>bits</th><th>different numbers</th><th>trouble after</th></tr></thead>
<tbody>
<tr><td>32</td><td>4 billion</td><td>77,000</td></tr>
<tr><td>64</td><td>18 quintillion</td><td>5 billion</td></tr>
<tr><td>128</td><td>a 39-digit number</td><td class="result">never</td></tr>
</tbody>
</table>
<p>With $32$ bits you have four billion numbers, and still two orders are likely to clash after $77{,}000$. <b>Only half of the bits count.</b> So take twice as many as you would think.</p>
<p><b>For cryptography this is an attack.</b> A <a href="../sha-256/index.html">SHA-256</a> has $256$ bits. To find two texts with the same one, you don't need $2^{256}$ tries but only $2^{128}$. That is why it was made so long.</p>

<h3 id="finding-a-collision">Finding Two That Clash</h3>
<p>Take a hash with $32$ bits and look for two inputs with the same one. Try $0, 1, 2$ and so on, and write down each hash in a table. As soon as one is in it already, you are done. In the tests that took about $70{,}000$ tries on average.</p>
<p><b>And without the table?</b> Take the hash of the hash, and of that again. This walk must end in a circle. Where the circle begins, two different numbers lead to the same one. You need hardly any memory for that. <a
href="../pollard-rho/index.html">Pollard's Rho</a> takes large numbers apart like this.</p>

<h3 id="what-it-does-not-say">What It Doesn't Say</h3>
<p><b>It doesn't say who shares.</b> You know that two people in London have the same number of hairs, but not which ones. To find them you still have to count, or write a table.</p>
<p><b>It doesn't say that every place is used.</b> A hundred pigeons can all sit in one hole.</p>
<p><b>Birthdays aren't random.</b> More children are born in September than in February. That makes a clash even more likely. If your random numbers are bad, they clash sooner than the table says.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># some numbers in a row that add up to a multiple of n
multiple(a) {
  seen <- {0: 0}
  total <- 0
  for i in 0 .. n - 1 {
    total <- (total + a[i]) mod n
    if total is in seen: return a[seen[total] .. i]
    seen[total] <- i + 1
  }
  # you never get here: n + 1 totals, n remainders
}

# two inputs with the same hash
clash(hash) {
  seen <- {}
  for x in 0, 1, 2, ... {
    if hash(x) is in seen: return seen[hash(x)], x
    seen[hash(x)] <- x
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Try six numbers of your own, or as many as you like. Then change the number of people, and look for two inputs with the same hash.</p>
'''
demo_js = ESC + r'''

function phRun() {
    const a = document.getElementById('pha').value.split(/[\s,]+/).filter(Boolean).map(Number), out = document.getElementById('phout');
    if (!a.length || a.some(v => !Number.isInteger(v))) { out.textContent = 'Whole numbers only.'; return; }
    const n = a.length, [l, r] = divisibleRun(a), P = [0]; a.forEach(x => P.push(P[P.length - 1] + x));
    out.textContent = 'There are ' + (n + 1) + ' totals and only ' + n + ' remainders. The totals ' + P[l] + ' and ' + P[r] + ' both leave ' + (((P[l] % n) + n) % n) +
        ', so a[' + l + '..' + r + ') = ' + a.slice(l, r).join(' + ') + ' = ' + (P[r] - P[l]) + ', a multiple of ' + n + '.';
}
function phBirthday() {
    const n = Math.floor(+document.getElementById('phn').value), k = Math.floor(+document.getElementById('phk').value), out = document.getElementById('phbout');
    if (!(n >= 1) || !(k >= 1) || n > 1e7) { out.textContent = 'Whole numbers, please, and at most 10,000,000 places.'; return; }
    out.textContent = 'With ' + n.toLocaleString('en-US') + ' places and ' + k + ' things two share a place in ' + (100 * collisionProbability(k, n)).toFixed(1) + '% of the cases. It gets more likely than not at ' + birthdayThreshold(n) +
        ' draws, and the first repeat is expected at draw ' + expectedFirstCollision(n).toFixed(2) + ' (√(πn/2) = ' + Math.sqrt(Math.PI * n / 2).toFixed(2) + ').';
}
let phSeed = 0;
function phCollide() {
    const b = Math.floor(+document.getElementById('phbits').value), out = document.getElementById('phcout');
    if (!(b >= 1 && b <= 28)) { out.textContent = 'Use 1 to 28 bits.'; return; }
    const runs = [];
    for (let t = 0; t < 20; t++) runs.push(findCollision(b, phSeed++));
    const c = runs[0], mean = runs.reduce((s, r) => s + r.draws, 0) / runs.length, mask = (2 ** b - 1);
    out.textContent = 'The inputs ' + c.a + ' and ' + c.b + ' have the same hash, ' + c.hash.toString(16).padStart(Math.ceil(b / 4), '0') + ', found after ' + c.draws + ' tries. In 20 searches it took ' + Math.round(mean).toLocaleString('en-US') + ' tries on average, and the formula says ' +
        Math.round(Math.sqrt(Math.PI * (mask + 1) / 2)).toLocaleString('en-US') + ' predicted and ' + (mask + 2).toLocaleString('en-US') + ' that pigeonhole guarantees.';
}
'''
demo_html = r'''
<div id="demo">
  <label>numbers <input id="pha" size="30" value="4 9 1 7 5 3"/></label>
  <button onClick="phRun()">Which ones?</button>
  <p id="phout"></p>
  <label>places (days) <input id="phn" size="8" value="365"/></label>
  <label>things (people) <input id="phk" size="4" value="23"/></label>
  <button onClick="phBirthday()">How likely?</button>
  <p id="phbout"></p>
  <label>bits of the hash <input id="phbits" size="3" value="24"/></label>
  <button onClick="phCollide()">Find two that clash</button>
  <p id="phcout"></p>
</div>'''
further = [
 '<li>Über Aufteilungs- und Besetzungswahrscheinlichkeiten - von Mises (1939), Revue de la Faculté des Sciences de l\'Université d\'Istanbul 4, pages 145-163, the birthday problem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01933667">A Monte Carlo Method for Factorization</a> - Pollard (1975), the rho method and its square-root running time.</li>',
 '<li>Proofs from THE BOOK - Aigner and Ziegler (sixth edition 2018), chapter "Pigeon-hole and double counting".</li>',
]
page('pigeonhole/index.html', 'Pigeonhole Principle and the Birthday Paradox', body, 'cores/pigeonhole.js', demo_js, demo_html, 'phRun(); phBirthday(); phCollide();', further)
