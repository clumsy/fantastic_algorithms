import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You flip a coin $100$ times and get $75$ heads. Is it a fair coin? The
more you know, the surer you can be. If you know only that the average is
$50$, the chance of $75$ or more is at most $2/3$, which says nothing. If you
also know the spread, it is at most $1/25$. If you know that the flips are
independent, it is less than one in $200{,}000$.</p>
<p>This post describes tail bounds, which say how unlikely a random
quantity is to land far from its mean, and amplification, which uses
them to make a randomised algorithm as reliable as you like by running
it several times. Markov's inequality needs only the mean, Chebyshev's
the variance, and the Chernoff and Hoeffding bounds independence, and
each step buys a much smaller bound.</p>
<p>Chebyshev published his inequality
in 1867, Herman Chernoff his bound in 1952 and Wassily Hoeffding his in
1963. Randomised algorithms on this site use exactly these steps.
<a href="../count-min/index.html">Count-Min Sketch</a> bounds one row's error by
Markov and takes the minimum over rows. <a href="../karger-min-cut/index.html">Karger's Min Cut</a>, <a href="../freivalds/index.html">Freivalds' Algorithm</a> and
<a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> repeat a test until
failure is negligible.</p>
<p>I like these bounds because each one is a single
line of algebra, and together they explain how a test that is often
wrong becomes one that is almost never wrong.</p>

<h3 id="three-bounds">Three Bounds</h3>
<ul>
<li><em>Markov</em>: for $X \ge 0$, $P(X \ge a) \le E[X] / a$. If more
than a fraction $\mu / a$ of the probability sat at or above $a$, the mean
would exceed $\mu$.</li>
<li><em>Chebyshev</em>: $P(|X - \mu| \ge k\sigma) \le 1 / k^2$. This is
Markov applied to $(X - \mu)^2$, whose mean is the variance. Only $1/4$ of
the probability can lie two standard deviations out.</li>
<li><em>Chernoff</em>: for a sum $X$ of independent $0/1$ variables with
mean $\mu$, $P(X \ge (1 + \delta)\mu) \le e^{-\mu\delta^2/(2 + \delta)}$.
<em>Hoeffding</em> gives the same shape for the mean of $n$ independent
values in $[0, 1]$: $P(|\bar X - \mu| \ge t) \le 2e^{-2nt^2}$. The proof is
Markov applied to $e^{\lambda X}$, which independence lets factor into a
product.</li>
</ul>
<p>Here is how good each one is for a binomial with $n = 1{,}000$ and
$p = 0.1$, mean $100$. Markov barely moves. Chebyshev falls like
$1/(a - \mu)^2$. Chernoff falls exponentially, like the truth, though it
starts off weaker than Chebyshev close to the mean. At twice the mean the
truth is $2.9 \times 10^{-21}$: Markov says $0.5$, Chebyshev $0.009$ and
Chernoff $3.3 \times 10^{-15}$:</p>
<img src="img/bounds.svg" alt="the probability that a binomial with n = 1,000 and p = 0.1 reaches at least a, for a from 100 to 200, on a log scale from 1 to 10 to the minus 20: the exact tail falls to 10 to the minus 20, the Chernoff bound to 10 to the minus 15, while Chebyshev stays near 10 to the minus 2 and Markov near 1" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="amplification">Amplification</h3>
<p>Repetition turns a weak guarantee into a strong one, and how depends
on the kind of error:</p>
<ul>
<li><em>One-sided error</em>: the algorithm is never wrong when it says
yes, and finds the answer with probability $p$. After $r$ independent
runs it has missed every time with probability $(1 - p)^r \le e^{-pr}$, so
$r = \ln(1/\varepsilon)/p$ runs reach failure $\varepsilon$. Karger's
contraction finds a given minimum cut with probability at least
$2/(n(n - 1))$, and $\binom{n}{2}\ln n$ runs make missing it unlikely.
Freivalds' test catches a wrong product with probability at least $1/2$
per round, so twenty rounds leave under one chance in a million.
Miller-Rabin catches a composite with probability at least $3/4$ per
base, so $k$ bases leave below $4^{-k}$.</li>
<li><em>Two-sided error</em>: each run is right with probability
$p &gt; 1/2$ but can be wrong either way. Take the majority of $r$ runs. It
is wrong only if at least half of the runs are wrong, a binomial tail that
Hoeffding bounds by $e^{-2r(p - 1/2)^2}$. With $p = 2/3$, $101$ runs are
wrong with probability $2.7 \times 10^{-4}$.</li>
<li><em>Estimates</em>: if Chebyshev shows that one estimate is within
the target with probability $3/4$, the median of $r$ independent copies is
outside only if half of them are. That is again exponentially unlikely,
the <em>median trick</em>. <a href="../count-sketch/index.html">AMS and Count Sketch</a> uses it. Count-min needs only the minimum,
because its errors all go the same way.</li>
</ul>
<p>The demo's code checked every bound against exact binomial tails, and
the exact tail against simulation. A Karger-style success probability of
$2/90$ needed $308$ repetitions for failure $10^{-3}$. The median trick
raised a noisy estimate's chance of landing within $0.25$ of the truth
from $57\%$ with one copy to $95\%$ with nine and $100\%$ with thirty-one.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>markov(mean, a)        = mean / a                  # X >= 0
chebyshev(k)           = 1 / k^2                    # |X - mean| >= k sd
chernoff(mu, delta)    = exp(-mu * delta^2 / (2 + delta))   # X >= (1 + delta) mu

one_sided(run, p, eps) { repeat ln(1/eps) / p times: if run() succeeds: return it }
two_sided(run, r)      = majority of r runs        # wrong with prob <= exp(-2 r (p - 1/2)^2)
median_trick(est, r)   = median of r independent estimates
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can compare the three bounds with the exact tail of a
binomial, and see how fast repetition, majority votes and medians drive
down the chance of failure.</p>
'''
demo_js = ESC + r'''

function tbBounds() {
    const n = Math.floor(+document.getElementById('tbn').value), p = +document.getElementById('tbp').value, a = +document.getElementById('tba').value, out = document.getElementById('tbout');
    if (!(n >= 1 && n <= 100000) || !(p > 0 && p < 1) || !(a > n * p && a <= n)) { out.textContent = 'Use 1 ≤ n ≤ 100,000, 0 < p < 1 and a threshold above the mean n p and at most n.'; return; }
    const mu = n * p, sd = Math.sqrt(n * p * (1 - p)), f = x => x < 1e-3 ? x.toExponential(2) : x.toFixed(4);
    out.innerHTML = 'Binomial with mean ' + +mu.toFixed(2) + ' and standard deviation ' + sd.toFixed(2) + '; P(X ≥ ' + a + '):<br/>exact ' + f(binomialTail(n, p, a)) + '<br/>Markov ' + f(markov(mu, a)) + '<br/>Chebyshev ' + f(chebyshev(sd, (a - mu) / sd)) + ' (' + ((a - mu) / sd).toFixed(2) + ' standard deviations out)<br/>Chernoff ' + f(chernoffUpper(mu, a / mu - 1));
}
function tbAmplify() {
    const p = +document.getElementById('tbsp').value, r = Math.floor(+document.getElementById('tbr').value), out = document.getElementById('tbaout');
    if (!(p > 0 && p < 1) || !(r >= 1 && r <= 100000)) { out.textContent = 'Use 0 < p < 1 and 1 ≤ r ≤ 100,000.'; return; }
    const f = x => x < 1e-3 ? x.toExponential(2) : x.toFixed(4);
    let s = 'One-sided, success ' + p + ' per run: all ' + r + ' runs fail with probability ' + f(repeatFailure(p, r)) + '; ' + repeatsNeeded(p, 1e-6).toLocaleString('en-US') + ' runs reach one in a million.';
    if (p > 0.5) s += '<br/>Two-sided, right ' + p + ' of the time: the majority of ' + r + ' runs is wrong with probability ' + f(majorityFailure(p, r)) + ' (Hoeffding: at most ' + f(Math.exp(-2 * r * (p - 0.5) ** 2)) + ').';
    else s += '<br/>A majority vote needs p above 1/2.';
    out.innerHTML = s;
}
function tbMedian() {
    const rates = [1, 3, 9, 31].map(r => { let good = 0; for (let t = 0; t < 2000; t++) if (medianTrial(noisyMean, r, 1, 0.25, Math.random)) good++; return r + ' cop' + (r === 1 ? 'y' : 'ies') + ': ' + (good / 20).toFixed(1) + '%'; });
    document.getElementById('tbmout').textContent = 'Within 0.25 of the true mean 1, over 2,000 trials each — ' + rates.join(', ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>n <input id="tbn" size="6" value="1000"/></label>
  <label>p <input id="tbp" size="5" value="0.1"/></label>
  <label>threshold a <input id="tba" size="5" value="150"/></label>
  <button onClick="tbBounds()">Compare bounds</button>
  <p id="tbout"></p>
  <label>success per run <input id="tbsp" size="5" value="0.6667"/></label>
  <label>runs <input id="tbr" size="5" value="101"/></label>
  <button onClick="tbAmplify()">Amplify</button>
  <p id="tbaout"></p>
  <button onClick="tbMedian()">Median trick</button>
  <p id="tbmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1214/aoms/1177729330">A Measure of Asymptotic Efficiency for Tests of a Hypothesis Based on the Sum of Observations</a> - Chernoff (1952).</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1963.10500830">Probability Inequalities for Sums of Bounded Random Variables</a> - Hoeffding (1963).</li>',
 '<li>Probability and Computing - Mitzenmacher and Upfal (second edition 2017), chapters 3 and 4, Markov, Chebyshev, Chernoff and the median trick.</li>',
]
page('tail-bounds/index.html', 'Tail Bounds and Amplification', body, 'cores/tail-bounds.js', demo_js, demo_html, 'tbBounds(); tbAmplify();', further)
