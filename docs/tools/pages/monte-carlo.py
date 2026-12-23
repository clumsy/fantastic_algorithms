import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How much of a map is water? Close your eyes and throw $100$ darts at it.
If $30$ land in water, it is about $30\%$, give or take $5\%$. With
$10{,}000$ darts it is give or take half a percent. A hundred times the work
for ten times the precision: that is the whole law.</p>
<p>This post describes Monte Carlo estimation: computing an average, an
integral or a probability by sampling at random and taking the mean. The
law of large numbers says the mean converges to the true value, and the
central limit theorem says how fast. The error is about $\sigma / \sqrt{n}$
for $n$ samples, whatever the dimension, so each extra decimal digit
costs a hundred times more samples.</p>
<p>Stanislaw Ulam and John von Neumann
named the method in 1946 at Los Alamos, after the casino, and Nicholas
Metropolis and Ulam published it in 1949.</p>
<p>Many posts on this site
estimate something this way and quote its error. The <a href="../minhash/index.html">MinHash and LSH</a> estimate of a Jaccard
similarity has standard deviation $\sqrt{J(1 - J)/k}$, a
<a href="../hyperloglog/index.html">HyperLogLog</a>'s error is
$1.04 / \sqrt m$, <a href="../metropolis-hastings/index.html">Metropolis-Hastings</a>
averages along a random walk, and <a href="../low-discrepancy/index.html">Low-Discrepancy Sequences</a> exist to beat $1/\sqrt n$. I like it because one formula
for the error tells you in advance how much work an answer will cost.</p>

<h3 id="the-mean-and-its-error">The Mean and Its Error</h3>
<p>To estimate $\mu = E[f(X)]$, draw $X_1, \ldots, X_n$ independently and
take $\bar f = \frac1n \sum f(X_i)$. It is <em>unbiased</em>: its
expectation is $\mu$.</p>
<p>Variances of independent terms add, so
$\text{Var}(\sum f(X_i)) = n\sigma^2$ and $\text{Var}(\bar f) = \sigma^2 / n$.
The spread of the estimate, its <em>standard error</em>, is
$\sigma / \sqrt n$.</p>
<p>The central limit theorem adds that for large $n$ the
error is close to normally distributed. So
$\bar f \pm 1.96\, s / \sqrt n$, with $s$ the sample standard deviation,
is a $95\%$ confidence interval: it contains $\mu$ in $95\%$ of runs.
<a href="../welford/index.html">Welford's Algorithm</a> keeps $\bar f$ and
$s$ in one pass.</p>
<p>For $\pi$, throw points into the unit square and count the fraction
inside the quarter circle, which is $\pi / 4$. Five runs of $100{,}000$
points each wander a lot at first and then settle inside the band that
the formula predicts. About one run in twenty spends time outside it, as
a $95\%$ band should allow:</p>
<img src="img/funnel.svg" alt="five running estimates of pi from random points, from 10 to 100,000 points on a log scale, inside a shaded funnel pi plus or minus 1.96 sigma over root n that narrows tenfold for every hundredfold increase in points" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The rate does not depend on the dimension, which is why Monte Carlo
wins for integrals over many variables, where grids need
exponentially many points. It also needs only a way to sample, not a
formula. That is how <a href="../monte-carlo-tree-search/index.html">Monte Carlo Tree Search</a> rates a move by the mean result of random
playouts, and its $c\sqrt{\ln N / n}$ bonus is a confidence width of
exactly this shape. <a href="../morris-counter/index.html">Morris Counters</a> are unbiased estimators too, and averaging several cuts its
variance in the same way.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Georges-Louis Leclerc, Comte de Buffon, estimated $\pi$ with a floor
and needles, without counting points in a circle. Drop needles as long as
the floorboards are wide. A needle crosses a crack with probability
$2/\pi$, because its chance of crossing grows with the sine of its angle,
and the average of $|\sin|$ over a half-turn is $2/\pi$. So
$\pi \approx 2 \cdot \text{drops} / \text{crossings}$. The error behaves like
any Monte Carlo error. Forty needles gave $3.20$, and the demo's code needed
$100{,}000$ drops for $3.136$, about two correct digits. In 1901 Mario
Lazzarini reported $355/113$, correct to six decimals, from $3{,}408$ drops.
That is far more accurate than $\sigma / \sqrt n$ allows, which is how
historians know that he stopped at a lucky moment:</p>
<img src="img/buffon.svg" alt="forty needles on a floor of five boards: the 25 that cross a crack are red and the 15 that do not are blue; 2 times 40 over 25 is 3.20, and 100,000 simulated drops give 3.136" style="display: block; width: 85%; margin: 2em auto;"/>

<h3 id="beating-one-over-root-n">Beating 1/√n</h3>
<p>The $\sqrt n$ cannot be avoided with independent samples, but $\sigma$
can be made smaller:</p>
<ul>
<li><em>Antithetic pairs</em>: use $u$ and $1 - u$ together. For a monotone
$f$ the two errors tend to cancel. For $\int_0^1 e^x\,dx$ the demo's code
got $30$ times less variance per evaluation.</li>
<li><em>Control variates</em>: subtract $c\,(g(u) - E[g])$ for a function
$g$ whose mean is known and which tracks $f$. With $g(u) = 1 + u$ the same
integral had $61$ times less variance.</li>
<li><em>Importance sampling</em>: sample where the contributions are and
reweight by the ratio of densities. A rare event such as $P(Z &gt; 4)
\approx 3.2 \times 10^{-5}$ for a standard normal $Z$ gives about one hit
in $10{,}000$ plain samples. Sampling from a normal shifted to $4$ and
reweighting each sample by $e^{8 - 4x}$ estimated it to within $2\%$ from
those $10{,}000$.</li>
<li><em>Quasi-random points</em>: replace independent samples by
low-discrepancy sequences, which spread out evenly and give errors closer
to $1/n$ for smooth integrands in low dimensions.</li>
</ul>

<h3 id="when-it-fails">When It Fails</h3>
<p>Everything above assumes a finite variance. For the Cauchy distribution
the mean of $n$ samples has exactly the same distribution as one sample,
so averaging does nothing. In the demo's code the middle half of the
means was $2.4$ wide for $n = 10$ and still $1.9$ wide for $n = 1{,}000$.
Heavy tails are common in practice: file sizes, network flows and
incomes. A few huge samples dominate the mean and the sample variance
underestimates the truth, which is why
<a href="../priority-sampling/index.html">Priority Sampling</a> samples
large items with certainty. Samples that are not independent, such as
the steps of a Markov chain, have a larger error than $\sigma / \sqrt n$,
and confidence intervals must use the effective number of independent
samples.</p>
<p>The demo's code checked these claims. One hundred times more samples cut
the standard error by $10.02$ times. $95\%$ intervals for
$\int_0^1 x^2\,dx$ contained $1/3$ in $94.8\%$ of $2{,}000$ runs. The
variance reductions and the rare-event estimate are the figures quoted
above.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>estimate(sample, n) {
  mean <- 0; m2 <- 0
  for k in 1..n {                    # Welford: one pass, no stored samples
    x <- sample()
    d <- x - mean; mean <- mean + d / k; m2 <- m2 + d * (x - mean)
  }
  se <- sqrt(m2 / (n - 1)) / sqrt(n)
  return mean, [mean - 1.96 * se, mean + 1.96 * se]   # 95% interval
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can estimate $\pi$ with any number of points and see the
interval shrink, check how often $95\%$ intervals cover the truth, and
compare plain sampling with the variance reductions on
$\int_0^1 e^x\,dx = e - 1$.</p>
'''
demo_js = ESC + r'''

let mcSeed = 1;
function mcPi() {
    const n = Math.max(10, Math.min(1e7, Math.floor(+document.getElementById('mcn').value) || 10)), rng = makeRng(mcSeed++), W = 260;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" xmlns="http://www.w3.org/2000/svg"><rect x="0" y="0" width="' + W + '" height="' + W + '" fill="none" stroke="gray"/>';
    let mean = 0, m2 = 0;
    for (let k = 1; k <= n; k++) {
        const x = rng(), y = rng(), v = x * x + y * y <= 1 ? 4 : 0, d = v - mean; mean += d / k; m2 += d * (v - mean);
        if (k <= 3000) svg += '<circle cx="' + (x * W).toFixed(1) + '" cy="' + ((1 - y) * W).toFixed(1) + '" r="1.3" fill="' + (v ? 'blue' : 'red') + '" fill-opacity="0.6"/>';
    }
    const se = Math.sqrt(m2 / (n - 1)) / Math.sqrt(n);
    document.getElementById('mcfig').innerHTML = svg + '<path d="M0,0 A' + W + ',' + W + ' 0 0 1 ' + W + ',' + W + '" fill="none" stroke="blue" stroke-width="1.5"/></svg>';
    document.getElementById('mcout').textContent = n.toLocaleString('en-US') + ' points' + (n > 3000 ? ' (3,000 drawn)' : '') + ': π ≈ ' + mean.toFixed(5) + ' ± ' + (1.96 * se).toFixed(5) + ' (95%), error ' + (mean - Math.PI).toExponential(2) + '. The interval ' + (Math.abs(mean - Math.PI) <= 1.96 * se ? 'contains' : 'misses') + ' π; ten times more points would make it about √10 ≈ 3.2 times narrower.';
}
function mcCover() {
    const runs = 1000, n = Math.max(5, Math.min(5000, Math.floor(+document.getElementById('mccn').value) || 5));
    let hit = 0;
    for (let t = 0; t < runs; t++) { const e = estimate(integralSample(x => x * x), n, makeRng(mcSeed++)); if (e.lo <= 1 / 3 && 1 / 3 <= e.hi) hit++; }
    document.getElementById('mccout').textContent = 'Of ' + runs + ' independent estimates of ∫x² dx = 1/3 from ' + n + ' samples each, ' + hit + ' (' + (hit / 10).toFixed(1) + '%) of the 95% intervals contained 1/3.';
}
function mcReduce() {
    const n = 10000, f = Math.exp, truth = Math.E - 1, seed = mcSeed++;
    const plain = estimate(integralSample(f), n, makeRng(seed)), anti = estimate(antitheticSample(f), n / 2, makeRng(seed)), cv = controlVariate(f, u => 1 + u, 1.5, n, makeRng(seed));
    const line = (name, e, evals) => name + ': ' + e.mean.toFixed(6) + ' ± ' + (1.96 * e.se).toFixed(6) + ', error ' + (e.mean - truth).toExponential(1) + ' (' + evals.toLocaleString('en-US') + ' evaluations of eˣ)';
    document.getElementById('mcrout').innerHTML = [line('plain', plain, n), line('antithetic', anti, n), line('control variate g(u) = 1 + u', cv, n)].join('<br/>') + '<br/>True value e − 1 = ' + truth.toFixed(6) + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>points <input id="mcn" size="8" value="10000"/></label>
  <button onClick="mcPi()">Estimate π</button>
  <div id="mcfig"></div>
  <p id="mcout"></p>
  <label>samples per run <input id="mccn" size="5" value="50"/></label>
  <button onClick="mcCover()">Check 95% coverage</button>
  <p id="mccout"></p>
  <button onClick="mcReduce()">Compare variance reductions on ∫eˣ dx</button>
  <p id="mcrout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1949.10483310">The Monte Carlo Method</a> - Metropolis and Ulam (1949), Journal of the American Statistical Association.</li>',
 '<li>Monte Carlo Theory, Methods and Examples - Owen (2013), online book, chapters 2 and 8 to 10, error estimates and variance reduction.</li>',
]
page('monte-carlo/index.html', 'Monte Carlo Estimation and the 1/√n Law', body, 'cores/monte-carlo.js', demo_js, demo_html, 'mcPi(); mcReduce();', further)
