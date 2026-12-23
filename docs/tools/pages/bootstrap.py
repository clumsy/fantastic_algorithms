import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have asked $30$ people for their income and worked out the median. How far could it be
off? You would have to ask $30$ others, again and again, but you have only these. So write
their numbers on slips, put them in a hat, and draw $30$ times, putting each slip back. Work
out the median. Do it a thousand times, and you see how much it varies.</p>
<p>This post describes the bootstrap, Bradley Efron's 1979 method for measuring how much a statistic would change if
the data were collected again. It draws new samples from the one sample there is, $n$ values with replacement,
recomputes the statistic on each, and reads the standard error or a confidence interval off the spread of the results.</p>
<p>It works for the median, a correlation, a ratio of means, the area under a curve or the output of a whole pipeline,
none of which has a simple formula for its uncertainty, and so it is how A/B tests report intervals for
complicated metrics, how machine-learning scores get error bars, and how biologists rate the branches of an
evolutionary tree.</p>
<p>I like it because it seems to get something from nothing, and then mostly works.</p>

<h3 id="the-plug-in-idea">The Plug-In Idea</h3>
<p>A statistic $\hat\theta$ computed from $n$ values drawn from an unknown distribution $F$ varies from sample to
sample, and that variation is what an interval must capture. The bootstrap replaces $F$ by the sample itself, the
distribution that puts probability $1/n$ on each observed value, and draws from it instead: a <em>resample</em> of
$n$ values with replacement, in which some values appear twice and about $1/e \approx 37\%$ of them not at all.
The statistic of each of $B$ resamples gives $\hat\theta^*_1, \dots, \hat\theta^*_B$, and their spread around
$\hat\theta$ estimates the spread of $\hat\theta$ around $\theta$.</p>
<p>For the mean of $100$ exponential values the
demo's code got a bootstrap standard error of $0.0961$ where the formula $s/\sqrt n$ gives $0.0960$. A few thousand
resamples are usually enough for intervals; the remaining error comes from the one real sample, not from $B$.</p>

<h3 id="intervals">Two Intervals</h3>
<p>The <em>percentile interval</em> takes the middle $1 - \alpha$ of the bootstrap values directly,
$$\big[\, q^*_{\alpha/2},\ q^*_{1 - \alpha/2} \,\big], \tag{1}$$
where $q^*_p$ is the $p$-quantile of $\hat\theta^*_1, \dots, \hat\theta^*_B$. The <em>basic interval</em> instead
treats $\hat\theta^* - \hat\theta$ as a stand-in for the error $\hat\theta - \theta$ and solves for $\theta$:
$$\big[\, 2\hat\theta - q^*_{1 - \alpha/2},\ 2\hat\theta - q^*_{\alpha/2} \,\big]. \tag{2}$$
The two agree when the bootstrap values are symmetric around $\hat\theta$. Below, one sample of $30$ values from an
exponential distribution has median $0.59$; its $2{,}000$ bootstrap medians give the $95\%$ percentile interval
$[0.35, 1.09]$, which contains the true median $\ln 2 \approx 0.69$. The bootstrap distribution is lumpy, because the
median of a resample can only be one of the $30$ values or the midpoint of two:</p>
<img src="img/hist.svg" alt="top: 30 grey dots, the sample, from 0 to about 1.5. Bottom: a lumpy histogram of 2,000 bootstrap medians, most between 0.35 and 1.09 in red, with dashed red lines at 0.35 and 1.09 and a blue line at the true median ln 2 = 0.69" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="where-it-fails">How Well It Works, and Where It Fails</h3>
<p>The guarantee is only approximate and improves with $n$. Over $400$ samples of $30$ exponential values, the $95\%$
percentile interval for the mean contained the true mean $91.3\%$ of the time, against $90.0\%$ for the textbook $t$
interval; for the median, $93.8\%$. Skewed data make both bootstrap intervals too short on the long side, and Efron's
BCa interval of 1987 corrects for bias and skewness with two extra constants.</p>
<p>The bootstrap fails outright when the
statistic depends on the extremes. For the maximum of $30$ values from the uniform distribution on $[0, 1]$, every
resample's maximum is at most the sample's, which is below $1$, so the percentile interval (1) never contains the
true maximum: it covered none of $300$ samples, while the basic interval (2) covered $86.3\%$. Bickel and
Freedman worked out in 1981 when the bootstrap is reliable, roughly for smooth statistics such as means and their
functions. And resampling single values assumes they are independent; time series need blocks of consecutive
values resampled together.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>bootstrap_interval(x[1..n], stat, B, alpha) {
  for b in 1 .. B {
    y <- n values drawn from x with replacement
    t[b] <- stat(y)
  }
  sort t
  return (t at quantile alpha / 2, t at quantile 1 - alpha / 2)   # percentile
}
basic interval: (2 * stat(x) - upper, 2 * stat(x) - lower)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a sample from the chosen distribution, the histogram of its bootstrap statistics and both $95\%$ intervals;
the true value is in blue. "Repeat" draws $200$ samples and counts how often each interval contains it.</p>
'''
demo_js = ESC + r'''

const BS_DIST = { exponential: [() => -Math.log(1 - Math.random()), { mean: 1, median: Math.LN2, maximum: Infinity }],
                  uniform: [() => Math.random(), { mean: 0.5, median: 0.5, maximum: 1 }],
                  normal: [() => Math.sqrt(-2 * Math.log(1 - Math.random())) * Math.cos(2 * Math.PI * Math.random()), { mean: 0, median: 0, maximum: Infinity }] };
const BS_STAT = { mean, median, maximum };
function bsOpts() { return { d: document.getElementById('bsd').value, s: document.getElementById('bss').value, n: Number(document.getElementById('bsn').value) }; }
function bsOnce() {
    const { d, s, n } = bsOpts(), gen = BS_DIST[d][0], stat = BS_STAT[s], truth = BS_DIST[d][1][s];
    const a = Array.from({ length: n }, gen), boot = bootstrap(a, stat, 2000), est = stat(a);
    const P = percentileInterval(boot), Bi = basicInterval(est, boot), s2 = boot.slice().sort((x, y) => x - y);
    const lo = Math.min(s2[0], Bi[0], isFinite(truth) ? truth : s2[0]), hi = Math.max(s2[s2.length - 1], Bi[1], isFinite(truth) ? truth : s2[0]), X = v => 20 + 340 * (v - lo) / (hi - lo || 1);
    const bins = new Array(50).fill(0); boot.forEach(v => bins[Math.min(49, Math.floor((v - lo) / (hi - lo || 1) * 50))]++);
    const top = Math.max(...bins);
    let svg = '<svg viewBox="0 0 380 210" width="380" height="210" xmlns="http://www.w3.org/2000/svg">';
    bins.forEach((c, i) => svg += '<rect x="' + (20 + i * 6.8).toFixed(1) + '" y="' + (170 - 130 * c / top).toFixed(1) + '" width="5.8" height="' + (130 * c / top).toFixed(1) + '" fill="#eeeeee" stroke="gray" stroke-width="0.5"/>');
    const mark = (v, col, y, t) => svg += '<line x1="' + X(v).toFixed(1) + '" y1="' + y + '" x2="' + X(v).toFixed(1) + '" y2="172" stroke="' + col + '" stroke-dasharray="4,3"/><text x="' + X(v).toFixed(1) + '" y="' + (y - 3) + '" font-size="11" text-anchor="middle" fill="' + col + '">' + t + '</text>';
    mark(P[0], 'red', 30, 'pct'); mark(P[1], 'red', 30, 'pct'); mark(Bi[0], 'darkgreen', 50, 'basic'); mark(Bi[1], 'darkgreen', 50, 'basic');
    if (isFinite(truth)) svg += '<line x1="' + X(truth).toFixed(1) + '" y1="20" x2="' + X(truth).toFixed(1) + '" y2="172" stroke="blue" stroke-width="2"/>';
    svg += '<line x1="20" y1="172" x2="360" y2="172" stroke="black"/><text x="20" y="190" font-size="11">' + lo.toFixed(2) + '</text><text x="360" y="190" font-size="11" text-anchor="end">' + hi.toFixed(2) + '</text>';
    document.getElementById('bsfig').innerHTML = svg + '</svg>';
    document.getElementById('bsout').textContent = s + ' of the sample: ' + est.toFixed(3) + '; percentile interval [' + P[0].toFixed(3) + ', ' + P[1].toFixed(3) + '], basic [' + Bi[0].toFixed(3) + ', ' + Bi[1].toFixed(3) + ']' + (isFinite(truth) ? '; true value ' + truth.toFixed(3) + '.' : '; this distribution has no finite maximum.');
}
function bsRepeat() {
    const { d, s, n } = bsOpts(), gen = BS_DIST[d][0], stat = BS_STAT[s], truth = BS_DIST[d][1][s];
    if (!isFinite(truth)) { document.getElementById('bsout').textContent = 'No finite true value to cover here.'; return; }
    let p = 0, b = 0;
    for (let t = 0; t < 200; t++) { const a = Array.from({ length: n }, gen), boot = bootstrap(a, stat, 500), P = percentileInterval(boot), Bi = basicInterval(stat(a), boot); if (P[0] <= truth && truth <= P[1]) p++; if (Bi[0] <= truth && truth <= Bi[1]) b++; }
    document.getElementById('bsout').textContent = 'Of 200 samples of ' + n + ', the 95% percentile interval contained the true ' + s + ' ' + (p / 2).toFixed(1) + '% of the time, the basic interval ' + (b / 2).toFixed(1) + '%.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Data <select id="bsd" onchange="bsOnce()"><option>exponential</option><option selected>uniform</option><option>normal</option></select></label>
  <label>Statistic <select id="bss" onchange="bsOnce()"><option>mean</option><option selected>median</option><option>maximum</option></select></label>
  <label>n <select id="bsn" onchange="bsOnce()"><option>10</option><option selected>30</option><option>100</option></select></label>
  <button onClick="bsOnce()">New sample</button> <button onClick="bsRepeat()">Repeat 200 times</button></p>
  <div id="bsfig"></div>
  <p id="bsout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1214/aos/1176344552">Bootstrap Methods: Another Look at the Jackknife</a> - Efron (1979), Annals of Statistics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aos/1176345637">Some Asymptotic Theory for the Bootstrap</a> - Bickel and Freedman (1981), Annals of Statistics: when it works.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1987.10478410">Better Bootstrap Confidence Intervals</a> - Efron (1987), Journal of the American Statistical Association: the BCa interval.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-1-4899-4541-9">An Introduction to the Bootstrap</a> - Efron and Tibshirani (1993), the standard book.</li>',
]
page('bootstrap/index.html', 'Bootstrap: Confidence Intervals by Resampling', body, 'cores/bootstrap.js', demo_js, demo_html, 'bsOnce();', further)
