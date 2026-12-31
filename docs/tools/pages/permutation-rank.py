import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Imagine a book that lists every possible order of a deck of $52$ cards, sorted like a dictionary. Nobody could ever print it. The number of its lines has $68$ digits.</p>
<p>And yet, shuffle your deck, and I can tell you on which line it stands. Name any line, and I can tell you what is written there. It takes a few minutes with pencil and paper.</p>
<p>So every order has a number, and every number has an order. This is more useful than it sounds. A number is short, it can be stored, and it can be drawn at random. A whole shuffled deck fits into $29$ bytes.</p>
<p>The idea is old. Charles-Ange Laisant wrote about it in 1888, and today it is often named after Derrick Lehmer.</p>
<p>I like it because you find your way in a book that can't exist.</p>

<h3 id="four-people">Four People in a Line</h3>
<p>Ann, Bob, Cat and Dan stand in a line. There are $24$ orders. In the book they begin with Ann, Bob, Cat, Dan and end with Dan, Cat, Bob, Ann. Where is <em>Cat, Ann, Dan, Bob</em>?</p>
<p><b>Look at the first person.</b> The book has four chapters, one for each person who can stand first. Each chapter has six lines, because the other three can stand in $3 \cdot 2 \cdot 1 = 6$ ways. Before Cat's chapter come Ann's and Bob's. So skip $2 \cdot 6 = 12$ lines.</p>
<p><b>Then the second.</b> Within the chapter there are three parts, for Ann, Bob and Dan, with two lines each. Ann is the first of them, so skip nothing. And so on:</p>
<table class="steps">
<thead><tr><th>person</th><th>who could stand here before her</th><th>lines each</th><th>skip</th></tr></thead>
<tbody>
<tr><td>Cat</td><td>Ann, Bob</td><td>6</td><td>12</td></tr>
<tr><td>Ann</td><td>nobody</td><td>2</td><td>0</td></tr>
<tr><td>Dan</td><td>Bob</td><td>1</td><td>1</td></tr>
<tr><td>Bob</td><td>nobody</td><td>1</td><td>0</td></tr>
<tr><td></td><td></td><td></td><td class="result">13</td></tr>
</tbody>
</table>
<p>You skip $13$ lines. If you count from $0$, as programs do, this is line $13$.</p>
<p>Only those who are still free count. For Dan it is just Bob, because Ann and Cat already have their places.</p>
<img src="img/rank.svg" alt="the four people C, A, D, B in boxes; under them how many free people come before, 2, 0, 1, 0, times 6, 2, 1, 1, which gives 12, 0, 1, 0 and 13 in all"/>

<h3 id="the-way-back">The Way Back</h3>
<p>What stands on line $13$? Divide:</p>
<table class="steps">
<thead><tr><th>left</th><th>divided by</th><th>gives</th><th>free people</th><th>take</th></tr></thead>
<tbody>
<tr><td>13</td><td>6</td><td>2, rest 1</td><td>Ann, Bob, <b>Cat</b>, Dan</td><td>Cat</td></tr>
<tr><td>1</td><td>2</td><td>0, rest 1</td><td><b>Ann</b>, Bob, Dan</td><td>Ann</td></tr>
<tr><td>1</td><td>1</td><td>1, rest 0</td><td>Bob, <b>Dan</b></td><td>Dan</td></tr>
<tr><td>0</td><td>1</td><td>0</td><td><b>Bob</b></td><td>Bob</td></tr>
</tbody>
</table>
<p>The result of the division says how many free people to skip. Then go on with the rest.</p>
<p><b>You know this from the clock.</b> How much is $10{,}000$ seconds? Divide by $3600$, and you have the hours. Divide the rest by $60$, and you have the minutes. Here the units are $6, 2, 1, 1$ and not $3600, 60, 1$.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>A number is easier to handle than an order:</p>
<ul>
<li><b>A fair shuffle.</b> Draw a random number and look up the line. All orders are equally likely, because each has exactly one line.</li>
<li><b>Puzzles.</b> The small sliding puzzle with eight tiles has $362{,}880$ positions. Give each its number, and you can tick off in a simple list what you have already seen.</li>
<li><b>Dividing work.</b> A thousand computers should try all orders. The first takes the first thousandth of the lines, the second the next, and nobody does anything twice. Each looks up its first line and then goes to the <a href="../next-permutation/index.html">next one</a> again and again.</li>
<li><b>Saving room.</b> A deck of cards takes $226$ bits, and not one can be saved.</li>
</ul>
<p><b>The same works for other lists.</b> You can find line number $r$ among all hands of five cards, or among all brackets that fit together. Count how many lines begin in a certain way, and skip them if your number is larger. For brackets this is in <a href="../catalan-numbers/index.html">Catalan Numbers</a>.</p>

<h3 id="the-factorial-number-system">Making It Fast</h3>
<p>For each person you count how many free ones come before. With $52$ cards you simply go through the list. With a million things that takes too long, because you would do it a million times.</p>
<p>Then keep the free places in a <a href="../fenwick-tree/index.html">Fenwick tree</a>. It tells you in about $20$ steps how many are free before a place. It also finds the free one with a certain number.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The numbers get huge.</b> Already for $21$ things they no longer fit into $64$ bits. Take a type for large whole numbers.</p>
<p><b>A normal random generator can't shuffle a deck fairly.</b> If its inner state has only $32$ bits, it can reach at most four billion orders. That is nothing compared to a number with $68$ digits. Most decks could never come up.</p>
<p><b>For a simple shuffle you don't need this.</b> To swap each card with a random one after it is shorter and just as fair. See <a href="../sattolo/index.html">Sattolo's Algorithm</a> for that kind of method.</p>
<p><b>Equal things.</b> If two people look the same, some lines of the book are equal. Then the chapters have different sizes, and you must count more carefully.</p>
<p>In books the number of a line is called a rank, and the digits $2, 0, 1, 0$ are the rank in the factorial number system, because the units are $3! = 6$, $2! = 2$ and $1! = 1$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>line_of(order) {                # counted from 0
  r <- 0
  all are free
  for i in 0..n-1 {
    c <- how many free ones come before order[i]
    r <- r + c * (n - 1 - i)!
    order[i] is no longer free
  }
  return r
}

order_on(line r) {
  all are free
  for i in 0..n-1 {
    u <- (n - 1 - i)!
    c <- r / u, rounded down
    r <- r mod u
    order[i] <- the free one after skipping c
    it is no longer free
  }
  return order
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Write an order of the numbers from $0$ up, and you see its line. $2, 0, 3, 1$ is Cat, Ann, Dan, Bob. Or name a line and see what is written there. The last button opens the book of all decks at a random place.</p>
'''
demo_js = ESC + r'''

function rpRank() {
    const p = document.getElementById('rpp').value.split(/[\s,]+/).filter(Boolean).map(Number), n = p.length, out = document.getElementById('rpout');
    if (!n || [...p].sort((a, b) => a - b).some((v, i) => v !== i)) { out.innerHTML = '<p>Write each number from 0 up exactly once.</p>'; return; }
    const r = rankPermutation(p), f = factorials(n);
    out.innerHTML = '<p>Line <b>' + r + '</b> of ' + f[n] + ', counted from 0. On this line stands ' + unrankPermutation(n, r).join(' ') + '.</p>';
}
function rpUnrank() {
    const n = Math.max(1, Math.min(200, parseInt(document.getElementById('rpn').value, 10) || 8)), f = factorials(n), out = document.getElementById('rpout');
    let r; try { r = BigInt(document.getElementById('rpr').value.trim() || '0'); } catch (e) { out.innerHTML = '<p>The line must be a whole number.</p>'; return; }
    if (r < 0n || r >= f[n]) { out.innerHTML = '<p>The lines go from 0 to ' + (f[n] - 1n) + '.</p>'; return; }
    const p = unrankPermutation(n, r); document.getElementById('rpp').value = p.join(' ');
    out.innerHTML = '<p>Line ' + r + ' for ' + n + ' things: <b>' + p.join(' ') + '</b>.</p>';
}
function rpDeck() {
    const f = factorials(52); let r = 0n; for (let i = 0; i < 8; i++) r = (r << 32n) | BigInt(Math.floor(Math.random() * 4294967296));
    r %= f[52];                                       // 256 random bits, reduced: a negligible bias for a demo
    const suits = '♠♥♦♣', ranks = 'A23456789TJQK', p = unrankPermutation(52, r);
    document.getElementById('rpout').innerHTML = '<p>Line ' + r + ' in the book of all decks:</p><p style="font-family: monospace; word-break: break-all;">' + p.map(c => ranks[c % 13] + suits[Math.floor(c / 13)]).join(' ') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>order <input type="text" id="rpp" value="2 0 3 1" size="24" oninput="rpRank()" /></label><br/>
  <label>things <input type="number" id="rpn" value="8" min="1" max="200" style="width: 4em;" /></label>
  <label>line <input type="text" id="rpr" value="10000" size="24" /></label>
  <button onClick="rpUnrank()">Look it up</button>
  <button onClick="rpDeck()">A random deck</button>
  <div id="rpout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Factorial_number_system">Factorial number system</a> - Wikipedia, also called factoradic.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0020-0190(01)00141-7">Ranking and Unranking Permutations in Linear Time</a> - Myrvold and Ruskey (2001).</li>',
 '<li><a href="../fenwick-tree/index.html">Fenwick Trees</a> - the counting structure used here.</li>',
]
page('permutation-rank/index.html', 'Ranking Permutations', body, 'cores/permutation-rank.js', demo_js, demo_html, 'rpRank();', further)
