import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to build a square table with an area of exactly two square metres. How long is each side? A calculator says $1.41421356\ldots$ at once. But how does it know?</p>
<p>It guesses. Then it looks how wrong the guess was, and makes a better one. After five guesses it has more digits than you could ever measure.</p>
<p>You can do the same with almost any question of the form "for which $x$ does this come out as zero?" What interest rate does this loan really have? Where am I, if I am so far from these satellites? At which angle must the robot hold its arm?</p>
<p>I like it because every step doubles what you know. First you have one right digit, then three, then six, then twelve.</p>

<h3 id="digits-double">Two Square Metres</h3>
<p>Guess that the side is $1$. Then the other side would have to be $2$, or it wouldn't be two square metres. That isn't a square. One side is too short and the other too long, and the truth lies between them. So take the middle, $1.5$, and do it again:</p>
<table class="steps">
<thead><tr><th>one side</th><th>the other side</th><th>the middle</th></tr></thead>
<tbody>
<tr><td>1</td><td>2</td><td>1.5</td></tr>
<tr><td>1.5</td><td>1.3333</td><td>1.4167</td></tr>
<tr><td>1.4167</td><td>1.4118</td><td>1.414216</td></tr>
<tr><td>1.414216</td><td>1.414211</td><td class="result">1.4142135624</td></tr>
</tbody>
</table>
<p>After three steps the table is right to a few thousandths of a millimetre. After four the mistake is smaller than an atom.</p>
<img src="img/heron.svg" alt="three rectangles with an area of 2 from the same corner: 1 by 2 in gray, 1.5 by 1.3333 in blue, and 1.4167 by 1.4118 in red, which is almost a square"/>
<p><b>Why so fast?</b> Suppose you are one percent too long. Then the other side is one percent too short, almost exactly. In the middle these two mistakes cancel. All that remains is about a percent of a percent. In the next step you begin with that, and a percent of a percent of it remains again.</p>

<h3 id="slide-down">Slide Down the Slope</h3>
<p>For the table there was a trick with the two sides. What do you do for other questions? Draw a curve. For every guess it shows by how much you miss. With the table that is $x \cdot x - 2$. You are looking for the place where the curve crosses the ground line:</p>
<img src="img/tangents.svg" alt="a curve that rises to the right; from the guess 3 a red line slides down along the slope of the curve to the ground at 1.83, from there another one to 1.46, close to the place where the curve crosses the ground"/>
<p>Stand on the curve above your guess, here above $3$. You are $7$ too high, and the curve goes up by $6$ for each step to the right. So if it were a straight slope, you would have to go back by $7 / 6$, and you would be at $1.83$. It isn't quite straight, so you don't hit the place exactly. But you are much closer. Do it again from there.</p>
<p>That is the whole rule. <b>How high am I, divided by how steep it is. Go back by that much.</b> For $x \cdot x - 2$ it gives exactly the middle of the two sides.</p>

<h3 id="when-it-fails">When It Goes Wrong</h3>
<p>The slope must really lead you towards the place. Sometimes it doesn't:</p>
<ul>
<li><b>It is almost flat.</b> Then the line hits the ground far away. With one curve, the arc tangent, you begin at $1.5$ and get to $-1.7$, then to $2.3$, to $-5.1$, to $32$, and off you go.</li>
<li><b>You go back and forth.</b> With $x^3 - 2x + 2$ you begin at $0$, get to $1$, and then to $0$ again. That goes on for ever.</li>
<li><b>The curve only touches the ground.</b> Then it gets flatter and flatter, and each step only halves the distance.</li>
</ul>
<p>There is a simple cure. Remember one place where the curve is below the ground and one where it is above. The crossing must be between them. If a step would jump out of there, take the middle instead. That is slow, but it is always right, and as soon as you are close it gets fast. In my tests it took $6$ steps on average. Always taking the middle would have taken $52$.</p>

<h3 id="dividing-without-dividing">Dividing without Dividing</h3>
<p>How does a chip calculate $1/7$ if it can only multiply? It guesses. Say $0.1$. Then it takes $x \cdot (2 - 7x)$ as the next guess:</p>
<table class="steps">
<thead><tr><th>guess</th><th>7 times it</th><th>next guess</th></tr></thead>
<tbody>
<tr><td>0.1</td><td>0.7</td><td>0.13</td></tr>
<tr><td>0.13</td><td>0.91</td><td>0.1417</td></tr>
<tr><td>0.1417</td><td>0.9919</td><td>0.142848</td></tr>
<tr><td>0.142848</td><td>0.999934</td><td class="result">0.142857142</td></tr>
</tbody>
</table>
<p>In the middle column you see how close it is. It is the same rule, only for another curve. Many processors divide in this way, and so do all programs that calculate with thousands of digits.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know about your curve:</p>
<ul>
<li><b>You know how steep it is.</b> Take this, with the cure from above.</li>
<li><b>You only know if you are too high or too low.</b> Then take <a href="../binary-search/index.html">the middle again and again</a>. That is about fifty steps, but nothing can go wrong.</li>
<li><b>Several unknowns at once.</b> It works as well. The slope becomes a small <a href="../gauss-jordan/index.html">system of equations</a> in each step.</li>
<li><b>All places where a polynomial is zero.</b> Let <a href="../durand-kerner/index.html">several guesses look at the same time</a>.</li>
<li><b>You look for the lowest point and not for zero.</b> There the slope is zero. So look for that. Or go <a href="../nelder-mead/index.html">downhill without any slope</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The first guess matters.</b> If there are several places, it decides which one you find. Sometimes a tiny change leads you to a completely different one. The coloured picture in the demo shows that.</p>
<p><b>When do you stop?</b> When the step no longer changes anything. Don't wait for exactly zero, because of rounding you may never get it.</p>
<p><b>Limit the number of steps.</b> If it isn't done after fifty, something is wrong, and waiting won't help.</p>
<p>The rule for the table is in the work of Heron of Alexandria, almost two thousand years ago. Isaac Newton wrote down the general one in 1669, and Joseph Raphson made it simple in 1690. In books the line along the curve is the tangent, and the steepness is the derivative.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>find_zero(high, steep, x) {
  repeat {
    step <- high(x) / steep(x)
    x <- x - step
  } until step is tiny
  return x
}

# the curve is below the ground at a, above it at b
safely(high, steep, a, b) {
  x <- the middle of a and b
  repeat {
    y <- x - high(x) / steep(x)
    if y isn't between a and b, or hardly nearer:
      y <- the middle of a and b
    x <- y
    if high(x) &lt; 0: a <- x else b <- x
  } until the step is tiny
  return x
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a curve and a first guess, and go step by step. For $x^2 - 2$ take a guess of $100$ and see how it gets there. Then try the curves that go wrong. In the picture below, three places are possible, and each has a colour. Every point has the colour of the place where you end up if you begin there.</p>
'''
demo_js = ESC + r'''

const NW_FUNS = {
    sqrt2: { name: 'x² − 2', f: x => x * x - 2, df: x => 2 * x, x0: 3, lo: -0.5, hi: 3.5 },
    cycle: { name: 'x³ − 2x + 2', f: x => x ** 3 - 2 * x + 2, df: x => 3 * x * x - 2, x0: 0, lo: -2.2, hi: 1.8 },
    atan: { name: 'arctan x', f: Math.atan, df: x => 1 / (1 + x * x), x0: 1.5, lo: -6, hi: 6 },
    double: { name: '(x − 1)²', f: x => (x - 1) * (x - 1), df: x => 2 * (x - 1), x0: 2.5, lo: -0.5, hi: 3 },
    cos: { name: 'cos x − x', f: x => Math.cos(x) - x, df: x => -Math.sin(x) - 1, x0: 3, lo: -1, hi: 4 },
};
let nwF = null, nwXs = [], nwK = 0;
function nwRun() {
    nwF = NW_FUNS[document.getElementById('nwfun').value];
    const v = Number(document.getElementById('nwx0').value), x0 = isFinite(v) && document.getElementById('nwx0').value.trim() !== '' ? v : nwF.x0;
    nwXs = newton(nwF.f, nwF.df, x0, 12).xs; nwK = 0; nwDraw();
}
function nwPick() { document.getElementById('nwx0').value = NW_FUNS[document.getElementById('nwfun').value].x0; nwRun(); }
function nwStep(d) { if (!nwF) return; nwK = Math.max(0, Math.min(nwXs.length - 1, nwK + d)); nwDraw(); }
function nwDraw() {
    const F = nwF, W = 440, H = 260, lo = F.lo, hi = F.hi;
    let ymin = Infinity, ymax = -Infinity;
    for (let i = 0; i <= 200; i++) { const y = F.f(lo + (hi - lo) * i / 200); ymin = Math.min(ymin, y); ymax = Math.max(ymax, y); }
    ymin = Math.min(ymin, 0); ymax = Math.max(ymax, 0); const pad = (ymax - ymin) * 0.08; ymin -= pad; ymax += pad;
    const X = x => 20 + (x - lo) / (hi - lo) * (W - 40), Y = y => 10 + (ymax - y) / (ymax - ymin) * (H - 20);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="70%" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif"><defs><marker id="nwar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="6" markerHeight="6" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="red"/></marker></defs>';
    svg += '<line x1="20" y1="' + Y(0) + '" x2="' + (W - 20) + '" y2="' + Y(0) + '" stroke="gray"/>';
    let pts = ''; for (let i = 0; i <= 200; i++) { const x = lo + (hi - lo) * i / 200; pts += X(x).toFixed(1) + ',' + Y(F.f(x)).toFixed(1) + ' '; }
    svg += '<polyline points="' + pts + '" fill="none" stroke="currentColor" stroke-width="2"/>';
    const clip = x => Math.max(lo - (hi - lo), Math.min(hi + (hi - lo), x));
    for (let k = 0; k < nwK; k++) {
        const x = nwXs[k], nx = clip(nwXs[k + 1]), y = F.f(x);
        if (x < lo || x > hi) continue;
        svg += '<line x1="' + X(x) + '" y1="' + Y(0) + '" x2="' + X(x) + '" y2="' + Y(y) + '" stroke="gray" stroke-dasharray="4 3"/>';
        svg += '<line x1="' + X(x) + '" y1="' + Y(y) + '" x2="' + X(nx) + '" y2="' + Y(0) + '" stroke="red" stroke-width="1.5" marker-end="url(#nwar)"/>';
        svg += '<circle cx="' + X(x) + '" cy="' + Y(y) + '" r="3" fill="red"/>';
    }
    const cur = nwXs[nwK];
    if (cur >= lo && cur <= hi) svg += '<circle cx="' + X(cur) + '" cy="' + Y(0) + '" r="4" fill="blue"/>';
    svg += '</svg>';
    const rows = nwXs.slice(0, nwK + 1).map((x, k) => (k + '').padStart(2) + ':  ' + (Math.abs(x) < 1e6 ? x.toPrecision(15) : x.toExponential(4)) + '   misses by ' + F.f(x).toExponential(1)).join('\n');
    document.getElementById('nwout').innerHTML = svg + '<pre style="font-size: 0.8em;">' + escapeHtml(rows) + '</pre><p>' + escapeHtml(F.name) + ', step ' + nwK + ' of ' + (nwXs.length - 1) + (nwK === nwXs.length - 1 ? (Math.abs(F.f(cur)) < 1e-12 ? '. Found it.' : '. It doesn\'t get there from here.') : '.') + '</p>';
}
function nwBasins() {
    const cv = document.getElementById('nwcv'), g = cv.getContext('2d'), W = cv.width, Hh = cv.height, img = g.createImageData(W, Hh);
    const col = [[214, 48, 49], [39, 174, 96], [41, 98, 255]];
    for (let j = 0; j < Hh; j++) for (let i = 0; i < W; i++) {
        const b = cubeBasin(-2 + 4 * i / W, 1.5 - 3 * j / Hh, 40), o = 4 * (j * W + i), c = b.root < 0 ? [0, 0, 0] : col[b.root], s = Math.max(0.25, 1 - b.iters / 30);
        img.data[o] = c[0] * s; img.data[o + 1] = c[1] * s; img.data[o + 2] = c[2] * s; img.data[o + 3] = 255;
    }
    g.putImageData(img, 0, 0);
}
'''
demo_html = r'''
<div id="demo">
  <select id="nwfun" onchange="nwPick()">
    <option value="sqrt2">x² − 2</option>
    <option value="cos">cos x − x</option>
    <option value="double">(x − 1)², only touches the ground</option>
    <option value="cycle">x³ − 2x + 2, back and forth</option>
    <option value="atan">arctan x, almost flat</option>
  </select>
  first guess <input id="nwx0" value="3" size="6"/>
  <button onClick="nwRun()">Start</button>
  <button onClick="nwStep(-1)">&larr;</button>
  <button onClick="nwStep(1)">&rarr;</button>
  <button onClick="nwStep(1e9)">To the end</button>
  <div id="nwout"></div>
  <div><canvas id="nwcv" width="400" height="300" style="width: 400px; max-width: 100%; border: 1px solid gray;"></canvas></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/1037125">Historical Development of the Newton-Raphson Method</a> - Ypma (1995), SIAM Review, from Newton and Raphson to Simpson.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/s002220100149">How to Find All Roots of Complex Polynomials by Newton\'s Method</a> - Hubbard, Schleicher and Sutherland (2001), a finite set of starting points that reaches every root.</li>',
]
page('newtons-method/index.html', "Newton's Method", body, 'cores/newtons-method.js', demo_js, demo_html, 'nwRun(); nwStep(3); nwBasins();', further)
