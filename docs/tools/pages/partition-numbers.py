import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In how many ways can you split $4$ stones into piles? In five: $4$, $3 + 1$, $2 + 2$,
$2 + 1 + 1$ and $1 + 1 + 1 + 1$. Only the sizes of the piles matter, not their order.</p>
<p>For $7$ stones there are $15$ ways, and you could still list them. For $100$ stones there are
$190{,}569{,}292$. Nobody could list those, but about a thousand additions give you the
number.</p>
<p>These are the partition numbers. They turn up when you count things that are the same up to
their order, such as stacks of equal coins or the ways to share out energy in physics.
Leonhard Euler found the short way to compute them around 1750.</p>
<p>I like it because you begin with a long list of things to add and subtract, and then nearly
all of it cancels.</p>

<h3 id="seven-stones">Seven Stones</h3>
<p>Suppose you know the answers for fewer stones already:</p>
<table class="steps">
<thead><tr><th>stones</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th></tr></thead>
<tbody>
<tr><td>ways</td><td>1</td><td>1</td><td>2</td><td>3</td><td>5</td><td>7</td><td>11</td></tr>
</tbody>
</table>
<p>No stones can be split in one way, with no piles at all. Now find the number for $7$.</p>
<p><b>Take one pile away.</b> How many ways have a pile of $1$? Take that pile away, and $6$
stones are left, split in any way you like. So there are $11$. How many have a pile of $2$?
Then $5$ stones are left, so there are $7$.</p>
<p>That makes $18$, which is too many. The split $4 + 2 + 1$ has a pile of $1$ and a pile of $2$,
so it was counted twice. You have to subtract the ways that have both. Take both piles away,
and $4$ stones are left, so there are $5$ such ways.</p>
<p><b>Two that cancel.</b> But the ways with a pile of $3$ are still missing. Take that pile
away, and $4$ stones are left again. So you add $5$, and you have just subtracted $5$. You can
forget both.</p>
<p>Go on like this. For one pile you add, for two piles of different sizes you subtract, for
three you add again. This is <a href="../inclusion-exclusion/index.html">Inclusion-Exclusion</a>,
and it makes sure that every split is counted once in the end. Sort the piles by how many stones
you take away:</p>
<table class="steps">
<thead><tr><th>taken</th><th>add</th><th>subtract</th><th>result</th></tr></thead>
<tbody>
<tr><td>1</td><td>1</td><td></td><td class="result">+11</td></tr>
<tr><td>2</td><td>2</td><td></td><td class="result">+7</td></tr>
<tr><td>3</td><td>3</td><td>2+1</td><td>0</td></tr>
<tr><td>4</td><td>4</td><td>3+1</td><td>0</td></tr>
<tr><td>5</td><td>5</td><td>4+1, 3+2</td><td class="result">−2</td></tr>
<tr><td>6</td><td>6, 3+2+1</td><td>5+1, 4+2</td><td>0</td></tr>
<tr><td>7</td><td>7, 4+2+1</td><td>6+1, 5+2, 4+3</td><td class="result">−1</td></tr>
</tbody>
</table>
<p>In the row for $5$ there is one more to subtract than to add. Two stones are left there, and
they can be split in $2$ ways, so the result is $-2$. In the end
$$11 + 7 - 2 - 1 = 15.$$</p>

<h3 id="why-it-cancels">Why It Cancels</h3>
<p>In each row of the table, nearly every entry to add has a partner to subtract. You find the
partner by moving a few stones. Draw the piles as rows, the longest on top:</p>
<img src="img/pairs.svg" alt="the five ways to take 7 stones in piles of different sizes, drawn as rows of stones: 7 is paired with 6 + 1 and 5 + 2 with 4 + 2 + 1, by moving the red stone; 4 + 3 has no partner" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Take $4 + 2 + 1$. Lift the last row, which is a single stone, and put it at the end of the first
row. You get $5 + 2$. To go back, take the stone from the end of the first row and make it the
last row again. The two differ by one row. So one of them is added, the other is subtracted, and
they cancel.</p>
<p>Sometimes more than one stone has to move. Look at the end of the first row, and go down for as
long as each row is exactly one stone shorter than the one above. These stones form a slope.</p>
<ul>
<li>If the last row isn't longer than the slope, lift it and put one stone at the end of each of
the first rows. So $5 + 4 + 2$ becomes $6 + 5$.</li>
<li>Otherwise take the slope away and make it the new last row. So $6 + 5$ becomes $5 + 4 + 2$ again.</li>
</ul>
<p>Fabian Franklin found this proof in 1881.</p>
<p><b>Who has no partner?</b> In $4 + 3$ the slope has two stones and the last row has three. Take
the slope away, and you have $3 + 2$ and a new row of $2$. Now two rows are equal, and that isn't
allowed. In $3 + 2$ you would lift the last row, but then only one row is left for its two stones.
This only goes wrong when the slope runs all the way down into the last row, and when
that row is as long as the slope or one longer.</p>

<h3 id="the-rule">The Rule</h3>
<p>So only a few shapes are left, two for every number of rows:</p>
<table class="steps">
<thead><tr><th>rows</th><th>shapes</th><th>stones</th><th></th></tr></thead>
<tbody>
<tr><td>1</td><td>1 and 2</td><td class="result">1, 2</td><td>add</td></tr>
<tr><td>2</td><td>2+3 and 3+4</td><td class="result">5, 7</td><td>subtract</td></tr>
<tr><td>3</td><td>3+4+5 and 4+5+6</td><td class="result">12, 15</td><td>add</td></tr>
</tbody>
</table>
<p>Write $p(n)$ for the number of ways to split $n$ stones. Then
$$\begin{aligned}
p(n) = {} &amp; p(n - 1) + p(n - 2) \\
&amp; - p(n - 5) - p(n - 7) \\
&amp; + p(n - 12) + p(n - 15) \\
&amp; - \dots
\end{aligned}$$
and you stop when there are no stones left to take. For $8$ stones this is
$15 + 11 - 3 - 1 = 22$.</p>
<p>With $k$ rows the shapes have $k(3k - 1)/2$ and $k(3k + 1)/2$ stones. The first of these,
$1, 5, 12, 22, \dots$, are called pentagonal numbers, because so many dots make a pentagon.</p>
<p><b>What it costs.</b> For $100$ stones you add only $16$ numbers. The whole table up to $100$ takes
$1{,}004$ additions. The method for counting change, from
<a href="../dynamic-programming/index.html">Dynamic Programming</a>, needs $5{,}050$. Up to $200{,}000$
stones it is $97$ million against $20$ billion. In general there are about $1.6\sqrt{n}$ numbers to
add for $p(n)$, so a table up to $N$ takes $O(N\sqrt{N})$ additions.</p>

<h3 id="the-pentagonal-number-theorem">The Pentagonal Number Theorem</h3>
<p>Books write the same thing with products. Multiply out
$$(1 - x)(1 - x^2)(1 - x^3) \cdots$$
From each factor you take either the $1$ or the power of $x$. So you choose piles of different
sizes, with a minus for each. The $x^3$ comes from the pile $3$ and from the piles $2$ and $1$, once
with a minus and once with a plus, and it is gone. What stays is
$$1 - x - x^2 + x^5 + x^7 - x^{12} - \dots$$
The exponents are the stones in our table:</p>
<img src="img/pentagonal.svg" alt="the coefficients of the infinite product up to x to the 40: plus one at 0, 5, 7, 22, 26, minus one at 1, 2, 12, 15, 35, 40, zero elsewhere" style="display: block; width: 90%; margin: 2em auto;"/>
<p>The partition numbers belong to the inverse of this product:
$$\sum_n p(n) x^n = \prod_{k \ge 1} \frac{1}{1 - x^k}.$$
Each factor on the right is $1 + x^k + x^{2k} + \dots$, which means no pile of size $k$, or one, or two,
and so on. Multiply the two series, and you get $1$. So for every $n \ge 1$ the terms with $x^n$ add up
to $0$, and that is the rule from above.</p>

<h3 id="how-large-they-get">How Large They Get</h3>
<p>$p(1000)$ has $32$ digits, so the demo uses BigInt. G. H. Hardy and Srinivasa Ramanujan found an
estimate in 1918:
$$p(n) \approx \frac{e^{\pi\sqrt{2n/3}}}{4n\sqrt{3}}.$$
For $100$ stones it is $4.6\%$ too high, and for $1{,}000$ stones $1.4\%$.</p>
<p>If you only need the remainder for some modulus, compute the whole table with remainders. There are
only additions and subtractions, so nothing can go wrong. Ramanujan looked at such remainders too. Start
at $4$ stones and go up in steps of five: $5$, $30$, $135$, $490$, $1575$. All of them are multiples of $5$,
and it goes on like this for ever.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>partitions(N) {
  p[0] <- 1
  for n = 1 .. N {
    p[n] <- 0
    for k = 1, 2, ... {
      g <- k * (3 * k - 1) / 2
      if g > n: break
      s <- +1 if k odd else -1
      p[n] += s * p[n - g]
      # the second shape has k stones more
      if g + k <= n: p[n] += s * p[n - g - k]
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a number of stones. You see in how many ways they can be split, which earlier numbers
were added and subtracted for it, and how good the estimate is. For up to $12$ stones all the
ways are listed.</p>
'''
demo_js = ESC + r'''

function pnRun() {
    const out = document.getElementById('pnout'), n = Math.floor(+document.getElementById('pnn').value);
    if (!(n >= 0) || n > 20000) { out.textContent = 'Between 0 and 20,000 stones, please.'; return; }
    const t0 = performance.now(), p = partitions(n), ms = performance.now() - t0, v = p[n];
    const terms = [];
    for (let k = 1; k * (3 * k - 1) / 2 <= n; k++) {
        const sign = k % 2 ? '+' : '−';
        for (const g of [k * (3 * k - 1) / 2, k * (3 * k + 1) / 2]) if (g <= n) terms.push(sign + ' p(' + (n - g) + ')');
    }
    const est = n ? hardyRamanujan(n) : 1, digits = v.toString();
    let html = '<p>p(' + n + ') = ' + (digits.length > 80 ? digits.slice(0, 40) + '…' + digits.slice(-20) + ' (' + digits.length + ' digits)' : BigInt(digits).toLocaleString('en-US')) +
        ', computed with the whole table in ' + ms.toFixed(1) + ' ms.</p>';
    if (n) html += '<p>Hardy-Ramanujan estimate: ' + (est < 1e21 ? Math.round(est).toLocaleString('en-US') : est.toPrecision(6)) + ', ' + ((est / Number(v) - 1) * 100).toFixed(2) + '% too high.</p>';
    if (n) html += '<p>' + terms.length + (terms.length > 1 ? ' numbers' : ' number') + ' to add: p(' + n + ') = ' + (terms.length > 24 ? terms.slice(0, 12).join(' ') + ' … ' + terms.slice(-4).join(' ') : terms.join(' ')).replace(/^\+ /, '') + '.</p>';
    if (n <= 12) {                               // list them, largest part first
        const list = [], go = (left, max, parts) => { if (!left) { list.push(parts.join(' + ') || '0'); return; } for (let k = Math.min(left, max); k >= 1; k--) go(left - k, k, [...parts, k]); };
        go(n, n, []);
        html += '<p>' + list.join(', ') + '.</p>';
    }
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <label>stones <input id="pnn" size="6" value="7"/></label>
  <button onClick="pnRun()">Count</button>
  <button onClick="document.getElementById('pnn').value = 100; pnRun()">100 stones</button>
  <div id="pnout"></div>
</div>'''
further = [
 '<li>De partitione numerorum - Euler (1753), Novi Commentarii academiae scientiarum Petropolitanae 3, with the pentagonal number theorem.</li>',
 '<li>Sur le développement du produit infini (1 − x)(1 − x²)(1 − x³)… - Franklin (1881), Comptes Rendus 92, the bijective proof.</li>',
 '<li><a rel="external" href="https://doi.org/10.1112/plms/s2-17.1.75">Asymptotic Formulae in Combinatory Analysis</a> - Hardy and Ramanujan (1918).</li>',
]
page('partition-numbers/index.html', 'Partition Numbers by the Pentagonal Theorem', body, 'cores/partition-numbers.js', demo_js, demo_html, 'pnRun();', further)
