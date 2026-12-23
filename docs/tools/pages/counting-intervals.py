import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Ask $20$ random people how long they slept last night, and sort the answers. Somewhere between
the $6$th and the $15$th lies the median of the whole country, and you will be right $96$ times
out of $100$. You don't need to know anything about sleep. It is the same calculation as with
$20$ coins.</p>
<p>This post describes confidence intervals that come from counting, with no assumption about the shape of the data:
two sorted sample values that bracket the true median, or any quantile, with a known probability; the "rule of
three" for an event never seen in $n$ trials; and, for a proportion, Edwin Wilson's interval of 1927 and the exact one
of Charles Clopper and Egon Pearson from 1934, which fix the textbook interval where it fails worst.</p>
<p>All of them rest
on the binomial distribution: how many of $n$ independent trials succeed. They answer questions such as "how slow is
the median request?", "how likely is a failure we have not seen in $3{,}000$ tests?" and "what share of users
clicked?", and they are exact or close to it even for small samples.</p>
<p>I like them because the hardest-looking cases,
an unknown distribution and zero observed events, turn out to be the easiest.</p>

<h3 id="quantiles-from-order-statistics">Quantiles from Order Statistics</h3>
<p>Sort a sample of $n$ values, $x_{(1)} \le \dots \le x_{(n)}$. Each value falls below the true median $m$ with
probability $\frac12$, independently, whatever the distribution, so the number $K$ of values below $m$ is binomial
with $n$ trials and probability $\frac12$. The $i$-th smallest value is below $m$ exactly when $K \ge i$, and the
$j$-th is above it exactly when $K < j$, so
$$P\big(x_{(i)} \le m \le x_{(j)}\big) = P(i \le K \le j - 1). \tag{1}$$
For $n = 20$, $P(K \le 5) = 0.0207$, so taking $i = 6$ and, by symmetry, $j = 15$ gives
$1 - 2 \cdot 0.0207 = 95.9\%$: the 6th and 15th smallest of any $20$ values bracket the median that often. The
same works for any quantile $q$ with probability $q$ in place of $\frac12$, which is how the $99$th percentile of
latencies gets an honest interval. The demo's code drew $20{,}000$ samples of $20$ from uniform, exponential and
Cauchy distributions, the last with no mean at all, and the bracket held $96.0\%$ of the time against (1)'s $95.9\%$.</p>

<h3 id="the-rule-of-three">The Rule of Three</h3>
<p>If an event has probability $p$ per trial, it fails to appear in $n$ independent trials with probability
$(1 - p)^n$. After seeing it zero times, the largest $p$ that is not ruled out at the $95\%$ level is the one with
$(1 - p)^n = 0.05$, so
$$p \le 1 - 0.05^{1/n} \approx \frac{-\ln 0.05}{n} \approx \frac{3}{n}, \tag{2}$$
using $\ln(1 - p) \approx -p$ for small $p$ and $-\ln 0.05 = 2.996$. No adverse reactions in $100$ patients means
the rate is below $1 - 0.05^{1/100} = 2.95\%$, and the rule of three says $3\%$; no crash in $3{,}000$ test runs
bounds the crash rate by $1$ in $1{,}000$. Hanley and Lippman-Hand made it popular in medicine in 1983 under the title
"If nothing goes wrong, is everything all right?".</p>

<h3 id="proportions">Proportions: Wald, Wilson, Clopper-Pearson</h3>
<p>The interval in most textbooks for $x$ successes in $n$ trials is Wald's, $\hat p \pm 1.96 \sqrt{\hat p (1 -
\hat p)/n}$ with $\hat p = x/n$. It plugs the estimate into the standard error, and near $0$ or $1$ that goes badly
wrong: with $x = 0$ the interval is $[0, 0]$, certainty from no information. Wilson instead keeps the unknown $p$ in
the standard error and solves $|\hat p - p| \le z \sqrt{p (1 - p) / n}$ for $p$, a quadratic whose two roots are
$$\frac{\hat p + \frac{z^2}{2n} \pm z \sqrt{\frac{\hat p (1 - \hat p)}{n} + \frac{z^2}{4n^2}}}{1 + \frac{z^2}{n}}, \tag{3}$$
with $z = 1.96$ for $95\%$. For $0$ of $20$, (3) gives $[0, 0.161]$.</p>
<p>Clopper and Pearson invert the exact binomial
test: the lower end is the $p$ at which $P(X \ge x) = 2.5\%$, the upper the $p$ at which $P(X \le x) = 2.5\%$, so its
coverage is never below $95\%$, at the price of being wider; for $0$ of $20$ it is $[0, 0.168]$. Coverage can be
computed exactly, summing the binomial probabilities of the $x$ whose interval contains $p$:</p>
<img src="img/coverage.svg" alt="exact coverage of nominal 95% intervals for n = 40 against the true p from 0 to 1: Wald in red drops below 80% near both ends and is mostly below 95%; Wilson in blue zigzags around 95%; Clopper-Pearson in green stays above 95%" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The zigzags come from $x$ being a whole number. For $n = 40$, averaged over $p$, Wald covers $89.4\%$, Wilson
$95.3\%$, and Clopper-Pearson never less than $95.2\%$; at $p = 0.02$ with $n = 50$, Wald covers only $63.5\%$, Wilson
$92.2\%$ and Clopper-Pearson $98.2\%$. Brown, Cai and DasGupta's 2001 survey recommends Wilson for most uses.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>median_interval(x sorted, n, alpha) {          # any continuous distribution
  i <- the largest i with P(K <= i - 1) <= alpha / 2,  K ~ binomial(n, 1/2)
  return (x[i], x[n + 1 - i])
}
zero_events_upper(n, alpha) = 1 - alpha ^ (1 / n)   # about 3 / n for alpha = 0.05
wilson(x, n, z) {
  p <- x / n; d <- 1 + z^2 / n
  c <- (p + z^2 / (2 * n)) / d
  h <- z * sqrt(p * (1 - p) / n + z^2 / (4 * n^2)) / d
  return (c - h, c + h)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter successes and trials to compare the three $95\%$ intervals for a proportion and their exact coverage at the
estimate, or a sample size to see which order statistics bracket the median.</p>
'''
demo_js = ESC + r'''

function ciRun() {
    const x = Math.max(0, Number(document.getElementById('cix').value) | 0), n = Math.max(1, Number(document.getElementById('cin').value) | 0), out = document.getElementById('ciout');
    if (x > n || n > 5000) { out.innerHTML = '<p style="color: red;">Need 0 ≤ successes ≤ trials ≤ 5000.</p>'; return; }
    const f = v => (100 * v).toFixed(2) + '%', I = [['Wald', wald(x, n)], ['Wilson', wilson(x, n)], ['Clopper-Pearson', clopperPearson(x, n)]];
    const p = Math.min(Math.max(x / n, 0.001), 0.999);
    let html = '<p>' + x + ' of ' + n + ' (' + f(x / n) + '):</p><ul>';
    for (const [name, [a, b]] of I) html += '<li>' + name + ': [' + f(Math.max(0, a)) + ', ' + f(Math.min(1, b)) + '], exact coverage if p were ' + f(p) + ': ' + f(exactCoverage((xx, nn) => ({ Wald: wald, Wilson: wilson, 'Clopper-Pearson': clopperPearson })[name](xx, nn), n, p)) + '</li>';
    html += '</ul>';
    if (x === 0) html += '<p>Zero events: the one-sided 95% upper bound is ' + f(zeroEventUpper(n)) + ', and the rule of three gives ' + f(3 / n) + '.</p>';
    const m = quantileInterval(Math.min(n, 1000));
    html += '<p>For a sample of ' + Math.min(n, 1000) + ' values, the median lies between the ' + m.lo + 'th and ' + m.hi + 'th smallest with probability ' + f(m.cover) + ', for any distribution.</p>';
    out.innerHTML = html;
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Successes <input id="cix" type="number" value="0" min="0" style="width: 5em" oninput="ciRun()"/></label>
  <label>Trials <input id="cin" type="number" value="20" min="1" style="width: 5em" oninput="ciRun()"/></label></p>
  <div id="ciout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1927.10502953">Probable Inference, the Law of Succession, and Statistical Inference</a> - Wilson (1927), Journal of the American Statistical Association.</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/26.4.404">The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial</a> - Clopper and Pearson (1934), Biometrika.</li>',
 '<li><a rel="external" href="https://doi.org/10.1001/jama.1983.03330370053031">If Nothing Goes Wrong, Is Everything All Right?</a> - Hanley and Lippman-Hand (1983), JAMA: the rule of three.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/ss/1009213286">Interval Estimation for a Binomial Proportion</a> - Brown, Cai and DasGupta (2001), Statistical Science: how badly Wald does.</li>',
]
page('counting-intervals/index.html', 'Confidence Intervals by Counting: Medians, Rare Events, Proportions', body, 'cores/counting-intervals.js', demo_js, demo_html, 'ciRun();', further)
