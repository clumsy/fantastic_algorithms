import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>There is a dance tonight. Everybody wants to dance with somebody they know. Can all of them be paired up?</p>
<p>You could begin to form couples and repair what goes wrong. With a hundred guests that is hard work. Or you do something that sounds absurd. You fill a table with random numbers, calculate for a moment, and know the answer. You haven't paired anybody.</p>
<p>The same question comes up in many places. Can every team in a tournament get an opponent it hasn't met yet? Can a board with holes be covered with dominoes?</p>
<p>I like it because the numbers mean nothing at all, and still they know who can dance.</p>

<h3 id="the-tutte-matrix">Four Guests</h3>
<p>Ann knows Bob, Cleo and Dan. The other three don't know each other. It is clear that only one couple is possible. Ann takes one of them, and two are left.</p>
<p>Make a table with a row and a column for each guest. For any two who know each other, think of a number. Write it into one of their two places, and write the same number with a minus into the other. All other places get $0$:</p>
<table class="steps">
<thead><tr><th></th><th>Ann</th><th>Bob</th><th>Cleo</th><th>Dan</th></tr></thead>
<tbody>
<tr><td>Ann</td><td>0</td><td>2</td><td>3</td><td>5</td></tr>
<tr><td>Bob</td><td>−2</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Cleo</td><td>−3</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>Dan</td><td>−5</td><td>0</td><td>0</td><td>0</td></tr>
</tbody>
</table>
<p>Now look at the rows. Cleo's row is Bob's row times one and a half. Dan's is Bob's times two and a half. They say nothing new, so cross them out. Two rows are left that really count, Ann's and Bob's. <b>Two rows make one couple.</b></p>
<p>Any other numbers would give the same. In those three rows there is only one place with a number, and it is always below Ann.</p>

<h3 id="four-in-a-ring">Four in a Ring</h3>
<p>Now let Ann know Bob, Bob know Cleo, Cleo know Dan, and Dan know Ann. Two couples are possible, and there are even two ways to form them:</p>
<img src="img/matrix.svg" alt="four guests A, B, C and D in a ring with the numbers 2, 3, 5 and 7 on the lines between them, and their table: row A has 2 under B and 7 under D, row B minus 2 under A and 3 under C, row C minus 3 under B and 5 under D, row D minus 7 under A and minus 5 under C"/>
<p>Which rows count? Ann's row has $2$ and $7$ below Bob and Dan. Cleo's has $-3$ and $5$ in the same places. If you add one and a half times Ann's row to Cleo's, the $-3$ is gone, but $15.5$ is left. So Cleo's row says something new. With Bob and Dan it is the same.</p>
<p>All four rows count. That makes two couples, and everybody dances.</p>
<p>The rule is always the same. Count the rows that remain, and half of that is the number of couples.</p>

<h3 id="random-substitution">Why Random Numbers</h3>
<p>With unlucky numbers it can go wrong. Write $2$, $3$, $-6$ and $4$ on the ring instead of $2$, $3$, $5$ and $7$. Then nothing is left of Cleo's row, and you would think that only one couple is possible.</p>
<p>That happens only if the numbers fit each other exactly. If somebody chooses them on purpose, it can happen. If you draw them at random from two thousand million, it almost never does. With a thousand guests the danger is less than one in a million. And if you don't trust it, draw new numbers and do it again.</p>
<p><b>The mistake only goes in one direction.</b> The table can say that there are fewer couples than possible, but never more. So if it says that everybody can dance, it is true.</p>
<p>Behind it is one large formula. For each way of pairing everybody it has one term, the product of the numbers on the lines. In the ring these are $2 \cdot 5 = 10$ and $7 \cdot 3 = 21$. If nobody can be paired completely, there is no term at all, and you get $0$ whatever you draw.</p>

<h3 id="who-with-whom">Who with Whom?</h3>
<p>The table only tells you how many couples there can be. To find them, forget one acquaintance after the other. Calculate again each time. If the number of couples stays the same, that acquaintance wasn't needed, so leave it out for good. If it drops, put it back. What remains in the end are the couples.</p>
<p>It is slow, but there is hardly anything to write.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Think about what you need to know:</p>
<ul>
<li><b>Only whether it works, or how many.</b> Take this. If you have <a href="../gauss-jordan/index.html">elimination</a> already, it is five lines.</li>
<li><b>Two groups, and couples only across.</b> <a href="../hopcroft-karp/index.html">Hopcroft-Karp</a> is faster and tells you the couples.</li>
<li><b>Everybody with everybody, and you want the couples.</b> Then you need <a href="../blossom/index.html">Edmonds' blossoms</a>. The difficult part there are rings with an odd number of guests. In the table you never notice them.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't calculate with rounding.</b> You have to know whether something is exactly $0$. Take <a href="../modular-inverse/index.html">a clock with a prime number of hours</a>, a very large one. The code here uses $2^{31} - 1$.</p>
<p><b>Don't forget the minus.</b> With the same number in both places it is a different table, and rings of three guests give wrong answers.</p>
<p><b>It grows with the cube.</b> Twice as many guests take eight times as long. A thousand are fine, a hundred thousand are not.</p>
<p>In books this is the Tutte matrix, and the number of rows that count is its rank. William Tutte found the connection in 1947, and in 1979 László Lovász had the idea with the random numbers.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>couples(guests) {
  T <- a table full of zeros
  for any two guests a, b who know each other {
    x <- a random number from 1 to p - 1
    T[a][b] <- x
    T[b][a] <- -x
  }
  # clear the columns one by one, all mod p
  return (number of rows that aren't all 0) / 2
}

everybody_dances(guests) {
  return couples(guests) = (number of guests) / 2
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each pair is two guests who know each other. The red lines are the couples. Let Hal know only Dan, as Gus does. Then both wait for the same partner, and one couple less is possible.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function tuRun() {
    const { names, E } = gdParse(document.getElementById('tug').value, false), n = names.length, edges = E.map(([u, v]) => [u, v]);
    const r = rankModP(tutteMatrix(n, edges)), M = n <= 30 ? findMaxMatching(n, edges) : [], inM = new Set(M.map(([u, v]) => Math.min(u, v) + '-' + Math.max(u, v)));
    document.getElementById('tufig').innerHTML = gdDraw(names, E, { edgeColor: i => inM.has(Math.min(E[i][0], E[i][1]) + '-' + Math.max(E[i][0], E[i][1])) ? 'red' : 'gray', edgeDash: i => !inM.has(Math.min(E[i][0], E[i][1]) + '-' + Math.max(E[i][0], E[i][1])) });
    document.getElementById('tunote').textContent = n + ' guests. In the table ' + r + (r === 1 ? ' row counts' : ' rows count') + ', so there can be ' + r / 2 + (r === 2 ? ' couple. ' : ' couples. ') + (r === n ? 'Everybody dances.' : (n - r) + (n - r === 1 ? ' has' : ' have') + ' to sit out.');
}
'''
demo_html = r'''
<div id="demo">
  <p><label>who knows whom <textarea id="tug" rows="3" cols="50" onchange="tuRun()">Ann Bob, Bob Cleo, Cleo Ann, Cleo Dan, Dan Eve, Eve Finn, Finn Dan, Gus Dan, Hal Cleo</textarea></label></p>
  <button onClick="tuRun()">New random numbers</button>
  <div id="tufig"></div>
  <p id="tunote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1112/jlms/s1-22.2.107">The Factorization of Linear Graphs</a> - Tutte (1947).</li>',
 '<li>On Determinants, Matchings, and Random Algorithms - Lovász, in Fundamentals of Computation Theory (1979).</li>',
]
page('tutte-matrix/index.html', 'Matching by Random Matrices', body, 'cores/tutte-matrix.js', demo_js, demo_html, 'tuRun();', further)
