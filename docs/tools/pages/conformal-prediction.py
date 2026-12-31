import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>The app says that the bus will come in $8$ minutes. How far can you trust it?</p>
<p>You don't know how the app works, and you don't have to. Look at the last times and note by how much it was wrong. That is enough to say "$8$ minutes, give or take $4$, and I will be right four times out of five".</p>
<p>This isn't only for buses. A program guesses the price of a house, the weight of a patient, or how long a delivery takes. A single number is of little use if you don't know how wrong it can be. With this method you can put a range around any guess, whatever made it, even a neural network that nobody understands.</p>
<p>Vladimir Vovk, Alex Gammerman and Glenn Shafer worked it out from the late 1990s on. It became popular when everybody began to use models that nobody can look into.</p>
<p>I like it because the whole proof is about standing in a line.</p>

<h3 id="the-recipe">Nine Buses</h3>
<p>These are the last nine buses, and how many minutes the app was off:</p>
$$2, \quad 0.5, \quad 4, \quad 1, \quad 3, \quad 1.5, \quad 7, \quad 2.5, \quad 0$$
<p>Put them in order:</p>
<table class="steps">
<thead><tr><th>place</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th></tr></thead>
<tbody>
<tr><td>off by</td><td>0</td><td>0.5</td><td>1</td><td>1.5</td><td>2</td><td>2.5</td><td>3</td><td class="result">4</td><td class="result">7</td></tr>
</tbody>
</table>
<p><b>Take the eighth.</b> It is $4$ minutes. If you say "$8$, give or take $4$", you will be right in $80\%$ of all cases.</p>
<p><b>Take the ninth.</b> It is $7$ minutes. With "$8$, give or take $7$" you will be right in $90\%$.</p>
<p>That is the whole recipe. The only surprise is that the eighth of nine gives $80\%$ and not $89\%$.</p>

<h3 id="why-it-works">Why Eight of Ten</h3>
<p>The next bus also has an error. Put it in the line with the other nine. Now there are ten in the line, and the new one is just one of them. It doesn't know that it is new.</p>
<p>So it is as likely to stand in the first place as in the second, the third or the tenth. Each place has a chance of one in ten.</p>
<p><b>When is it at most as large as your $4$?</b> When it stands in one of the first eight places. That is $8$ of $10$, so $80\%$.</p>
<p>You never needed to know what the errors look like. You also didn't need the app to be good. If it is bad, the errors are large, and your range is wide. But the promise holds.</p>
<p>We tried this with $6{,}000$ sets of random numbers, among them very wild ones. The promise was $80\%$, and $80.3\%$ came out.</p>

<h3 id="never-ask-the-pupil">Never Ask About What It Has Practised</h3>
<p>Take the errors from cases that the model hasn't seen before. That is the one mistake that everybody makes.</p>
<p>A model learned from twelve points, so well that its curve runs through nearly all of them. On those points its errors are tiny. We built a range from them that should be right in $90\%$ of all cases. It was right in $56\%$.</p>
<p>So put some cases aside before you train. Here $30$ grey points were for learning, and $19$ blue ones for measuring:</p>
<img src="img/band.svg" alt="left: noisy points around a curve, grey ones for learning and blue ones for measuring, a black line through them and a light blue band around it; right: the 19 errors in order, from 0.04 to 1.62, the 18th in red with a dashed line at its height"/>
<p>With $19$ errors the new one makes twenty. The $18$th is $0.42$, and $18$ of $20$ is $90\%$. So the band goes $0.42$ up and down.</p>

<h3 id="what-it-does-not-promise">What It Does Not Promise</h3>
<p><b>It isn't $90\%$ for every single case.</b> Look at the band again. On the left the points are close to the line, and on the right they are scattered. The band is as wide on both sides. So it is right too often on the left and not often enough on the right. Only taken together is it $90\%$.</p>
<p>You can repair that. Let a second model guess how hard a case is, and divide each error by that. Then the band gets wide where it has to be.</p>
<p><b>The world must stay the same.</b> If the buses drive on a new route, the old errors tell you nothing. A new bus must be a bus like the others.</p>
<p><b>You need enough cases.</b> For $90\%$ you need at least nine, and for $95\%$ nineteen. With fewer you can't promise anything. In practice take a few hundred. Then the number that you get is also steady.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>It works for every model that you can ask but not understand:</p>
<ul>
<li><b>A price or a time.</b> Put a range around it, as above.</li>
<li><b>What is in the picture?</b> A model says how sure it is of each animal. Measure how sure it was of the right one, in cases where you know it. Then you can answer with a short list, such as "dog or wolf", and the right one is on the list in $90\%$ of all cases. If the picture is unclear, the list gets longer.</li>
<li><b>When should a person look?</b> If the range is too wide or the list too long, give the case to somebody who knows.</li>
</ul>
<p>In general, you have $n$ errors and want to be right with a chance of $1 - \alpha$. Then take the one in place $k = \lceil (n + 1)(1 - \alpha) \rceil$. The chance that you get is $k / (n + 1)$.</p>
<p>If you have so few numbers that no model is needed, see <a href="../counting-intervals/index.html">Confidence Intervals by Counting</a>. There the same idea finds the middle of a whole country.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>range(model, aside, sure, x) {
  # aside: cases that the model has never seen
  for each case in aside:
    note how far model is from the truth
  sort the notes
  n <- how many there are
  k <- (n + 1) * sure, rounded up
  if k > n: return anything is possible
  q <- the note in place k
  return model(x) - q, model(x) + q
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>A curve is fitted to $30$ points, and $200$ others are kept aside to measure its errors. Then come $2{,}000$ new points. You see how many of them are inside the band, in all and in each half. Take a curve that is much too simple or much too wild, and the promise still holds.</p>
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
    document.getElementById('cpout').textContent = 'The ' + k + 'th of 200 errors is ' + (isFinite(q) ? q.toFixed(2) : 'infinite') + ', so the band goes that far up and down' +
        '. Of 2,000 new points, ' + share(cpData.test) + ' are inside. The promise was ' + (100 * (1 - alpha)) + '%. In the left half it is ' +
        share(cpData.test.filter(p => p[0] < 0.5)) + ', and in the right half ' + share(cpData.test.filter(p => p[0] >= 0.5)) + '. The red dots are outside.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>right in <select id="cpalpha" onchange="cpDraw()"><option value="0.05">95%</option><option value="0.1" selected>90%</option><option value="0.2">80%</option></select></label>
  <label>curve <select id="cpdeg" onchange="cpDraw()"><option value="1">too simple</option><option value="3" selected>good</option><option value="9">too wild</option></select></label>
  <button onClick="cpNew()">New points</button></p>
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
