import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>The app says that the bus will come in $8$ minutes. How far can you trust it? Look at
the last $19$ times and note by how much it was wrong. Sort these errors. The second largest
is $3$ minutes. So you say "$8$, give or take $3$", and you will be right nine times out of
ten. You don't need to know anything about how the app works.</p>
<p>This post describes conformal prediction, which turns the point predictions of any model into intervals with
a guaranteed coverage: with probability at least $1 - \alpha$, say $90\%$, the true value of a new point lies inside
its interval. The guarantee holds for every model, from a straight line to a neural network, for every
distribution of the data, and for a finite sample, with no asymptotics. It needs one assumption, that the new
point is exchangeable with the calibration data, roughly that they come from the same source in no particular
order.</p>
<p>Vladimir Vovk, Alex Gammerman and Glenn Shafer developed it from the late 1990s and wrote it up in a book in
2005; the split version used here is the one that spread through machine learning.</p>
<p>I like it because the whole
proof is one observation about ranks.</p>

<h3 id="the-recipe">The Recipe</h3>
<p>Split the data in two. Fit the model on the first part, the <em>training</em> points. On the second part, $n$
<em>calibration</em> points $(x_i, y_i)$, compute how wrong the model is, the scores $s_i = |y_i - \hat y(x_i)|$.
Sort them and take
$$q = s_{(k)}, \qquad k = \lceil (n + 1)(1 - \alpha) \rceil, \tag{1}$$
the $k$-th smallest score. The interval for a new $x$ is $\hat y(x) \pm q$. With $n = 19$ calibration points and
$\alpha = 0.1$, (1) gives $k = \lceil 18 \rceil = 18$: the second-largest score. Below, a cubic fitted to $30$
training points (grey) has calibration scores from $0.04$ to $1.62$, and the 18th is $q = 0.42$:</p>
<img src="img/band.svg" alt="left: noisy points around a sine-like curve, grey training points, blue calibration points, a black fitted cubic and a light blue band of half-width 0.42 around it; right: the 19 calibration scores as sorted bars from 0.04 to 1.62, the 18th, 0.42, in red with a dashed line at its height" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="why-it-works">Why It Works</h3>
<p>Add the new point's score $s_{n+1}$ to the $n$ calibration scores. If the $n + 1$ points are exchangeable, any
ordering of them is as likely as any other, so $s_{n+1}$ is equally likely to be the smallest, the second
smallest, and so on up to the largest, each with probability $1/(n + 1)$ when there are no ties. It is at most the
$k$-th smallest of the calibration scores exactly when it ranks among the first $k$ of all $n + 1$, so
$$P\big(s_{n+1} \le s_{(k)}\big) = \frac{k}{n + 1} \ge 1 - \alpha, \tag{2}$$
where the inequality comes from the ceiling in (1). From (1) again, $k < (n + 1)(1 - \alpha) + 1$, so the
coverage is also below $1 - \alpha + 1/(n + 1)$: the interval is not wider than it needs to be. The model enters
only through the scores, and a bad model just gets wide intervals. Nothing about the distribution is used
either, except exchangeability.</p>
<p>The demo's code ran $6{,}000$ random datasets for each setting, with noise that
grows with $x$, heavy-tailed noise with no mean at all, and models of degree $1$, $3$ and $6$. With $n = 19$ and
$\alpha = 0.1$, $90.4\%$ of new points fell inside, against $18/20 = 90\%$ from (2); with $n = 9$ and
$\alpha = 0.25$, $80.3\%$ against $80\%$; with $n = 49$ and $\alpha = 0.05$, $95.8\%$ against $96\%$.</p>
<p>The calibration set is what makes this work. A polynomial of degree $8$ fitted to $12$ points nearly passes
through them, so its training residuals are tiny. An interval built from their quantile covered only $56.4\%$ of
new points, where the conformal interval from $19$ fresh calibration points covered $90.0\%$.</p>

<h3 id="what-it-does-not-promise">What It Does Not Promise</h3>
<p>The guarantee is <em>marginal</em>: averaged over all new points, not for each $x$. In the figure the noise
grows from left to right, but the band has the same width everywhere, so it is too wide on the left and too narrow
on the right. The demo shows the two halves separately. Dividing each score by an estimate of the spread at $x$,
or fitting the interval's ends by quantile regression and then conformalising them, as Romano, Patterson and
Candès did in 2019, makes the band follow the noise while keeping (2).</p>
<p>If $n$ is too small, $k$ in (1) exceeds
$n$ and the honest interval is infinite: $90\%$ needs at least $9$ calibration points.</p>
<p>And exchangeability fails
when the data drift, as in time series or a model used on a population it was not calibrated on; then (2) says
nothing. The guarantee is also an average over calibration sets: for one fixed calibration set, the share of new
points covered varies around $1 - \alpha$ by about $\sqrt{\alpha(1 - \alpha)/n}$, so $3\%$ for $n = 100$ and
$\alpha = 0.1$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>split_conformal(train, calib, alpha, x) {
  model <- fit(train)                        # any model at all
  for i in 1 .. n: s[i] <- |calib.y[i] - model(calib.x[i])|
  k <- ceil((n + 1) * (1 - alpha))
  if k > n: return (-infinity, infinity)
  q <- the k-th smallest of s
  return (model(x) - q, model(x) + q)       # covers y with probability >= 1 - alpha
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a polynomial is fitted to $30$ training points and calibrated on $200$ more; $2{,}000$ new points from the
same source then show how many fall inside the band, overall and in each half of the range.</p>
'''
demo_js = ESC + r'''

let cpData = null;
function cpNew() { cpData = { train: makeData(30, 'sine'), calib: makeData(200, 'sine'), test: makeData(2000, 'sine') }; cpDraw(); }
function cpDraw() {
    const alpha = Number(document.getElementById('cpalpha').value), deg = Number(document.getElementById('cpdeg').value);
    const { coef, q } = splitConformal(cpData.train, cpData.calib, alpha, deg);
    const X = x => 20 + x * 340, Y = y => 130 - y * 55, xs = Array.from({ length: 101 }, (_, i) => i / 100);
    const top = xs.map(x => X(x) + ',' + Y(evalPoly(coef, x) + Math.min(q, 9)).toFixed(1)), bot = xs.slice().reverse().map(x => X(x) + ',' + Y(evalPoly(coef, x) - Math.min(q, 9)).toFixed(1));
    let svg = '<svg viewBox="0 0 380 260" width="380" height="260" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="cpclip"><rect x="0" y="0" width="380" height="260"/></clipPath></defs><g clip-path="url(#cpclip)">';
    svg += '<polygon points="' + top.concat(bot).join(' ') + '" fill="#dde6ff" stroke="none"/>';
    svg += '<path d="M' + xs.map(x => X(x) + ',' + Y(evalPoly(coef, x)).toFixed(1)).join(' L') + '" fill="none" stroke="black" stroke-width="2"/>';
    cpData.test.slice(0, 300).forEach(([x, y]) => svg += '<circle cx="' + X(x).toFixed(1) + '" cy="' + Y(y).toFixed(1) + '" r="1.6" fill="' + (Math.abs(y - evalPoly(coef, x)) <= q ? 'gray' : 'red') + '"/>');
    cpData.calib.forEach(([x, y]) => svg += '<circle cx="' + X(x).toFixed(1) + '" cy="' + Y(y).toFixed(1) + '" r="3" fill="white" stroke="blue" stroke-width="1.4"/>');
    document.getElementById('cpfig').innerHTML = svg + '</g></svg>';
    const inside = p => Math.abs(p[1] - evalPoly(coef, p[0])) <= q, share = a => a.length ? (100 * a.filter(inside).length / a.length).toFixed(1) + '%' : '-';
    const k = Math.ceil(201 * (1 - alpha));
    document.getElementById('cpout').textContent = 'Degree ' + deg + '; the ' + k + 'th smallest of 200 calibration scores is q = ' + (isFinite(q) ? q.toFixed(2) : 'infinite') +
        '. Of 2,000 new points, ' + share(cpData.test) + ' are inside the band (guaranteed on average: at least ' + (100 * (1 - alpha)) + '%): ' +
        share(cpData.test.filter(p => p[0] < 0.5)) + ' where x < 0.5, ' + share(cpData.test.filter(p => p[0] >= 0.5)) + ' where x ≥ 0.5. Red dots are new points outside.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Coverage <select id="cpalpha" onchange="cpDraw()"><option value="0.05">95%</option><option value="0.1" selected>90%</option><option value="0.2">80%</option></select></label>
  <label>Degree <select id="cpdeg" onchange="cpDraw()"><option>1</option><option selected>3</option><option>9</option></select></label>
  <button onClick="cpNew()">New data</button></p>
  <div id="cpfig"></div>
  <p id="cpout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/b106715">Algorithmic Learning in a Random World</a> - Vovk, Gammerman and Shafer (2005), Springer, the book.</li>',
 '<li><a rel="external" href="https://doi.org/10.1080/01621459.2017.1307116">Distribution-Free Predictive Inference for Regression</a> - Lei, G\'Sell, Rinaldo, Tibshirani and Wasserman (2018), Journal of the American Statistical Association, split conformal and its guarantees.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1905.03222">Conformalized Quantile Regression</a> - Romano, Patterson and Candès (2019), intervals that follow the noise.</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/2107.07511">A Gentle Introduction to Conformal Prediction and Distribution-Free Uncertainty Quantification</a> - Angelopoulos and Bates (2021), a practical tutorial.</li>',
]
page('conformal-prediction/index.html', 'Conformal Prediction: Intervals for Any Model', body, 'cores/conformal-prediction.js', demo_js, demo_html, 'cpNew();', further)
