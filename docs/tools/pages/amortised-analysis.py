import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You buy a yearly ticket for the tram on the first of January. It costs $730$ euros. What does a day cost? "Up to $730$ euros" is true and
says little. "Two euros" tells you what you will spend, as long as you count the whole year.</p>
<p>Programs have such days too. A list that grows is almost always fast, and now and then it has to copy everything. If you look only at the worst
step, it seems slow. If you look at all of them together, it is fast, and you can prove it.</p>
<p>Robert Tarjan gave this way of counting its name in 1985.</p>
<p>I like it because it explains why so many things that look slow in the worst case are fast in practice.</p>

<h3 id="the-doubling-array">Sixteen Items</h3>
<p>A list has room for one item. When it is full, you take a new one with twice the room and copy everything over. Now add sixteen items. Adding one
costs $1$, and copying one costs $1$ too:</p>
<table class="steps">
<thead><tr><th>item</th><th>room</th><th>copied</th><th>cost</th><th>so far</th></tr></thead>
<tbody>
<tr><td>1</td><td>1</td><td></td><td>1</td><td>1</td></tr>
<tr><td>2</td><td>2</td><td>1</td><td>2</td><td>3</td></tr>
<tr><td>3</td><td>4</td><td>2</td><td>3</td><td>6</td></tr>
<tr><td>4</td><td>4</td><td></td><td>1</td><td>7</td></tr>
<tr><td>5</td><td>8</td><td>4</td><td>5</td><td>12</td></tr>
<tr><td>6 to 8</td><td>8</td><td></td><td>1 each</td><td>15</td></tr>
<tr><td>9</td><td>16</td><td>8</td><td class="result">9</td><td>24</td></tr>
<tr><td>10 to 16</td><td>16</td><td></td><td>1 each</td><td class="result">31</td></tr>
</tbody>
</table>
<p>The ninth item costs $9$. But all sixteen together cost $31$, which is less than $2$ for each.</p>
<p><b>Does it stay like this?</b> Yes. The copies are $1 + 2 + 4 + 8$ and so on. Each number is one more than all those before it together, so in the end
you have copied less than twice as many items as you have. With the adding itself that is less than $3$ for each item, for a million as well as for
sixteen. Here are $64$ items, and the blue line is the average so far:</p>
<img src="img/pushes.svg" alt="bars for the cost of each of 64 items: 1 for most, and 2, 3, 5, 9, 17 and 33 for the items 2, 3, 5, 9, 17 and 33, where the list doubles; the average so far, a blue line, stays below 3" style="display: block; width: 95%; margin: 2em auto;"/>
<p>You say that adding costs $O(1)$ amortised.</p>

<h3 id="why-double">Why Double?</h3>
<p>What if the list only grows by $1{,}000$ places each time? For a million items it copies $1{,}000$, then $2{,}000$, then $3{,}000$ and so on, almost
$500$ million items in all. With doubling it is about one million.</p>
<p>It needn't be two. Many libraries make the list $1.5$ times as long, and waste less memory. It only has to be a factor and not a fixed step.</p>
<p><b>If you know how many will come,</b> say so at the start. Then nothing is copied at all. Most languages have a way to do this.</p>

<h3 id="three-methods">Three Ways to Count</h3>
<p>How do you prove that something is cheap in the long run? There are three ways, and each has its own example.</p>
<p><b>Add up everything.</b> This is what you did above. Here is another one. A pile of plates lets you take off as many as you like at once. That may be
a thousand. But every plate comes off only once, and it had to be put on before. So $n$ steps move at most $2n$ plates.
<a href="../monotonic-queue/index.html">Monotonic Queue</a> is counted like this.</p>
<p><b>Save up.</b> Think of a counter in binary. From $0111$ to $1000$ it changes four digits at once. Now pay $2$ for every step. One is for the
digit that becomes a $1$. The other stays lying on this $1$, and it pays when the digit goes back to $0$. So the money for the large steps is always there, and
$n$ steps change at most $2n$ digits:</p>
<table class="steps">
<thead><tr><th>counter</th><th>changed</th><th>paid</th><th>saved</th></tr></thead>
<tbody>
<tr><td>0001</td><td>1</td><td>2</td><td>1</td></tr>
<tr><td>0010</td><td>2</td><td>2</td><td>1</td></tr>
<tr><td>0011</td><td>1</td><td>2</td><td>2</td></tr>
<tr><td>0100</td><td>3</td><td>2</td><td>1</td></tr>
<tr><td>0101</td><td>1</td><td>2</td><td>2</td></tr>
<tr><td>0110</td><td>2</td><td>2</td><td>2</td></tr>
<tr><td>0111</td><td>1</td><td>2</td><td>3</td></tr>
<tr><td>1000</td><td class="result">4</td><td>2</td><td class="result">1</td></tr>
</tbody>
</table>
<p>What is saved is always the number of ones.</p>
<p><b>Look at how full the tank is.</b> Sometimes you can't say which step saves for which. Then find one number that says how much has been saved, and
compute it from how things look now. This is called a potential. The true cost of a step plus the change of the potential must always be small. For our list
take twice the number of items, minus the room. It is near $0$ right after copying, and when the list is full, it is just enough to pay for the next copy.
<a href="../splay-tree/index.html">Splay Trees</a> and <a href="../skew-heap/index.html">Skew Heaps</a> need this way.</p>

<h3 id="shrinking-without-thrashing">Giving Room Back</h3>
<p>Items are taken away too, and you don't want to keep the room for all of them. So you halve the list when it is half full. That sounds right, and it
is a trap.</p>
<p><b>Try it at eight items.</b> The list has room for $8$ and is full. One more comes, so you double it and copy $8$. The item goes, now it is half full,
and you halve it and copy $8$. The next one comes, and you double it again. Every single step copies everything.</p>
<p><b>Wait until it is only a quarter full.</b> After halving it is then half full. There is room to add and room to take away, and many steps have to follow before
the next copy. With $1{,}024$ items and adding and taking in turn, the first way cost $1{,}025$ per step, and the second cost $2$.</p>

<h3 id="what-amortised-does-not-promise">What It Doesn't Promise</h3>
<p><b>A single step can still be slow.</b> In a game a picture has to be ready every $16$ milliseconds. If the list copies a million items right then, you
see it. In such a program copy a few items with every step, or make the list large enough at the start.</p>
<p><b>It isn't luck.</b> "Amortised" doesn't mean that it is fast on average for random input. It is true for every sequence of steps, even for the worst.</p>
<p><b>You mustn't go back in time.</b> If you keep an old version of the full list and add to it again and again, it is copied each time. The savings were
spent already.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(x) {
  if size = room: move all to a list of 2 * room
  a[size] <- x
  size <- size + 1
}

take() {
  size <- size - 1
  x <- a[size]
  if size &lt;= room / 4: move all to a list of room / 2
  return x
}

# a counter in binary, lowest digit first
count_up(bits) {
  i <- 0
  while bits[i] = 1 {
    bits[i] <- 0      # paid by what was saved here
    i <- i + 1
  }
  bits[i] <- 1        # pay 2: one now, one to save
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Add and take items, and look at the cost of each step and at the average. Then choose "add and take in turn", and halve the list
when it is half full.</p>
'''
demo_js = ESC + r'''

function amOps() {
    const kind = document.getElementById('amseq').value, n = Math.max(1, Math.min(2000, Math.floor(+document.getElementById('amn').value) || 1)), ops = [];
    if (kind === 'push') for (let i = 0; i < n; i++) ops.push('push');
    else if (kind === 'thrash') return thrashOps(n);
    else if (kind === 'updown') { for (let i = 0; i < n / 2; i++) ops.push('push'); while (ops.length < n) ops.push('pop'); }
    else { let size = 0; for (let i = 0; i < n; i++) { const op = size && Math.random() < 0.4 ? 'pop' : 'push'; ops.push(op); size += op === 'push' ? 1 : -1; } }
    return ops;
}
function amRun() {
    const ops = amOps(), shrink = +document.getElementById('amshrink').value, r = runArray(ops, shrink), n = ops.length;
    const W = 560, H = 200, maxC = Math.max(4, r.costs.reduce((a, b) => Math.max(a, b), 0));
    const ys = v => H - 20 - (H - 40) * Math.log2(1 + v) / Math.log2(1 + maxC), bw = (W - 50) / n;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    [1, 3, 10, 100, 1000].filter(v => v <= maxC * 1.01).forEach(v => svg += '<line x1="40" x2="' + (W - 10) + '" y1="' + ys(v) + '" y2="' + ys(v) + '" stroke="gray" stroke-opacity="0.25"/><text x="36" y="' + (ys(v) + 4) + '" text-anchor="end" font-size="9" fill="gray">' + v + '</text>');
    r.costs.forEach((c, i) => { if (c > 1 || n <= 200) svg += '<rect x="' + (40 + i * bw) + '" y="' + ys(c) + '" width="' + Math.max(1, bw * 0.8) + '" height="' + (ys(0) - ys(c)) + '" fill="' + (c > 1 ? 'red' : 'gray') + '" fill-opacity="' + (c > 1 ? 0.6 : 0.3) + '"/>'; });
    svg += '<path d="M' + r.avg.map((a, i) => (40 + (i + 0.5) * bw).toFixed(1) + ',' + ys(a).toFixed(1)).join(' L') + '" fill="none" stroke="blue" stroke-width="2"/>';
    svg += '<g transform="translate(' + (W - 10) + ',12)">' + /*text 10 gray end cost per operation, log scale; blue: running average*/'' + '</g></svg>';
    document.getElementById('amfig').innerHTML = svg;
    let prev = 0, worst = 0;
    r.costs.forEach((c, i) => { worst = Math.max(worst, c + r.phi[i] - prev); prev = r.phi[i]; });
    const pushes = ops.filter(o => o === 'push').length;
    document.getElementById('amout').textContent = n + ' steps, ' + pushes + ' add and ' + (n - pushes) + ' take. Together they cost ' + r.total + ', which is ' + (r.total / n).toFixed(2) + ' for each. The most expensive one cost ' + r.costs.reduce((a, b) => Math.max(a, b), 0) + '. ' +
        (shrink === 4 ? 'Real cost plus the change in potential was at most ' + worst + ' for every operation.' : 'With this rule no constant bound holds: alternating a push and a pop at a power of two copies the whole array every time.');
}
'''
demo_html = r'''
<div id="demo">
  <label>what to do <select id="amseq">
    <option value="push">only add</option>
    <option value="random" selected>add and take at random</option>
    <option value="updown">first add, then take</option>
    <option value="thrash">add and take in turn, at a full list</option>
  </select></label>
  <label>steps <input id="amn" size="5" value="300"/></label>
  <label>halve it when <select id="amshrink"><option value="4" selected>a quarter full</option><option value="2">half full</option></select></label>
  <button onClick="amRun()">Run</button>
  <div id="amfig"></div>
  <p id="amout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0606031">Amortized Computational Complexity</a> - Tarjan (1985), the banker\'s (accounting) and physicist\'s (potential) views.</li>',
 '<li>Introduction to Algorithms - Cormen, Leiserson, Rivest and Stein (fourth edition 2022), chapter 16, with the dynamic table and its potential.</li>',
]
page('amortised-analysis/index.html', 'Amortised Analysis', body, 'cores/amortised-analysis.js', demo_js, demo_html, 'amRun();', further)
