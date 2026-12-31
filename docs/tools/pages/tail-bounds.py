import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You flip a coin $100$ times and get $75$ heads. Is it a fair coin? You could count all the cases and find out how likely that is. But often
nobody can count them. Then a bound helps, a number that the chance is surely below.</p>
<p>The more you know, the smaller it gets. That is useful far beyond coins. Is the new page really better, or was it luck? How often must a test
run before you believe it? How sure is an algorithm that throws dice?</p>
<p>Pafnuty Chebyshev found one of these bounds in 1867, Herman Chernoff another in 1952 and Wassily Hoeffding a third in 1963.</p>
<p>I like them because they turn a test that is often wrong into one that is almost never wrong.</p>

<h3 id="three-bounds">Three Answers</h3>
<p>A fair coin shows $50$ heads on average. How likely are $75$ or more?</p>
<table class="steps words">
<thead><tr><th>you know</th><th>at most</th></tr></thead>
<tbody>
<tr><td>only the average</td><td>2 in 3</td></tr>
<tr><td>also the spread</td><td>1 in 25</td></tr>
<tr><td>also that the flips are independent</td><td>1 in 268,000</td></tr>
<tr><td>everything (counted)</td><td class="result">1 in 3.5 million</td></tr>
</tbody>
</table>
<p>So with the third line you can already say that this coin isn't fair. The first two aren't wrong, but they are careful, because they
know less.</p>

<h3 id="only-the-average">If You Know Only the Average</h3>
<p>Ten people earn $40{,}000$ a year on average. How many of them can earn $400{,}000$ or more? At most one. With one, all the money is
gone, and the others get nothing.</p>
<p>It is the same with the coin. If $75$ or more heads came up in more than two of three tries, the average would be more than $50$. This is
called Markov's inequality. In general, for something that is never negative with the average $\mu$,
$$P(X \ge a) \le \frac{\mu}{a}.$$</p>

<h3 id="also-the-spread">If You Also Know the Spread</h3>
<p>For $100$ flips the standard deviation is $5$. Most tries end between $45$ and $55$. The $75$ is $25$ away, which is five times the
spread. Square the five, and the chance is at most $1$ in $25$.</p>
<p><b>This holds for everything,</b> for waiting times and prices as well as for coins. More than two spreads away is at most $\frac{1}{4}$ of the
cases, more than three at most $\frac{1}{9}$, and more than ten at most $1\%$. This is Chebyshev's inequality,
$$P(|X - \mu| \ge k \sigma) \le \frac{1}{k^2}.$$</p>

<h3 id="many-independent-parts">If It Is Made of Many Independent Parts</h3>
<p>To get far from the average, many flips have to go wrong together. That gets rare very fast. Say that of the people you ask, $60\%$ like the new page
better. Is it better, or was it luck, and in truth it is half and half?</p>
<table class="steps">
<thead><tr><th>asked</th><th>for it</th><th>luck, at most</th></tr></thead>
<tbody>
<tr><td>10</td><td>6</td><td>82 %</td></tr>
<tr><td>100</td><td>60</td><td>13.5 %</td></tr>
<tr><td>1,000</td><td>600</td><td class="result">1 in 485 million</td></tr>
</tbody>
</table>
<p>Six of ten say nothing. With $600$ of $1{,}000$ there is no doubt. Ten times as many people don't make the chance ten times smaller. They raise it to the
$10$th power.</p>
<p><b>In general</b> take $n$ independent values between $0$ and $1$. The chance that their average is $t$ or more above the true one is at most
$$e^{-2 n t^2}.$$
This is Hoeffding's inequality. Chernoff's is much like it, and it is better when the thing you count is rare. In the picture you can see how the
three compare with the truth. Every line down is a hundred times rarer:</p>
<img src="img/bounds.svg" alt="the chance of at least a heads in 100 flips, for a from 50 to 80, on a scale where each line is a hundred times less: the truth falls to one in a thousand million at 80, Hoeffding falls almost as fast, Chebyshev only to 1 in 36, and Markov hardly at all" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="amplification">Try It Again</h3>
<p>Now use this on purpose. An algorithm is sometimes wrong, so run it several times.</p>
<p><b>It can only miss.</b> A test finds a mistake in half of the cases, and it never complains without a reason. After $20$ rounds it has missed the
mistake each time only once in a million. That is how <a href="../freivalds/index.html">Freivalds' Algorithm</a> and the
<a href="../miller-rabin/index.html">Miller-Rabin Primality Test</a> get by with a few rounds. If one run succeeds only with the chance $p$, you need
about $\ln(1/\varepsilon) / p$ runs to fail with a chance of $\varepsilon$. <a href="../karger-min-cut/index.html">Karger's Min Cut</a> does this.</p>
<p><b>It can be wrong in both directions.</b> Then let the runs vote. Say that each is right two times out of three:</p>
<table class="steps">
<thead><tr><th>runs</th><th>the majority is wrong</th></tr></thead>
<tbody>
<tr><td>1</td><td>1 in 3</td></tr>
<tr><td>11</td><td>1 in 8</td></tr>
<tr><td>51</td><td>1 in 145</td></tr>
<tr><td>101</td><td class="result">1 in 3,671</td></tr>
</tbody>
</table>
<p><b>It gives you a number.</b> Then take the middle one of several results, the median. One wild result can ruin an average. To ruin the median,
half of them have to be wild. In the demo a rough estimate is close enough in $57\%$ of the cases, and the median of $31$ of them always.
<a href="../count-sketch/index.html">AMS and Count Sketch</a> works like this. The errors of a <a href="../count-min/index.html">Count-Min
Sketch</a> are all in one direction, so there the smallest result is the best.</p>

<h3 id="what-goes-wrong">What Goes Wrong</h3>
<p><b>The parts aren't independent.</b> If you ask $100$ people in one room, they have talked to each other. If you run a program three times with the same
random numbers, you get the same mistake three times.</p>
<p><b>You looked too often.</b> With a fair coin $65$ heads come up once in $569$ tries. But if you test $1{,}000$ coins, one or two of them will probably
show it. Multiply the chance by the number of things you have tested.</p>
<p><b>You took the bound for the truth.</b> It says "at most". The real chance may be much smaller, as in the first table.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># at most this likely
markov(mean, a)  = mean / a
chebyshev(k)     = 1 / k^2       # k spreads away
hoeffding(n, t)  = exp(-2 * n * t^2)

# never wrong when it finds something
search(run, p, eps) {
  repeat ln(1 / eps) / p times {
    if run() finds something: return it
  }
  return "nothing"
}

# may be wrong in both directions
vote(run, r)     = what most of r runs say

# gives a number
middle(run, r)   = the median of r runs
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the $100$ flips. Change the numbers, and compare the bounds with the true chance. Then let several runs vote,
or take the middle of several estimates.</p>
'''
demo_js = ESC + r'''

function tbBounds() {
    const n = Math.floor(+document.getElementById('tbn').value), p = +document.getElementById('tbp').value, a = +document.getElementById('tba').value, out = document.getElementById('tbout');
    if (!(n >= 1 && n <= 100000) || !(p > 0 && p < 1) || !(a > n * p && a <= n)) { out.textContent = 'At most 100,000 flips, a chance between 0 and 1, and more heads than the average.'; return; }
    const mu = n * p, sd = Math.sqrt(n * p * (1 - p)), f = x => x < 1e-3 ? x.toExponential(2) : x.toFixed(4);
    out.innerHTML = 'On average ' + +mu.toFixed(2) + ', spread ' + sd.toFixed(2) + '. The chance of ' + a + ' or more is ' + f(binomialTail(n, p, a)) + '.<br/>From the average, at most ' + f(markov(mu, a)) + ' (Markov)<br/>with the spread ' + f(chebyshev(sd, (a - mu) / sd)) + ' (Chebyshev, ' + ((a - mu) / sd).toFixed(2) + ' spreads away)<br/>if independent ' + f(Math.exp(-2 * n * ((a - mu) / n) ** 2)) + ' (Hoeffding) or ' + f(chernoffUpper(mu, a / mu - 1)) + ' (Chernoff)';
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
    document.getElementById('tbmout').textContent = 'How often it is within 0.25 of the truth, in 2,000 tries each: ' + rates.join(', ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>flips <input id="tbn" size="6" value="100"/></label>
  <label>chance of heads <input id="tbp" size="5" value="0.5"/></label>
  <label>at least <input id="tba" size="5" value="75"/></label>
  <button onClick="tbBounds()">How likely?</button>
  <p id="tbout"></p>
  <label>one run is right <input id="tbsp" size="5" value="0.6667"/></label>
  <label>runs <input id="tbr" size="5" value="101"/></label>
  <button onClick="tbAmplify()">Vote</button>
  <p id="tbaout"></p>
  <button onClick="tbMedian()">Take the middle</button>
  <p id="tbmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1214/aoms/1177729330">A Measure of Asymptotic Efficiency for Tests of a Hypothesis Based on the Sum of Observations</a> - Chernoff (1952).</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1963.10500830">Probability Inequalities for Sums of Bounded Random Variables</a> - Hoeffding (1963).</li>',
 '<li>Probability and Computing - Mitzenmacher and Upfal (second edition 2017), chapters 3 and 4, Markov, Chebyshev, Chernoff and the median trick.</li>',
]
page('tail-bounds/index.html', 'Tail Bounds and Amplification', body, 'cores/tail-bounds.js', demo_js, demo_html, 'tbBounds(); tbAmplify();', further)
