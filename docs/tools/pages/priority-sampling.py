import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A router sees a million flows and has room to remember a thousand.
Tomorrow someone will ask how many bytes went to one port, or to one
country, and you don't know yet which question it will be. Which
thousand do you keep?</p>
<p>Priority sampling, by Duffield, Lund and Thorup, keeps $k$ items
from a stream of weighted items, such as
network flows and their byte counts, so that the total weight of
<em>any</em> subset chosen later can be estimated without bias. The
subset is not known in advance: all traffic to one port, from one
country, in one minute. A uniform sample of flows misses the few huge
ones that carry most of the bytes; priority sampling keeps them, and
its variance is close to the best any $k$-item sample can achieve. I'm
fond of it because the whole estimator is one threshold.</p>

<h3 id="priorities">Priorities</h3>
<p>Give item $i$ with weight $w_i$ the priority $q_i = w_i / u_i$,
where $u_i$ is uniform in $(0, 1]$. Keep the $k$ items with the highest
priorities, and remember $\tau$, the $(k+1)$-th highest priority. Heavy
items get high priorities and are nearly always kept; light ones are
kept only when their random draw is small. Here are ten items with
$k = 4$:</p>
<img src="img/priorities.svg" alt="ten items with their priorities; the top four are kept and the fifth priority is the threshold" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The sample is f, a, e and c, and $\tau = 22.3$ is item j's
priority. Each sampled item stands for $\max(w_i, \tau)$: a and f
are heavier than $\tau$ and count as themselves, while e and c, with
weights $7$ and $12$, each stand for $22.3$, covering the light items
that were not kept. The estimated total is $109.6$, against a true
$118$.</p>

<h3 id="why-it-is-unbiased">Why It Is Unbiased</h3>
<p>Suppose the threshold is $20$ and an item weighs $5$. Its priority
beats the threshold one time in four, and then it counts as $20$. A
quarter of $20$ is $5$, so on average it counts exactly what it weighs.
An item that weighs $30$ is always kept and counts as $30$.</p>
<p>For the general case, fix item $i$ and pretend the other items' draws are known. Then
$i$ is kept exactly when its priority beats the $k$-th highest of the
others, call it $\tau'$, which happens with probability $\min(1, w_i /
\tau')$. When it is kept, $\tau$ equals $\tau'$, so its estimate is
$\max(w_i, \tau')$. The expected contribution is
$$ \min\!\left(1, \frac{w_i}{\tau'}\right) \cdot \max(w_i, \tau') = w_i. $$
Since this holds for every value of $\tau'$, it holds on average, and
adding over the items of any subset gives an unbiased estimate of its
total. Over $20{,}000$ runs on the test data, the mean estimate was
within $0.12\%$ of the truth.</p>
<p>The variance is the real selling point. On $10{,}000$ items with
heavy-tailed weights, estimating the total of every seventh item with
$k = 1{,}000$ gave a root-mean-square relative error of $5\%$; a uniform
sample of the same size, scaled up, gave $33\%$. Szegedy proved that
no other scheme with $k$ items does better than priority sampling with
$k + 1$.</p>
<p>In a stream, keep the $k + 1$ highest priorities in a min-heap; the
smallest of them is $\tau$. That is the same shape of algorithm as <a href="../weighted-reservoir/index.html">Weighted Reservoir Sampling</a>, with a different key and an estimator attached.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>priority_sample(stream, k) {
  heap <- empty min-heap on q
  for each item (key, w) {
    let q = w / uniform(0, 1]
    if size(heap) < k + 1 then push (key, w, q)
    else if q > min(heap).q then replace min with (key, w, q)
  }
  let tau = min(heap).q; remove it
  return each remaining item with estimate max(w, tau)
}

estimate(subset) = sum of estimates of the sampled items in the subset
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, $10{,}000$ flows get heavy-tailed byte counts. Each run draws
a new sample of $k$ flows and estimates the bytes of every seventh flow,
by priority sampling and by a uniform sample of the same size.</p>
'''
demo_js = ESC + r'''

let psItems = null;
function psData() {
    psItems = Array.from({ length: 10000 }, (_, i) => ({ key: i, w: Math.floor(1 / Math.pow(1 - Math.random(), 1 / 1.2)) }));
    psRun();
}
function psRun() {
    if (!psItems) return psData();
    const k = parseInt(document.getElementById('psk').value, 10), n = psItems.length, pred = key => key % 7 === 0;
    const truth = psItems.filter(it => pred(it.key)).reduce((s, it) => s + it.w, 0), total = psItems.reduce((s, it) => s + it.w, 0);
    const runs = 200, ep = [], eu = [];
    let shown = null, firstUniform = 0;
    for (let r = 0; r < runs; r++) {
        const res = prioritySampleStream(psItems, k); ep.push(subsetEstimate(res, pred) / truth - 1);
        if (!r) shown = res;
        const idx = new Set(); while (idx.size < k) idx.add(Math.floor(Math.random() * n));
        let s = 0; for (const i of idx) if (pred(i)) s += psItems[i].w; eu.push(s * n / k / truth - 1);
        if (!r) firstUniform = s * n / k;
    }
    const rms = a => Math.sqrt(a.reduce((s, x) => s + x * x, 0) / a.length), mean = a => a.reduce((s, x) => s + x, 0) / a.length;
    const heavy = psItems.slice().sort((a, b) => b.w - a.w).slice(0, 5).map(it => it.w.toLocaleString()).join(', ');
    document.getElementById('psout').innerHTML = '<p>Total ' + total.toLocaleString() + ' bytes; the five largest flows: ' + heavy + '. True bytes in every seventh flow: ' + truth.toLocaleString() + '.</p>' +
        '<table class="trace"><tr><th></th><th>first run</th><th>mean error</th><th>RMS error</th></tr>' +
        '<tr><td>priority sampling</td><td>' + Math.round(subsetEstimate(shown, pred)).toLocaleString() + '</td><td>' + (100 * mean(ep)).toFixed(1) + '%</td><td><b>' + (100 * rms(ep)).toFixed(1) + '%</b></td></tr>' +
        '<tr><td>uniform sample</td><td>' + Math.round(firstUniform).toLocaleString() + '</td><td>' + (100 * mean(eu)).toFixed(1) + '%</td><td><b>' + (100 * rms(eu)).toFixed(1) + '%</b></td></tr></table>' +
        '<p>Over ' + runs + ' runs with k = ' + k + '; threshold τ in the first run: ' + shown.tau.toFixed(1) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>k <select id="psk"><option>30</option><option selected>100</option><option>300</option><option>1000</option></select></label>
  <button onClick="psRun()">Sample</button>
  <button onClick="psData()">New flows</button>
  <div id="psout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1314690.1314696">Priority Sampling for Estimation of Arbitrary Subset Sums</a> - Duffield, Lund and Thorup (2007), the journal version with the variance analysis.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1132516.1132539">The DLT Priority Sampling Is Essentially Optimal</a> - Szegedy (STOC 2006).</li>',
]
page('priority-sampling/index.html', 'Priority Sampling', body, 'cores/priority-sampling.js', demo_js, demo_html, 'psData();', further)
