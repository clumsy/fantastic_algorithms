import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A coffee and a cake cost $7$. Two coffees and a cake cost $10$. What does a coffee cost?</p>
<p>You see it without a pencil. The second bill has one coffee more, and it is $3$ higher. So a coffee costs $3$, and the cake $4$.</p>
<p>You have just taken one line away from another. That is the whole method. With three receipts you do it three times, and with a thousand unknowns a computer does it a thousand times, always in the same order.</p>
<p>It is needed everywhere. Which currents flow in a circuit? Which line fits my measurements best? How do you mix three metals to get a certain alloy?</p>
<p>I like it because a computer does exactly what you would do by hand. It is only more patient.</p>

<h3 id="eliminating-columns">Three Receipts</h3>
<p>Ann, Bob and Cleo were in the same café. They know what they had and what they paid. Write one line for each, and take lines away from each other until only one thing is left:</p>
<table class="steps">
<thead><tr><th></th><th>coffee</th><th>cake</th><th>juice</th><th>price</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>1</td><td>1</td><td>1</td><td>9</td></tr>
<tr><td>Bob</td><td>2</td><td>1</td><td>0</td><td>10</td></tr>
<tr><td>Cleo</td><td>1</td><td>3</td><td>2</td><td>19</td></tr>
<tr><td>Bob − 2 · Ann</td><td>0</td><td>−1</td><td>−2</td><td>−8</td></tr>
<tr><td>Cleo − Ann</td><td>0</td><td>2</td><td>1</td><td>10</td></tr>
<tr><td>new Cleo + 2 · new Bob</td><td>0</td><td>0</td><td>−3</td><td>−6</td></tr>
</tbody>
</table>
<p>First the coffee had to go. Ann's line has one, so take it away from Bob twice and from Cleo once. After that, only Ann's line has a coffee in it.</p>
<p>Then the cake. Bob's new line has $-1$ and Cleo's has $2$, so add Bob's twice. Now the last line has only juice, and three juices cost $6$. So one costs $2$.</p>
<p>The rest is easy. One cake and two juices cost $8$, so the cake costs $4$. And Ann paid $9$, so her coffee costs $3$.</p>
<p>You can also go on taking away lines until every line has only one thing in it. Then you don't have to calculate back at the end. In this picture each column is cleared above and below:</p>
<img src="img/steps.svg" alt="four small tables: the three receipts; after the coffee is cleared from the lines of Bob and Cleo; after the cake is cleared from the other two lines; and after the juice is cleared, when the lines say coffee 3, cake 4 and juice 2"/>

<h3 id="pivoting-and-rank">Too Little or Too Much</h3>
<p>Not every pile of receipts has an answer. Take the first one again, a coffee and a cake for $7$. Dan had two coffees and two cakes and paid $14$. Take Ann's line away twice, and you get $0 = 0$. <b>Dan's receipt says nothing new.</b> The coffee could cost $3$, or $2$, or anything up to $7$. There are infinitely many answers.</p>
<p>If Dan had paid $15$, you would get $0 = 1$. That is never true. So the receipts contradict each other, and there is no answer at all.</p>
<p>The number of lines that say something new is what counts. If there are as many as there are unknowns, there is exactly one answer.</p>

<h3 id="small-numbers">Beware of Small Numbers</h3>
<p>A computer rounds. Imagine a calculator that keeps only three digits, and two lines:</p>
<p>$$0.0001\,x + y = 1, \qquad x + y = 2$$</p>
<p>To get rid of $x$ in the second, you take the first away $10{,}000$ times. That leaves $-9999\,y = -9998$. With three digits this becomes $y = 1$, and then the first line says $x = 0$. But the true $x$ is almost $1$.</p>
<p>Now swap the lines first. Take $x + y = 2$ away $0.0001$ times from the other. The same calculator gets $y = 1$ and $x = 1$, and that is right.</p>
<p><b>So always begin with the line that has the largest number in the column.</b> Then you never have to multiply a line by something large, and the small mistakes stay small.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Whenever several unknown numbers are tied together by simple sums:</p>
<ul>
<li><b>A circuit.</b> At every junction as much current flows in as flows out. That is one line for each junction.</li>
<li><b>A chemical reaction.</b> Each kind of atom gives one line, because none of them may get lost.</li>
<li><b>A curve through points.</b> Each point is one line, and the unknowns are the numbers in the formula.</li>
<li><b>Turning a transformation back.</b> Write the prices for several customers side by side, and all are solved in one go.</li>
</ul>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what kind of numbers you have:</p>
<ul>
<li><b>Up to a few thousand unknowns.</b> Take this. With $300$ it needs about twenty milliseconds.</li>
<li><b>Only bits.</b> Then it gets even simpler and very fast. See <a href="../xor-basis/index.html">the switches in the old house</a>.</li>
<li><b>"At most" and not "equal".</b> If you have $100$ euros and want the best for it, you need <a href="../simplex/index.html">linear programming</a>.</li>
<li><b>Something other than sums,</b> such as $x^2$ or $x \cdot y$. Then <a href="../newtons-method/index.html">Newton's method</a> gets there step by step, and it solves lines like these on the way.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Never ask if something is exactly zero.</b> After rounding it is $0.0000000001$. Decide what counts as zero, and choose it to fit the size of your numbers.</p>
<p><b>Some lines are almost the same.</b> If two of them differ only in the fifth digit, a tiny mistake in the price changes the answer completely. No method can help there. You need better measurements.</p>
<p><b>Double the unknowns, eight times the work.</b> With a hundred thousand of them it doesn't work any more. But then most numbers are usually $0$, and there are special methods for that.</p>
<p>In books each line is a row of a matrix, and the line you take away is the pivot. Clearing only below it is Gaussian elimination, and clearing above it too is Gauss-Jordan. The number of lines that say something new is the rank. Both names are too young by far. The method is in a Chinese book that is about two thousand years old.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>solve(lines) {         # each: numbers, then the price
  row <- 0
  for each unknown c {
    p <- the line from row on
      with the largest number in column c
    if that number is (almost) 0:
      go on with the next unknown
    swap lines p and row
    divide line row by its number in column c
    for every other line i:
      take line row away from it, line[i][c] times
    row <- row + 1
  }
  if some line now says 0 = something else:
    there is no answer
  if row &lt; the number of unknowns:
    there are many answers
  else: line k says what unknown k is
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the three receipts, one per line, with the price at the end. Change Cleo's price to $20$ and see what happens to all three. Then try the two buttons.</p>
'''
demo_js = ESC + r'''

function gjRun() {
    const rows = document.getElementById('gjin').value.trim().split('\n').map(l => l.trim().split(/[\s,]+/).map(Number)).filter(r => r.length > 1 && r.every(Number.isFinite));
    const out = document.getElementById('gjout');
    if (!rows.length || rows.some(r => r.length !== rows[0].length)) { out.innerHTML = '<p>Every line needs the same number of numbers.</p>'; return; }
    const A = rows.map(r => r.slice(0, -1)), b = rows.map(r => r[r.length - 1]), r = gaussJordan(A, b);
    const fmt = v => Math.abs(v - Math.round(v)) < 1e-9 ? String(Math.round(v)) : v.toPrecision(6);
    out.innerHTML = '<p>' + 'Of ' + A.length + (A.length === 1 ? ' line ' : ' lines ') + r.rank + (r.rank === 1 ? ' says' : ' say') + ' something new. ' +
        (r.status === 'none' ? 'They contradict each other, so there is <b>no answer</b>.' : (r.status === 'unique' ? 'There is <b>exactly one answer</b>: ' : 'That isn\'t enough, so there are <b>many answers</b>. One of them is ') + r.x.map((v, i) => 'number ' + (i + 1) + ' = ' + fmt(v)).join(', ') + '.') + '</p>';
}
function gjExample(s) { document.getElementById('gjin').value = s; gjRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="gjin" rows="4" cols="40" oninput="gjRun()">1 1 1 9
2 1 0 10
1 3 2 19</textarea><br/>
  <button onClick="gjExample('1 1 7\n2 2 15')">Two that contradict</button>
  <button onClick="gjExample('1 1 7\n2 2 14')">One says nothing new</button>
  <div id="gjout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Gaussian_elimination">Gaussian elimination</a> - Wikipedia, with its history and stability analysis.</li>',
 '<li><a href="../kahan-summation/index.html">Kahan Summation</a> - another place where the order of floating-point operations decides the error.</li>',
]
page('gauss-jordan/index.html', 'Gauss-Jordan Elimination', body, 'cores/gauss-jordan.js', demo_js, demo_html, 'gjRun();', further)
