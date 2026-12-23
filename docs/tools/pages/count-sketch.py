import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A hundred people grab a rope, and each pulls left or right as a coin
decides. Most of the pulling cancels, and the rope feels the strength of
about ten people, not of a hundred. If your own team always pulls the
same way, you can still feel it through the noise.</p>
<p>The AMS "tug of war" sketch and its descendant, the Count Sketch,
count like that. Both summarise a stream in a small table of counters
to which every item adds a random sign, plus or minus one. The AMS
sketch estimates the sum of squared frequencies, a measure of how
skewed a stream is, and Count Sketch estimates the count of any single
item. Unlike <a href="../count-min/index.html">Count-Min Sketch</a>, the
estimates are unbiased and handle deletions, and their error depends on
the sum of squared counts instead of the length of the stream. I'm fond
of it because random signs make collisions cancel instead of pile
up.</p>

<h3 id="random-signs">Random Signs</h3>
<p>Say kiwi appears $4$ times, apple $6$ times and fig $3$ times, and
all three share one counter. Kiwi's own $4$ always count in full. Apple
and fig are added or taken away at random, so the reading for kiwi is
$4 \pm 6 \pm 3$: that's $13$, $7$, $1$ or $-5$, each equally likely. A
single reading can be far off, but their average is exactly $4$.</p>
<p>In general, give every item $x$ a random sign $s(x) = \pm 1$ and keep one
counter $Z = \sum_x s(x) f_x$, where $f_x$ is the count of $x$. Then
$s(x) Z = f_x + \sum_{y \neq x} s(x) s(y) f_y$, and each term of the
sum is equally likely to be positive or negative, so on average
$s(x) Z$ is exactly $f_x$. Squaring works the same way:
$$ Z^2 = \sum_x f_x^2 + \sum_{x \neq y} s(x) s(y) f_x f_y, $$
and the cross terms average to zero, so $Z^2$ is an unbiased estimate
of $F_2 = \sum_x f_x^2$. That is the AMS sketch of Alon, Matias and
Szegedy. Averaging several independent counters reduces the variance,
and a median of averages turns it into a high-probability bound.</p>

<h3 id="count-sketch">Count Sketch</h3>
<p>One counter mixes every item in the stream. Count Sketch splits
them into $w$ buckets per row, chosen by a hash, so an item only
collides with the items in its own bucket. Each of $d$ rows has its own
bucket and sign hashes, and the estimate for $x$ is the median over
the rows of sign times counter. Here is a stream of seven fruits in
$3$ rows of $8$ counters, and the estimate for kiwi (red):</p>
<img src="img/sketch.svg" alt="three rows of eight signed counters; the estimate for kiwi is the median of 3, 4 and 4" style="display: block; width: 85%; margin: 2em auto;"/>
<p>In row $1$, kiwi shares its bucket with items that pushed the counter
to $-3$, and its sign there is negative, so the row reads $+3$, one
short. The other rows read $+4$, and the median is $4$, the true
count.</p>
<p>The two sketches err differently. A count-min row can only
overestimate, by $N / w$ on average, where $N$ is the length of the
stream. A Count Sketch row errs in both directions with a standard
deviation of about $\sqrt{F_2 / w}$. Neither bound is always smaller,
and they scale differently: halving count-min's error takes twice the
width, halving Count Sketch's takes four times. In practice the
medians of signed counters are close for most items, because the
collisions cancel. On the demo's stream of $20{,}000$ items, where item
$i$ appears $50{,}000 / i$ times, $5$ rows of $512$ counters gave a mean
absolute error of $102$ for Count Sketch against $327$ for count-min,
even though $\sqrt{F_2/w} = 2{,}834$ exceeds $N/w = 1{,}025$ there.</p>
<p>In the demo's test, a Zipf-like stream of $5{,}000$ items in the
same table had a worst point error of $2{,}871$, under $3\sqrt{F_2/w} =
3{,}400$, and the median of the rows' sums of squares estimated $F_2$
within $0.9\%$. Because items are only ever added with a sign, a
negative count removes them again exactly.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(x, c) {
  for row i in 1 .. d: counter[i][h_i(x)] += s_i(x) * c
}

estimate(x) = median over i of s_i(x) * counter[i][h_i(x)]

second_moment() = median over i of (sum of counter[i][b]^2 over buckets b)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can sketch a skewed stream, where item $i$ appears about
$1/i$ as often as item $1$, and compare Count Sketch with a count-min
sketch of the same size and hashes.</p>
'''
demo_js = ESC + r'''

function csRun() {
    const d = parseInt(document.getElementById('csd').value, 10), w = parseInt(document.getElementById('csw').value, 10);
    const m = 20000, top = 50000, counts = [];
    let N = 0, F2 = 0;
    for (let i = 1; i <= m; i++) { const c = Math.max(1, Math.round(top / i)); counts.push(['item' + i, c]); N += c; F2 += c * c; }
    const cs = new CountSketch(d, w, 1 + Math.floor(Math.random() * 1e6));
    const cm = Array.from({ length: d }, () => new Float64Array(w));
    for (const [k, c] of counts) { cs.add(k, c); for (let i = 0; i < d; i++) cm[i][cs.cell(i, k)[0]] += c; }
    const cmEst = k => Math.min(...cm.map((row, i) => row[cs.cell(i, k)[0]]));
    const show = [1, 2, 5, 10, 100, 1000, 5000, 20000];
    let rows = '', errCS = 0, errCM = 0;
    for (const [k, c] of counts) { errCS += Math.abs(cs.estimate(k) - c); errCM += Math.abs(cmEst(k) - c); }
    for (const i of show) { const [k, c] = counts[i - 1], a = cs.estimate(k), b = cmEst(k); rows += '<tr><td>' + k + '</td><td>' + c.toLocaleString() + '</td><td>' + a.toLocaleString() + '</td><td>' + b.toLocaleString() + '</td></tr>'; }
    const f2 = cs.secondMoment();
    document.getElementById('csout').innerHTML = '<p>' + m.toLocaleString() + ' distinct items, ' + N.toLocaleString() + ' in total, in ' + d + ' × ' + w + ' counters.</p>' +
        '<table class="trace"><tr><th>item</th><th>true count</th><th>Count Sketch</th><th>count-min</th></tr>' + rows + '</table>' +
        '<p>Mean absolute error over all items: Count Sketch ' + (errCS / m).toFixed(1) + ', count-min ' + (errCM / m).toFixed(1) + '. Scale: √(F₂/w) = ' + Math.sqrt(F2 / w).toFixed(0) + ', N/w = ' + (N / w).toFixed(0) + '.</p>' +
        '<p>Sum of squared counts F₂: estimate ' + f2.toExponential(4) + ', true ' + F2.toExponential(4) + ' (' + (100 * (f2 / F2 - 1)).toFixed(1) + '%).</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>rows <select id="csd"><option>3</option><option selected>5</option><option>7</option></select></label>
  <label>width <select id="csw"><option>128</option><option selected>512</option><option>2048</option></select></label>
  <button onClick="csRun()">Sketch a new stream</button>
  <div id="csout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1006/jcss.1997.1545">The Space Complexity of Approximating the Frequency Moments</a> - Alon, Matias and Szegedy (1999), the tug-of-war sketch.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0304-3975(03)00400-6">Finding Frequent Items in Data Streams</a> - Charikar, Chen and Farach-Colton (2004), Count Sketch.</li>',
]
page('count-sketch/index.html', 'AMS and Count Sketch', body, 'cores/count-sketch.js', demo_js, demo_html, 'csRun();', further)
