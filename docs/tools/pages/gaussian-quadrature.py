import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You may measure a function at five places. From those five numbers you
have to say how large the area under its curve is. Where do you measure?
Evenly spaced points look like the obvious choice, and you can do far
better.</p>
<p>Gaussian quadrature chooses the places. It approximates an
integral $\int_a^b f(x)\,dx$ by a weighted sum of $n$ values of $f$.
The trapezoid rule and Simpson's rule sample $f$ at equally spaced
points; Gauss lets the points move as well, and with $n$ points chosen
well, integrates every polynomial of degree up to $2n - 1$ exactly.</p>
<p>For
smooth functions the error falls faster than any power of $n$: five
evaluations of $e^x$ on $[0, 1]$ err by $6.5 \cdot 10^{-13}$, where
Simpson's rule with five errs by $3.7 \cdot 10^{-5}$ and the trapezoid
rule by $8.9 \cdot 10^{-3}$. When each evaluation of $f$ is a
simulation or a solve of some equation, that difference is the whole
budget.</p>
<p>Finite element codes, physics and statistics libraries use it
for exactly that reason. Gauss published it in 1814; Jacobi explained it
with orthogonal polynomials in 1826.</p>
<p>I like it because the best places to
sample turn out to be the roots of a polynomial that nobody asked
about.</p>

<h3 id="counting-the-freedom">Counting the Freedom</h3>
<p>A rule $\sum_{i=1}^n w_i f(x_i)$ has $2n$ numbers to choose: $n$
points and $n$ weights. A polynomial of degree $2n - 1$ has $2n$
coefficients, so it is plausible that the rule can be made exact for
all of them, and no more: for $f(x) = \prod_i (x - x_i)^2$, of degree
$2n$, the integral is positive while every sample is zero. Fixing the
points in advance, as Newton-Cotes rules like Simpson's do, wastes half
the freedom, and $n$ equally spaced points are only exact up to degree
$n - 1$, or $n$ for odd $n$.</p>
<p>With two points you can find the rule yourself. On $[-1, 1]$, put them
at $-t$ and $t$ with weight $1$ each, so that the constant $1$ gives $2$.
Then $x$ and $x^3$ cancel and give $0$, as they should. For $x^2$ the
integral is $\frac23$ and the rule gives $2t^2$, so
$t = 1/\sqrt3 \approx 0.577$. Two samples, and every cubic comes out
exactly.</p>
<p>On $[-1, 1]$ the right points are the roots of the Legendre
polynomial $P_n$, the polynomial of degree $n$ that is orthogonal to
every polynomial of lower degree: $\int_{-1}^1 P_n(x) q(x)\,dx = 0$
whenever $q$ has degree below $n$. To see why, divide any $f$ of degree
at most $2n - 1$ by $P_n$: $f = q P_n + r$ with $q$ and $r$ of degree
below $n$. The integral of $q P_n$ is zero by orthogonality, and the
rule's sum for it is zero too, since $P_n$ vanishes at every point. What
remains is $r$, and $n$ points with the right weights integrate a
polynomial of degree below $n$ exactly, because such a polynomial is
determined by its $n$ values.</p>
<p>The weights come out as
$w_i = 2 / \big((1 - x_i^2) P_n'(x_i)^2\big)$, all positive, and they
add up to $2$, the length of the interval. For $n = 5$:</p>
<img src="img/nodes.svg" alt="the Legendre polynomial P5 on [-1, 1] crossing zero five times; the crossings are the Gauss points, and stems below them show the weights 0.237, 0.479, 0.569, 0.479, 0.237" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="finding-the-points">Finding the Points</h3>
<p>$P_n$ and its derivative come from the three-term recurrence
$k P_k(x) = (2k - 1)\,x P_{k-1}(x) - (k - 1) P_{k-2}(x)$, starting from
$P_0 = 1$ and $P_1 = x$, in $O(n)$ operations. The roots are close to
$\cos\big(\pi (i + 3/4) / (n + 1/2)\big)$, so Newton's method started
there converges to each root in a handful of steps. The roots are
symmetric about $0$, so only half need computing, and the whole table
costs $O(n^2)$. It does not depend on $f$, so a program computes it once
per $n$ and keeps it. For an interval $[a, b]$ the points stretch
linearly to $\frac{a + b}{2} + \frac{b - a}{2} x_i$ and the sum is
multiplied by $\frac{b - a}{2}$. Golub and Welsch showed in 1969 that
the points are also the eigenvalues of a tridiagonal matrix built from
the recurrence's coefficients, which is how libraries handle the other
weight functions of the same family: Gauss-Hermite for $e^{-x^2}$ on the
whole line, Gauss-Laguerre for $e^{-x}$ on $[0, \infty)$.</p>

<h3 id="when-it-works">When It Works</h3>
<p>The error of the $n$-point rule on $[a, b]$ is
$\frac{(b - a)^{2n + 1} (n!)^4}{(2n + 1) ((2n)!)^3} f^{(2n)}(\xi)$ for
some $\xi$ in the interval, so it shrinks like $(b - a)^{2n}/4^{2n}$
divided by $(2n)!$ times the size of the $2n$-th derivative. For
analytic functions such as $e^x$ and $\sin x$ the error falls
geometrically and fast. For $1 / (1 + 25 x^2)$, whose equally spaced
interpolation diverges, it still falls geometrically, but slowly: the
function has poles at $\pm i/5$, close to the interval, and 30 points
leave an error of about $7 \cdot 10^{-6}$.
For functions with a kink or a singular derivative, like $|x - 0.3|$ or
$\sqrt{x}$, there is no high derivative to lean on, and Gauss converges
at a polynomial rate like the other rules, only with a better constant.
The cure is to split the interval at the trouble and apply the rule on
each piece, which is what adaptive integrators do. Here are the errors on
$e^x$ over $[0, 1]$ against the number of evaluations: Gauss reaches
the limit of double precision with six.</p>
<img src="img/errors.svg" alt="error against evaluations on a log scale: the trapezoid rule falls slowly, Simpson faster, and Gauss falls to 1e-16 by six evaluations" style="display: block; width: 60%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>gauss_nodes(n) {
  for i in 0 .. ceil(n / 2) - 1 {
    z <- cos(pi * (i + 0.75) / (n + 0.5))
    repeat: p, dp <- P_n(z), P_n'(z) by the recurrence; z <- z - p / dp
    until the step is below machine precision
    x[i], x[n - 1 - i] <- -z, z
    w[i], w[n - 1 - i] <- 2 / ((1 - z^2) * dp^2)
  }
  return x, w
}

gauss_legendre(f, a, b, n) {
  x, w <- gauss_nodes(n)        # once per n
  h, m <- (b - a) / 2, (a + b) / 2
  return h * sum over i of w[i] * f(m + h * x[i])
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Pick a function and the number of points. The top figure shows the
function, the Gauss points on it and their weights as stems. The bottom
one shows the error of each rule against the number of evaluations, up
to 30, with the chosen $n$ marked. Errors below $10^{-16}$ are drawn at
$10^{-16}$.</p>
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
    document.getElementById('gqnote').textContent = F.name + ' with ' + n + ' evaluation' + (n > 1 ? 's' : '') + ': Gauss ' + fmt(r.gauss) + ', Simpson ' + (r.simpson === null ? 'needs an odd number (at least 3) of points' : fmt(r.simpson)) + ', trapezoid ' + (r.trapezoid === null ? 'needs at least 2 points' : fmt(r.trapezoid)) + '.';
}
function gqInit() {
    document.getElementById('gqf').innerHTML = GQ_F.map((F, i) => '<option value="' + i + '">' + escapeHtml(F.name) + '</option>').join('');
    gqDraw();
}
'''
demo_html = r'''
<div id="demo">
  <label>function <select id="gqf" onchange="gqDraw()"></select></label>
  <label>points <input type="range" id="gqn" min="1" max="30" value="5" style="width: 40%;" oninput="gqDraw()" /> <span id="gqnv">5</span></label>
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
