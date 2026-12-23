import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A supermarket has a hundred tills. Finding the shortest queue means
walking past all of them. Joining a random one is quick but sometimes
goes badly wrong. So glance at two, and join the shorter. It's almost as
quick, and it goes wrong far less often.</p>
<p>This is the power of two choices: when placing items
into bins at random, look at two random bins and use the emptier one.
With $n$ items in $n$ bins, one random choice leaves the fullest bin
with about $\ln n / \ln \ln n$ items. Two choices bring that down to
about $\ln \ln n / \ln 2$, an exponential improvement for the cost of
one extra look. Load balancers, hash tables and schedulers all use
it. I'm fond of it because the second choice does almost all of the
work, and a third adds little.</p>

<h3 id="balls-into-bins">Balls into Bins</h3>
<p>Throw $100{,}000$ balls into $100{,}000$ bins. With one random bin
per ball (gray), the numbers follow a Poisson distribution: about
$37\%$ of bins stay empty and a few unlucky ones collect $6$ or $7$.
With the better of two random bins (blue), most bins get exactly one
ball, and no bin gets more than $3$:</p>
<img src="img/loads.svg" alt="histogram of bin loads: one choice reaches 7 balls, two choices stop at 3" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The vertical axis is logarithmic. The gray bars shrink by a factor
that grows with the load, like $1/k!$; the blue bars fall off a cliff
after $2$.</p>

<h3 id="why-two-is-enough">Why Two Is Enough</h3>
<p>A ball lands in a bin with at least $k$ balls only if <em>both</em>
of its choices hold that many, and only such a ball can bring a bin to
$k + 1$. If a fraction
$\beta_k$ of the bins hold at least $k$ balls, that happens with
probability $\beta_k^2$, so roughly $\beta_{k+1} \leq \beta_k^2$. The
fractions square at each level: $\frac{1}{4}, \frac{1}{16},
\frac{1}{256}, \ldots$, and fall below $1/n$ after about $\log_2 \log
n$ levels. With one choice the same argument gives only $\beta_{k+1}
\leq \beta_k / k$, a much slower decline.</p>
<p>With $d$ choices the squaring becomes a $d$-th power, giving $\ln
\ln n / \ln d$: going from two to three choices only divides by $\ln 3
/ \ln 2 \approx 1.6$. The effect carries over to a queueing setting where
jobs arrive and leave over time, which Mitzenmacher analysed as the
"supermarket model". It is why "pick two servers, send to the less
busy one" works well in distributed systems where asking every server
would be too slow.</p>
<p>The same idea gives two hash functions per key in <a href="../cuckoo-hashing/index.html">Cuckoo Hashing</a>, where each key
may also move. A <a href="../rendezvous-hashing/index.html">Rendezvous Hashing</a> client can use it too, by sending each request to the less
loaded of its top two servers.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>place(ball) {
  let best = random bin
  repeat d - 1 times {
    let other = random bin
    if load(other) < load(best) then best <- other
  }
  load(best) <- load(best) + 1
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can throw $n$ balls into $n$ bins with $1$ to $4$ choices
per ball and compare the fullest bin with the predictions.</p>
'''
demo_js = ESC + r'''

function ptRun() {
    const n = Math.max(10, Math.min(5000000, parseInt(document.getElementById('ptn').value, 10) || 100000));
    let rows = '';
    for (let d = 1; d <= 4; d++) {
        const t = performance.now(), load = throwBalls(n, n, d), h = loadHistogram(load), ms = performance.now() - t;
        const max = h.length - 1, pred = d === 1 ? Math.log(n) / Math.log(Math.log(n)) : Math.log(Math.log(n)) / Math.log(d);
        rows += '<tr><td>' + d + '</td><td><b>' + max + '</b></td><td>' + pred.toFixed(1) + '</td><td style="text-align: left;">' + h.map((c, k) => k + ': ' + c.toLocaleString()).join(', ') + '</td><td>' + ms.toFixed(0) + ' ms</td></tr>';
    }
    document.getElementById('ptout').innerHTML = '<table class="trace"><tr><th>choices</th><th>max load</th><th>leading term</th><th>bins by load</th><th>time</th></tr>' + rows + '</table>' +
        '<p>The leading terms are ln n / ln ln n for one choice and ln ln n / ln d for d choices; the true maxima are a small constant above them.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>n <input type="number" id="ptn" value="100000" min="10" max="5000000" style="width: 8em;" /></label>
  <button onClick="ptRun()">Throw</button>
  <div id="ptout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/S0097539795288490">Balanced Allocations</a> - Azar, Broder, Karlin and Upfal (1999), the $\\ln \\ln n / \\ln d$ theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/71.963420">The Power of Two Choices in Randomized Load Balancing</a> - Mitzenmacher (2001), including the supermarket model of arriving and departing jobs.</li>',
]
page('power-of-two-choices/index.html', 'Power of Two Choices', body, 'cores/power-of-two-choices.js', demo_js, demo_html, 'ptRun();', further)
