import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A field lies along a river, and its bank bends in and out. How large is the field? You could measure its width every metre and add everything up. But you only have time for two measurements. Where do you take them?</p>
<p>At the two ends, most people would say. Or one in each half, in the middle of it. Both are a guess, and both are wrong most of the time.</p>
<p>There are two better places. They are odd ones, at $21$ and $79$ percent of the length. If you measure there, you get the right answer for every bank that isn't bent too wildly. Not nearly right. Exactly right.</p>
<p>It pays off whenever one measurement is expensive. Engineers work out how a bridge bends, and each number takes their computer an hour. Then it matters if you need five of them or five thousand.</p>
<p>I like it because you get more by thinking about <em>where</em> to measure than by measuring more often.</p>

<h3 id="counting-the-freedom">Two Measurements</h3>
<p>Put the $0$ in the middle of the field, and let it reach from $-1$ to $1$. So it is $2$ long. Now try different banks. For each you know the true size, and you can compare what comes out with two measurements:</p>
<table class="steps">
<thead><tr><th>width</th><th>true size</th><th>at −1 and 1</th><th>at −0.577 and 0.577</th></tr></thead>
<tbody>
<tr><td>1</td><td>2</td><td>2</td><td class="result">2</td></tr>
<tr><td>1 + x</td><td>2</td><td>2</td><td class="result">2</td></tr>
<tr><td>1 + x²</td><td>2.667</td><td>4</td><td class="result">2.667</td></tr>
<tr><td>1 + x³</td><td>2</td><td>2</td><td class="result">2</td></tr>
</tbody>
</table>
<p>If the width is the same everywhere, or grows evenly, both ways are right. With $x^2$ the field is wide at the ends and narrow in the middle. If you measure at the ends, you get far too much. In the very middle it would be too little.</p>
<p>So somewhere in between there must be a place where it is just right. Call it $t$. The true share of $x^2$ is $\frac23$, and the two measurements give $t^2 + t^2$. So $t^2 = \frac13$, and that is $t = 0.577$.</p>
<p>And $x^3$? What is too much on the right is too little on the left. It cancels for any $t$. <b>So two measurements are right for four kinds of curves,</b> and for every mixture of them.</p>

<h3 id="more-places">More Measurements</h3>
<p>It goes on like that. With three measurements you are right up to $x^5$, with five up to $x^9$. You always get twice as much as you put in. That is because for each measurement you may choose two things, the place and how much it counts:</p>
<img src="img/places.svg" alt="five lines from -1 to 1 for one to five measurements; dots show the places, and larger dots count for more; the places move closer together towards the ends"/>
<p>Look at how the places crowd towards the ends. And those near the ends count for less. That makes sense. In the middle a measurement stands for a wide piece, and at the ends only for a narrow one.</p>
<p>You don't have to work out these places. They are in tables, and every library has them. They are the same for every curve, so a program needs them only once.</p>
<p>Your field isn't from $-1$ to $1$? Then stretch the places evenly over its length, and multiply the result by half of that length.</p>

<h3 id="when-it-works">How Good Is It?</h3>
<p>For an ordinary, smooth curve it is almost unbelievable. Here three ways measure the same curve, $e^x$ from $0$ to $1$, five times each:</p>
<table class="steps">
<thead><tr><th>five measurements</th><th>off by</th></tr></thead>
<tbody>
<tr><td>evenly spaced, straight lines between them</td><td>0.009</td></tr>
<tr><td>evenly spaced, curved lines (Simpson)</td><td>0.00004</td></tr>
<tr><td>at the best places (Gauss)</td><td class="result">0.0000000000007</td></tr>
</tbody>
</table>
<p>In this picture you see how many digits are right after how many measurements. The best places have all of them very soon, and more a computer can't store:</p>
<img src="img/errors.svg" alt="three curves of how many digits are right with more and more measurements; straight lines get to three digits, Simpson to eight, and Gauss has all sixteen after a few"/>
<p>But it only works like this if the curve is smooth. If it has a kink, the mistakes get smaller only slowly, for all three. <b>Then cut the field at the kink,</b> and measure both pieces separately.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you know about the curve:</p>
<ul>
<li><b>You can calculate it at any place, and it is smooth.</b> Take this.</li>
<li><b>Somebody has measured it already,</b> every hour for example. Then you can't choose the places. Join the points with straight or curved lines.</li>
<li><b>It has kinks, and you don't know where.</b> Let a program cut it. It measures a piece in two ways, and if they differ, it halves the piece.</li>
<li><b>Not a line but a space with ten directions.</b> Then there would be far too many places. Take <a href="../monte-carlo/index.html">random ones</a>, or <a href="../low-discrepancy/index.html">evenly scattered ones</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>You can't use the measurements again.</b> For five you need completely different places than for four. If you want to know how good the result is, you have to measure anew. There are clever tables for that, where the old places are used once more.</p>
<p><b>A curve that wiggles a lot.</b> Two places can't see a wave between them. Cut it into pieces, so that each has one hill at most.</p>
<p><b>To infinity.</b> For curves that never end there are other tables, for example for the bell curve.</p>
<p>Carl Friedrich Gauss found the places in 1814. Carl Jacobi showed later that they are the zeros of a certain family of polynomials, the Legendre polynomials. In books measuring an area is called quadrature.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>places(n) {           # only once for each n
  for each of the n places {
    z <- a rough guess for it
    repeat: slide z to the zero of the
      Legendre polynomial P_n (Newton)
    place  <- z
    counts <- 2 / ((1 - z^2) * P_n'(z)^2)
  }
}

area(width, a, b, n) {
  half   <- (b - a) / 2
  middle <- (a + b) / 2
  sum <- 0
  for each place z that counts w:
    sum <- sum + w * width(middle + half * z)
  return half * sum
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a curve and how often you may measure. The dots are the places, and below them you see how much each one counts. The lower picture shows the mistake of all three ways. Then take the curve with the kink. How many measurements does it need now?</p>
'''
demo_js = ESC + r'''

const GQ_F = [
    { name: 'e^x on [0, 1]', f: Math.exp, a: 0, b: 1, exact: Math.E - 1 },
    { name: 'sin x on [0, \u03c0]', f: Math.sin, a: 0, b: Math.PI, exact: 2 },
    { name: '1 / (1 + 25x\u00b2) on [-1, 1]', f: x => 1 / (1 + 25 * x * x), a: -1, b: 1, exact: 0.4 * Math.atan(5) },
    { name: '|x - 0.3| on [-1, 1]', f: x => Math.abs(x - 0.3), a: -1, b: 1, exact: 1.09 },
    { name: '\u221ax on [0, 1]', f: Math.sqrt, a: 0, b: 1, exact: 2 / 3 },
];
const GQ_MAX = 30;
function gqRules(F, m) {                    // the three rules with m evaluations each (or null)
    return {
        gauss: gaussLegendre(F.f, F.a, F.b, m),
        simpson: m >= 3 && m % 2 ? simpson(F.f, F.a, F.b, m - 1) : null,
        trapezoid: m >= 2 ? trapezoid(F.f, F.a, F.b, m - 1) : null,
    };
}
function gqDraw() {
    const F = GQ_F[+document.getElementById('gqf').value], n = +document.getElementById('gqn').value;
    document.getElementById('gqnv').textContent = n;
    const { x, w } = gaussNodes(n), W = 480, L = 30, R = 450, T = 20, B = 170;
    const X = t => L + (t - F.a) / (F.b - F.a) * (R - L);
    const ts = Array.from({ length: 301 }, (_, k) => F.a + (F.b - F.a) * k / 300), ys = ts.map(F.f);
    const lo = Math.min(0, ...ys), hi = Math.max(...ys), Y = v => B - (v - lo) / (hi - lo || 1) * (B - T);
    const h = (F.b - F.a) / 2, mid = (F.a + F.b) / 2, wmax = Math.max(...w);
    let svg = '<svg viewBox="0 0 ' + W + ' 262" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the function, the Gauss points and their weights">';
    svg += '<line x1="' + L + '" y1="' + Y(0) + '" x2="' + R + '" y2="' + Y(0) + '" stroke="#999999"/>';
    svg += '<path d="M' + ts.map((t, k) => X(t).toFixed(1) + ',' + Y(ys[k]).toFixed(1)).join(' L') + '" fill="none" stroke="black" stroke-width="1.3"/>';
    x.forEach((z, i) => {
        const t = mid + h * z, sx = X(t);
        svg += '<line x1="' + sx + '" y1="' + Y(F.f(t)) + '" x2="' + sx + '" y2="' + Y(0) + '" stroke="#999999" stroke-dasharray="2,2"/>';
        svg += '<line x1="' + sx + '" y1="200" x2="' + sx + '" y2="' + (200 + 40 * w[i] / wmax) + '" stroke="blue" stroke-width="' + Math.max(1, Math.min(4, 60 / n)) + '"/>';
        svg += '<circle cx="' + sx + '" cy="' + Y(F.f(t)) + '" r="3.5" fill="red"/>';
    });
    svg += '<g transform="translate(' + L + ',256)">' + /*text 11 gray start the weights*/'' + '</g>';
    [F.a, F.b].forEach(t => svg += '<text x="' + X(t) + '" y="' + (B + 16) + '" text-anchor="middle" font-size="11" fill="gray">' + (+t.toFixed(3)) + '</text>');
    document.getElementById('gqfig').innerHTML = svg + '</svg>';

    // the error chart
    const E = v => v === null ? null : Math.max(Math.abs(v - F.exact), 1e-16);
    const S = { gauss: [], simpson: [], trapezoid: [] };
    for (let m = 1; m <= GQ_MAX; m++) { const r = gqRules(F, m); for (const k in S) if (r[k] !== null) S[k].push([m, E(r[k])]); }
    const gL = 60, gR = 450, gT = 15, gB = 200, gx = m => gL + (m - 1) / (GQ_MAX - 1) * (gR - gL), gy = e => gT + Math.log10(e) / -16 * (gB - gT);
    let g = '<svg viewBox="0 0 480 262" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the error of each rule against the number of evaluations">';
    g += '<line x1="' + gL + '" y1="' + gB + '" x2="' + gR + '" y2="' + gB + '" stroke="#999999"/><line x1="' + gL + '" y1="' + gT + '" x2="' + gL + '" y2="' + gB + '" stroke="#999999"/>';
    [[0, /*math 10 gray end 1*/''], [-4, /*math 10 gray end 10^{-4}*/''], [-8, /*math 10 gray end 10^{-8}*/''], [-12, /*math 10 gray end 10^{-12}*/''], [-16, /*math 10 gray end 10^{-16}*/'']].forEach(([p, power]) => g += '<g transform="translate(' + (gL - 6) + ',' + (gy(10 ** p) + 4) + ')">' + power + '</g>');
    [1, 10, 20, 30].forEach(m => g += '<text x="' + gx(m) + '" y="' + (gB + 14) + '" text-anchor="middle" font-size="10" fill="gray">' + m + '</text>');
    g += '<g transform="translate(' + ((gL + gR) / 2) + ',' + (gB + 32) + ')">' + /*text 11 gray middle evaluations*/'' + '</g>';
    g += '<line x1="' + gx(n) + '" y1="' + gT + '" x2="' + gx(n) + '" y2="' + gB + '" stroke="#999999" stroke-dasharray="4,3"/>';
    [['gauss', 'Gauss', 'blue'], ['simpson', 'Simpson', 'red'], ['trapezoid', 'trapezoid', 'black']].forEach(([k, name, c], i) => {
        g += '<path d="M' + S[k].map(([m, e]) => gx(m).toFixed(1) + ',' + gy(e).toFixed(1)).join(' L') + '" fill="none" stroke="' + c + '" stroke-width="1.5"/>';
        g += '<line x1="' + (gL + 110 * i) + '" y1="252" x2="' + (gL + 110 * i + 20) + '" y2="252" stroke="' + c + '" stroke-width="1.5"/><text x="' + (gL + 110 * i + 26) + '" y="256" font-size="12" fill="' + c + '">' + name + '</text>';
    });
    document.getElementById('gqerr').innerHTML = g + '</svg>';

    const r = gqRules(F, n), fmt = v => 'error ' + E(v).toExponential(1);
    document.getElementById('gqnote').textContent = F.name + ', measured ' + (n === 1 ? 'once' : n + ' times') + '. At the best places it is off by ' + fmt(r.gauss) + ', with curved lines ' + (r.simpson === null ? 'it needs an odd number from 3 on' : 'by ' + fmt(r.simpson)) + ', with straight lines ' + (r.trapezoid === null ? 'it needs at least two' : 'by ' + fmt(r.trapezoid)) + '.';
}
function gqInit() {
    document.getElementById('gqf').innerHTML = GQ_F.map((F, i) => '<option value="' + i + '">' + escapeHtml(F.name) + '</option>').join('');
    gqDraw();
}
'''
demo_html = r'''
<div id="demo">
  <label>curve <select id="gqf" onchange="gqDraw()"></select></label>
  <label>measurements <input type="range" id="gqn" min="1" max="30" value="5" style="width: 40%;" oninput="gqDraw()" /> <span id="gqnv">5</span></label>
  <div id="gqfig"></div>
  <p id="gqnote"></p>
  <div id="gqerr"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-69-99647-1">Calculation of Gauss Quadrature Rules</a> - Golub and Welsch (1969), the points and weights as an eigenvalue problem.</li>',
 '<li><a href="../fft/index.html">Fast Fourier Transform</a> - another place where the roots of a polynomial are the right points to sample.</li>',
 '<li><a href="../gauss-jordan/index.html">Gauss-Jordan Elimination</a> - Gauss\'s other algorithm on this site.</li>',
]
page('gaussian-quadrature/index.html', 'Gaussian Quadrature', body, 'cores/gaussian-quadrature.js', demo_js, demo_html, 'gqInit();', further)
