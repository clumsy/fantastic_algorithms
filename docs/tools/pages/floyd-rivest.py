import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>What is the median of a million numbers? You don't have to sort them
to find out. Look at ten thousand of them, picked at random, and you
already know almost exactly where it lies.</p>
<p>The Floyd-Rivest selection algorithm turns this into an exact answer.
It finds the $k$-th smallest of $n$ elements, for example the median,
with about $n + \min(k, n - k)$ comparisons on average. Quickselect
with a random pivot needs about $3.4n$ for the median, and no
algorithm can do with fewer than $1.5n$. Floyd and Rivest get close to
that limit with one idea: use a small random sample to guess, very
accurately, where the answer lies. I'm fond of it because the sample is
tiny, about $n^{2/3}$, yet it removes almost every element from
consideration in one pass.</p>

<h3 id="two-bracketing-elements">Two Bracketing Elements</h3>
<p>Quickselect splits around one pivot and continues on the side
holding position $k$, which on average still contains a large fraction
of the elements. Floyd-Rivest instead picks two pivots $u$ and $v$ that
are very likely to lie just below and just above the answer. A random
sample of $s$ elements tells where those are: the elements of rank
about $k \cdot s / n$ in the sample, moved apart by a few standard
deviations of the sampling error.</p>
<p>For the median of a million numbers, take a sample of $10{,}000$.
About $5{,}000$ of the sampled numbers lie below the median, give or
take $50$. So let $u$ be number $4{,}850$ of the sorted sample and $v$
number $5{,}150$, three such errors to either side. Each sampled number
stands for about $100$ of the original ones, so only about $30{,}000$
lie between $u$ and $v$. One pass has ruled out $97\%$.</p>
<img src="img/bracket.svg" alt="the elements in sorted order; two sampled elements u and v bracket the k-th element" style="display: block; width: 90%; margin: 2em auto;"/>
<p>One pass then sends each element to one of three groups. Those below
$u$ and above $v$ are only counted, and the search continues in the
middle group, which holds about $\sqrt{s}$ times $n / s$ elements, a
vanishing fraction of $n$ when $s \approx n^{2/3}$. Compare each
element first with the pivot on the larger side: for $k$ below the
middle, with $v$. The roughly $n - k$ elements above $v$ need no second
comparison, and only the remaining $k$ or so are also compared with $u$.
That is where $n + \min(k, n - k)$ comes from.</p>
<p>If the bracket misses, which happens with small probability, the
algorithm simply repeats on the side that holds the answer.</p>

<h3 id="the-classic-implementation">The Classic Implementation</h3>
<p>Algorithm 489, which Floyd and Rivest published alongside the
analysis, is shorter than this description. It never builds a
separate sample array. It takes the elements around position $k$ as the
sample, which is random if the input is, and calls itself on that
small range first. That puts a good pivot at position $k$. A normal
partition around that pivot then shrinks the range to the few elements
between it and the true answer. Inputs that might arrive in an
adversarial order should be shuffled first.</p>
<p>On $10^6$ random numbers, the demo's code found the median with
$1.65n$ comparisons, against $2.67n$ for quickselect with Hoare's
partition, and in about the same time, $15$ milliseconds in Node. A
full sort of a typed array took $71$. Comparisons matter most when they
are expensive: strings, records with long keys, or calls into user
code.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>select(a, left, right, k) {
  while right > left {
    if right - left > 600 {
      let n = right - left + 1, i = k - left + 1
      let s = 0.5 * n^(2/3), sd = 0.5 * sqrt(ln(n) * s * (n - s) / n) * sign(i - n/2)
      select(a, max(left, k - i*s/n + sd), min(right, k + (n-i)*s/n + sd), k)
    }
    partition a[left..right] around t = a[k], ending with t at index j
    if j <= k then left <- j + 1
    if k <= j then right <- j - 1
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can select the element of a given rank from $n$ random
numbers and compare comparisons and time with quickselect and a full
sort.</p>
'''
demo_js = ESC + r'''

function frGrowth() {
    growthChart(document.getElementById('frgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Float64Array.from({ length: n }, Math.random),
        copy: a => a.slice(),
        methods: [{ name: 'Floyd-Rivest', run: a => floydRivest(a, a.length >> 1), order: n => n },
                  { name: 'sort, then index', run: a => a.sort()[a.length >> 1], order: n => n * Math.log2(n) }],
        same: (a, b) => a === b });
}

function frRun() {
    const n = Math.max(10, Math.min(5000000, parseInt(document.getElementById('frn').value, 10) || 1000000));
    const frac = parseFloat(document.getElementById('frk').value), k = Math.min(n - 1, Math.floor(frac * n));
    const a = new Float64Array(n); for (let i = 0; i < n; i++) a[i] = Math.random();
    const s1 = { comparisons: 0 }, s2 = { comparisons: 0 };
    let b = a.slice(), t = performance.now(); const v1 = floydRivest(b, k, 0, n - 1, s1); const t1 = performance.now() - t;
    b = a.slice(); t = performance.now(); const v2 = quickselect(b, k, s2); const t2 = performance.now() - t;
    b = a.slice(); t = performance.now(); b.sort(); const t3 = performance.now() - t;
    const row = (name, c, ms, v) => '<tr><td>' + name + '</td><td>' + (c === null ? '—' : (c / n).toFixed(2) + 'n') + '</td><td>' + ms.toFixed(1) + ' ms</td><td>' + v.toFixed(6) + '</td></tr>';
    document.getElementById('frout').innerHTML = '<p>Rank k = ' + k.toLocaleString() + ' of n = ' + n.toLocaleString() + '. Floyd-Rivest target: n + min(k, n − k) = ' + ((n + Math.min(k, n - k)) / n).toFixed(2) + 'n.</p>' +
        '<table class="trace"><tr><th>method</th><th>comparisons</th><th>time</th><th>value</th></tr>' +
        row('Floyd-Rivest', s1.comparisons, t1, v1) + row('quickselect', s2.comparisons, t2, v2) + row('sort', null, t3, b[k]) + '</table>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>n <input type="number" id="frn" value="1000000" min="10" max="5000000" style="width: 8em;" /></label>
  <label>rank <select id="frk"><option value="0.5" selected>median</option><option value="0.25">lower quartile</option><option value="0.01">1st percentile</option><option value="0">minimum</option></select></label>
  <button onClick="frRun()">Select</button>
  <div id="frout"></div>
  <p>The growth chart times both methods on the median of n random numbers, at three sizes, in this browser.</p>
  <div id="frgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/360680.360691">Expected Time Bounds for Selection</a> - Floyd and Rivest (1975), the analysis.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/360680.360694">Algorithm 489: The Algorithm SELECT</a> - Floyd and Rivest (1975), the implementation used here.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Floyd%E2%80%93Rivest_algorithm">Floyd-Rivest algorithm</a> - Wikipedia.</li>',
]
page('floyd-rivest/index.html', 'Floyd-Rivest Selection', body, 'cores/floyd-rivest.js', demo_js, demo_html, 'frRun(); frGrowth();', further)
