import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How long do people in this country sleep? You ask five people at random and write down the shortest and the longest answer. The middle of the whole country lies between them. How sure can you be?</p>
<p>$94\%$. After only five questions, and without knowing anything about sleep.</p>
<p>That sounds impossible, but it is the same calculation as with five coins. You can use it for the usual waiting time on a website, for the price of a flat, or for anything else that you can put in order.</p>
<p>The same kind of counting answers two more questions. Nothing has ever gone wrong, so how safe are we? And which shop is better, one with five good reviews out of five, or one with $93$ out of $100$?</p>
<p>I like it because the cases that look hardest turn out to be the easiest.</p>

<h3 id="quantiles-from-order-statistics">Five Sleepers</h3>
<p>The middle of the country is the number of hours that half of all people stay below. So each person you ask is like a coin. Heads, she sleeps more than that. Tails, she sleeps less.</p>
<p><b>When are you wrong?</b> Only if the middle isn't between your shortest and your longest answer. Then all five are above it, or all five are below. That means five heads or five tails. The chance is $\frac{1}{32} + \frac{1}{32} = \frac{1}{16}$, or $6\%$.</p>
<p><b>Ask more people, and you can be stricter.</b> Then you don't need the shortest and the longest any more:</p>
<table class="steps">
<thead><tr><th>people</th><th>the middle lies between</th><th>sure</th></tr></thead>
<tbody>
<tr><td>5</td><td>the 1st and the 5th</td><td>94%</td></tr>
<tr><td>10</td><td>the 2nd and the 9th</td><td>98%</td></tr>
<tr><td>20</td><td>the 6th and the 15th</td><td class="result">96%</td></tr>
<tr><td>100</td><td>the 40th and the 61st</td><td>96%</td></tr>
</tbody>
</table>
<p>For $20$ people you ask how often $20$ tosses give $5$ heads or fewer. That is $2\%$, and $5$ tails or fewer is another $2\%$.</p>
<p><b>It works for anything.</b> We tried it on very different numbers, some of them so wild that they don't even have an average. It was right in $96.0\%$ of $20{,}000$ rounds.</p>
<p>And you don't have to take the middle. For the slowest $1\%$ of the answers of a website, toss a coin that shows heads one time in $100$.</p>

<h3 id="the-rule-of-three">Nothing Has Ever Gone Wrong</h3>
<p>You tested a program $3{,}000$ times, and it never crashed. Will it never crash? You can't say that. But you can say how rare a crash must be.</p>
<p>Suppose that it crashed once in $1{,}000$ runs. Then the chance of $3{,}000$ good runs in a row would be $0.999^{3000} = 5\%$. You would have been quite lucky. So with $95\%$ certainty it crashes less often than that.</p>
<p><b>The rule is easy to remember.</b> Divide $3$ by the number of tries:</p>
<table class="steps">
<thead><tr><th>tries, nothing happened</th><th>3 / tries</th><th>exactly</th></tr></thead>
<tbody>
<tr><td>20</td><td>15%</td><td>13.9%</td></tr>
<tr><td>100</td><td>3%</td><td>2.95%</td></tr>
<tr><td>600</td><td>0.5%</td><td>0.498%</td></tr>
<tr><td>3,000</td><td>0.1%</td><td>0.0998%</td></tr>
</tbody>
</table>
<p>A new drug was given to $100$ patients, and nobody got ill from it. That sounds good. But it could still hurt three in a hundred.</p>

<h3 id="proportions">Five of Five or 93 of 100?</h3>
<p>One shop has five reviews, and all are good. Another has $93$ good ones out of $100$. Is $100\%$ better than $93\%$?</p>
<p><b>The usual formula says yes.</b> It takes the share and goes a bit up and down from it, by $1.96 \sqrt{p(1 - p)/n}$. For five of five this is zero. So it claims that every future customer will be happy, for certain. That is nonsense.</p>
<p><b>Ask the other way round.</b> For which true shares would five of five be nothing unusual? For $90\%$, surely. Even for $60\%$ it happens now and then. For $30\%$ hardly ever. Edwin Wilson turned this question into a formula in 1927:</p>
<table class="steps">
<thead><tr><th></th><th>usual</th><th>Wilson</th></tr></thead>
<tbody>
<tr><td>5 of 5</td><td>100% to 100%</td><td class="result">57% to 100%</td></tr>
<tr><td>93 of 100</td><td>88% to 98%</td><td class="result">86% to 97%</td></tr>
<tr><td>0 of 20</td><td>0% to 0%</td><td>0% to 16%</td></tr>
</tbody>
</table>
<p>So the second shop is the safer choice. It has at least $86\%$, and the first only at least $57\%$. Many websites sort by exactly this lower number, and then one happy customer doesn't put you on top.</p>

<h3 id="how-often-are-they-right">How Often Are They Right?</h3>
<p>All of them promise $95\%$. For $40$ tries you can work out how often they really are right, for every true share:</p>
<img src="img/coverage.svg" alt="for each true share from 0 to 1, how often the range is right with 40 tries: the usual formula in red falls far below 95% near both ends, Wilson in blue stays around 95%, and Clopper-Pearson in green is always above it"/>
<p><b>The red line falls off at both ends.</b> With a true share of $2\%$ and $50$ tries, the usual formula is right in only $64\%$ of all cases.</p>
<p><b>Wilson is right on average.</b> Take it for nearly everything.</p>
<p><b>The green one is never below $95\%$.</b> Charles Clopper and Egon Pearson made it in 1934. Its ranges are a little wider. Take it when somebody's safety depends on it.</p>
<p>The lines have teeth because you can only count whole cases.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The people must be random.</b> If you ask five colleagues from the night shift, no formula will help.</p>
<p><b>They must not depend on each other.</b> Five people from one family are not five coins. And $3{,}000$ runs with the same input are only one test.</p>
<p><b>Very rare things need very many tries.</b> To show that something happens less than once in a million, you need three million tries without it.</p>
<p>In books the tosses follow the binomial distribution, and the sorted values are called order statistics.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>middle(answers, risk) {
  sort answers
  n <- how many there are
  i <- the largest i so that n tosses give
       fewer than i heads with chance &lt;= risk / 2
  return answers[i], answers[n + 1 - i]
}

never_happened(n):  less than about 3 / n

wilson(good, n) {
  z <- 1.96                         # for 95%
  p <- good / n
  d <- 1 + z^2 / n
  m <- (p + z^2 / (2 * n)) / d
  h <- sqrt(p * (1 - p) / n + z^2 / (4 * n^2))
  h <- z * h / d
  return m - h, m + h
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter how many were good and how many there were in all. You see the three ranges and how often each is really right. Below that is what the same number of sleepers would tell you about the middle of the country.</p>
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
  <p><label>good <input id="cix" type="number" value="5" min="0" style="width: 5em" oninput="ciRun()"/></label>
  <label>of <input id="cin" type="number" value="5" min="1" style="width: 5em" oninput="ciRun()"/></label></p>
  <div id="ciout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.1927.10502953">Probable Inference, the Law of Succession, and Statistical Inference</a> - Wilson (1927), Journal of the American Statistical Association.</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/26.4.404">The Use of Confidence or Fiducial Limits Illustrated in the Case of the Binomial</a> - Clopper and Pearson (1934), Biometrika.</li>',
 '<li><a rel="external" href="https://doi.org/10.1001/jama.1983.03330370053031">If Nothing Goes Wrong, Is Everything All Right?</a> - Hanley and Lippman-Hand (1983), JAMA: the rule of three.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/ss/1009213286">Interval Estimation for a Binomial Proportion</a> - Brown, Cai and DasGupta (2001), Statistical Science: how badly Wald does.</li>',
]
page('counting-intervals/index.html', 'Confidence Intervals by Counting: Medians, Rare Events, Proportions', body, 'cores/counting-intervals.js', demo_js, demo_html, 'ciRun();', further)
