import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You buy a yearly ticket for the tram on the first of January. It costs
$730$ euros. What does a day cost? "Up to $730$ euros" is true and says
little. "Two euros" tells you what you will spend, whatever happens, as long
as you count the whole year.</p>
<p>This post describes amortised analysis: bounding the total cost of a
sequence of operations when single operations are sometimes expensive.
A push onto a growable array usually costs one step, but now and then
it copies the whole array. Over any $n$ pushes the copies add up to less
than $2n$, so each push costs $O(1)$ <em>amortised</em>. That is a
worst-case guarantee for the whole sequence, with no averaging over
random inputs.</p>
<p>Robert Tarjan set out the methods in 1985, after using
them for union-find and, with Daniel Sleator, for splay trees. Several
posts here state amortised bounds: <a href="../union-find/index.html">Union-Find</a>,
<a href="../skew-heap/index.html">Skew Heaps</a>,
<a href="../splay-tree/index.html">Splay Trees</a>, <a href="../monotonic-queue/index.html">Monotonic Queue</a> and <a href="../suffix-automaton/index.html">Suffix Automata</a>.</p>
<p>I like the
idea because it explains why so many structures that look slow in the
worst case are fast in practice.</p>

<h3 id="the-doubling-array">The Doubling Array</h3>
<p>Keep the items in an array of capacity $c$. When a push finds it full,
allocate one of capacity $2c$, copy the $c$ items across, then add the new
one. Push number $k$ costs $1$, plus $k - 1$ copies when $k - 1$ is a power
of two:</p>
<img src="img/pushes.svg" alt="bars for the cost of each of 64 pushes: 1 for most, and 2, 3, 5, 9, 17 and 33 at pushes 2, 3, 5, 9, 17 and 33, where the array doubles; the running average stays below 3" style="display: block; width: 90%; margin: 2em auto;"/>
<p>The copies over $n$ pushes are $1 + 2 + 4 + \dots$ up to below $n$, less
than $2n$, so the total is under $3n$. Growing by a constant amount
instead, say $1{,}000$ slots at a time, makes the copies add up to about
$n^2 / 2{,}000$: still quadratic. Any constant factor above one works;
some libraries grow by $1.5$ to waste less memory.</p>

<h3 id="three-methods">Three Methods</h3>
<ul>
<li><em>Aggregate</em>: bound the total cost of $n$ operations directly
and divide by $n$, as above. A stack with a <code>multipop(k)</code>
that pops up to $k$ items can take $O(n)$ in one call, but each item is
popped at most once after being pushed, so $n$ operations cost at most
$2n$. The monotonic queue and the
<a href="../next-permutation/index.html">Next Permutation</a> step are
bounded this way.</li>
<li><em>Accounting</em>: charge each operation a fixed amount, more than
it costs when it is cheap, and store the surplus as credit on parts of
the structure to pay for expensive operations later. Incrementing a
binary counter flips the trailing ones to zero and one zero to one.
Charge $2$ per increment: $1$ pays for setting a bit and $1$ stays on that
bit to pay for clearing it later. Every $1$ bit always holds a credit, so
$n$ increments flip at most $2n$ bits, though one increment can flip all
of them.</li>
<li><em>Potential</em>: define a function $\Phi$ of the structure's state
that never drops below its starting value. The amortised cost of an operation is
its real cost plus the change in $\Phi$. Over any sequence the amortised
costs add up to the real total plus the final $\Phi$ minus the starting
one, which is at least the real total. The art is choosing $\Phi$ so that expensive operations
lower it by about as much as they cost. Skew heaps use the number of
heavy right children; splay trees use the sum of the logarithms of the
subtree sizes.</li>
</ul>

<h3 id="shrinking-without-thrashing">Shrinking Without Thrashing</h3>
<p>An array that also shrinks when items are popped shows why the
details matter. Halving the capacity as soon as the array is half full
fails. At exactly a power of two, a push doubles the array and the next
pop halves it again, and alternating the two copies everything every
time.</p>
<p>Shrinking only when the array is a quarter full leaves a gap that
must be refilled or emptied before the next resize. With the potential
$\Phi = 2\,\text{size} - \text{capacity}$ when at least half full, and
$\text{capacity}/2 - \text{size}$ below that, every push and every pop
costs at most $3$ amortised.</p>
<p>The demo's code checks exactly that. Real cost plus change in
potential never exceeded $3$ for any single push or pop over $300$ random
sequences, though one push copied $1{,}024$ items. On the alternating
sequence, shrinking at half cost $1{,}025$ steps per operation and
shrinking at a quarter cost $2$. $100{,}000$ counter increments flipped
exactly $2n$ minus the number of $1$ bits left at the end.</p>

<h3 id="what-amortised-does-not-promise">What Amortised Does Not Promise</h3>
<p>An amortised bound limits totals, not single operations, so one
operation can still be slow: a resize in the middle of an animation
frame, or a long splay in a real-time system. Real-time variants spread
the work out, for example by copying a few items into the new array on
each later push. An amortised bound also assumes the structure is used
in one sequence. A persistent structure that lets old versions be used
again can repeat an expensive operation as often as it likes, and the
analysis no longer holds.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>push(x) {
  if size = capacity: move the items to a new array of 2 capacity
  a[size] <- x; size <- size + 1
}
pop() {
  size <- size - 1; x <- a[size]
  if capacity > 1 and size <= capacity / 4: move the items to a new array of capacity / 2
  return x
}
increment(bits) {
  i <- 0
  while bits[i] = 1: bits[i] <- 0; i <- i + 1     # paid by the credits on these bits
  bits[i] <- 1                                   # charge 2: one now, one stored
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can run a sequence of pushes and pops on the growing array
and see each operation's real cost, the running average and the
potential. Compare shrinking at a quarter with shrinking at half on the
alternating sequence.</p>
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
    svg += '<text x="' + (W - 10) + '" y="12" text-anchor="end" font-size="10" fill="gray">cost per operation, log scale; blue: running average</text></svg>';
    document.getElementById('amfig').innerHTML = svg;
    let prev = 0, worst = 0;
    r.costs.forEach((c, i) => { worst = Math.max(worst, c + r.phi[i] - prev); prev = r.phi[i]; });
    const pushes = ops.filter(o => o === 'push').length;
    document.getElementById('amout').textContent = n + ' operations (' + pushes + ' pushes, ' + (n - pushes) + ' pops), shrinking at 1/' + shrink + ': total cost ' + r.total + ', ' + (r.total / n).toFixed(2) + ' per operation; the most expensive single one cost ' + r.costs.reduce((a, b) => Math.max(a, b), 0) + '. ' +
        (shrink === 4 ? 'Real cost plus the change in potential was at most ' + worst + ' for every operation.' : 'With this rule no constant bound holds: alternating a push and a pop at a power of two copies the whole array every time.');
}
'''
demo_html = r'''
<div id="demo">
  <label>sequence <select id="amseq">
    <option value="push">pushes only</option>
    <option value="random" selected>random pushes and pops</option>
    <option value="updown">push n/2, then pop n/2</option>
    <option value="thrash">alternate at a power of two</option>
  </select></label>
  <label>n <input id="amn" size="5" value="300"/></label>
  <label>shrink when <select id="amshrink"><option value="4" selected>a quarter full</option><option value="2">half full</option></select></label>
  <button onClick="amRun()">Run</button>
  <div id="amfig"></div>
  <p id="amout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0606031">Amortized Computational Complexity</a> - Tarjan (1985), the banker\'s (accounting) and physicist\'s (potential) views.</li>',
 '<li>Introduction to Algorithms - Cormen, Leiserson, Rivest and Stein (fourth edition 2022), chapter 16, with the dynamic table and its potential.</li>',
]
page('amortised-analysis/index.html', 'Amortised Analysis', body, 'cores/amortised-analysis.js', demo_js, demo_html, 'amRun();', further)
