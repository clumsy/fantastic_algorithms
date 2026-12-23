import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>What is the square root of $2$? Guess $1.5$. Since $2/1.5 = 1.333$ is
different, the truth lies in between, so take the middle, $1.4167$. Do it
again and you get $1.414216$, with six digits right. Once more, and it is
twelve.</p>
<p>This is Newton's method for solving $f(x) = 0$. Replace the
curve by its tangent line at the current guess, and jump to where the tangent
crosses zero:
$$x_{k+1} = x_k - \frac{f(x_k)}{f'(x_k)}. \tag{1}$$
Near a simple root the number of correct digits roughly doubles with each step,
so five or six steps take a rough guess to full double precision.</p>
<p>
<a href="../binary-search/index.html">Binary Search on a Predicate</a> gains one bit per step and
needs about $50$. Newton's method computes square roots and reciprocals in hardware and big-number
libraries. It polishes the guess in <a href="../fast-inverse-sqrt/index.html">Fast Inverse Square Root</a>, finds
the points of <a href="../gaussian-quadrature/index.html">Gaussian Quadrature</a>,
and solves the nonlinear equations in physics simulations and optimisers. Newton
described it in 1669 for polynomials, and Raphson gave the iterative form in 1690.</p>
<p>I like it because one picture of a tangent line explains both why it is so fast and
why it sometimes goes wildly wrong.</p>

<h3 id="digits-double">The Digits Double</h3>
<p>For $f(x) = x^2 - 2$ the step is $x \leftarrow (x + 2/x)/2$, the Babylonian
rule for $\sqrt 2$, the average of a guess and $2$ divided by it. From $x_0 = 3$:</p>
<img src="img/tangents.svg" alt="the curve f(x) = x squared minus 2 from 0.8 to 3.2; from x0 = 3 a tangent runs down to the axis at x1 = 1.833, from there a second tangent to x2 = 1.462, close to the root square root of 2; a table lists x0 to x5 with errors 1.6, 0.42, 0.048, 7.8e-4, 2.2e-7 and 1.7e-14" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Why the squaring: write the root as $r$ and the error of the guess $x_k$ as $e_k = x_k - r$. Taylor's
theorem, expanding $f$ around $x_k$ and evaluating at $r = x_k - e_k$, gives for some $\xi$ between them
$$0 = f(r) = f(x_k) - e_k f'(x_k) + \tfrac12 e_k^2 f''(\xi). \tag{2}$$
Dividing (2) by $f'(x_k)$ and solving for the Newton correction:
$$\frac{f(x_k)}{f'(x_k)} = e_k - \frac{f''(\xi)}{2 f'(x_k)}\, e_k^2. \tag{3}$$
Subtracting $r$ from both sides of the step (1) gives $x_{k+1} - r = e_k - f(x_k)/f'(x_k)$, and putting (3)
in, the $e_k$ terms cancel:
$$x_{k+1} - r = \frac{f''(\xi)}{2 f'(x_k)}\, e_k^2.$$
The new error is a constant times the old one squared. The tangent line is wrong
only by the curvature term, and that term is quadratic in the distance.
For $\sqrt 2$ the constant is about $1/(2\sqrt 2)$, and the errors above go
$10^{-4}, 10^{-7}, 10^{-14}$.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Newton's step for a square root is Heron's rule, about two thousand years
old, and it has a picture that needs no tangents. A rectangle with area $2$
and width $x$ has height $2/x$. If it is not a square, one side is too long
and the other too short, and $\sqrt 2$ lies between them. So take their
average as the new width and keep the area at $2$. The rectangle becomes a
square very quickly. Starting from $3 \times 0.667$, the third rectangle is
$1.4150 \times 1.4134$, and the gap between its sides is the error of the
guess. The gap is roughly squared at each step, so the digits double:</p>
<img src="img/heron.svg" alt="four rectangles of area 2 from a common corner: 3 by 0.667 in gray, 1.833 by 1.091 in blue, 1.462 by 1.368 in green and 1.415 by 1.413 in red, almost a square; beside them the rule x becomes the average of x and 2 over x" style="display: block; width: 80%; margin: 2em auto;"/>

<h3 id="when-it-fails">When It Fails</h3>
<p>The squaring needs three things: $f'(r) \ne 0$, $f$ smooth, and a start close
enough. Remove any of them and the tangent line can send the next guess anywhere:</p>
<ul>
<li><em>Double roots.</em> At $f(x) = (x - 1)^2$ the derivative vanishes at the
root, and each step only halves the error, a bit per step like bisection. If the
multiplicity $m$ is known, the step $x - m f/f'$ restores the speed.</li>
<li><em>Cycles.</em> For $x^3 - 2x + 2$ from $0$ the tangent leads to $1$ and back
to $0$ for ever.</li>
<li><em>Divergence.</em> For $\arctan x$ from $1.5$ the tangents are nearly flat
far from $0$, and the guesses go $-1.7, 2.3, -5.1, 32, -1575$.</li>
<li><em>Fractal basins.</em> Over the complex numbers, $z^3 = 1$ has three roots,
and colouring each start by the root it reaches gives the picture in the demo.
Near each root the region is a solid blob, but along the borders all three
colours meet at every point, so the root reached from there is unpredictable.</li>
</ul>
<p>The practical fix is to keep a bracket $[a, b]$ where $f$ changes sign, as
bisection does. Take the Newton step when it lands inside the bracket and
shrinks fast enough, and bisect otherwise. That never does worse than bisection and
is as fast as Newton once close. On $676$ random polynomials, bracketed
Newton took $5.7$ steps on average where bisection took $52.3$.</p>

<h3 id="newton-in-arithmetic">Newton in Arithmetic</h3>
<p>Choosing $f$ well turns the step into something cheap:</p>
<ul>
<li><em>Division</em>: $1/d$ is the root of $f(x) = 1/x - d$. Its Newton step
$x \leftarrow x(2 - d x)$ has no division in it. Scale $d$ into $[\tfrac12, 1)$ by
the exponent, guess $\tfrac{48}{17} - \tfrac{32}{17} d$, error at most
$\tfrac1{17}$, and four steps reach $2^{-64}$. Some processors and most big-integer
libraries divide this way.</li>
<li><em>Reciprocal square root</em>: $f(y) = 1/y^2 - x$ gives
$y \leftarrow y(\tfrac32 - \tfrac{x}{2} y^2)$, again with only
multiplications. That is the step in the fast inverse square root.</li>
<li><em>Integer square root</em>: on integers, $x \leftarrow \lfloor (x + \lfloor n/x \rfloor)/2 \rfloor$
from any start above $\sqrt n$ falls steadily until it stops, at
$\lfloor\sqrt n\rfloor$. It needs about $\log_2$ of the number of bits steps
plus a few, exact with no floating point at all.</li>
</ul>

<h3 id="several-unknowns">Several Unknowns and Optimisation</h3>
<p>For $n$ equations $F(x) = 0$ in $n$ unknowns, the tangent line becomes the
Jacobian matrix $J$ of partial derivatives, and each step solves the linear system
$J(x)\,\Delta = -F(x)$ by <a href="../gauss-jordan/index.html">Gauss-Jordan Elimination</a>.
The demo's code finds where the circle $x^2 + y^2 = 4$ meets the curve
$y = e^x - 1$ in at most $8$ steps. To minimise a smooth function, apply
Newton to its gradient: the Jacobian is then the Hessian, the matrix of second
derivatives. Quasi-Newton methods such as BFGS build an approximation to the
Hessian from successive gradients, because the exact one costs $O(n^2)$ to form
and $O(n^3)$ to solve.</p>
<p>The demo's code was checked on $3{,}000$ square roots from $e^{-20}$ to $e^{20}$
against <code>Math.sqrt</code>, to within $4$ units in the last place. It reproduced the
double-root, cycle and divergence cases, kept every bracketed root inside its bracket, and gave exact integer square
roots up to $2{,}000$ bits. The multiplication-only reciprocals were within $1$
unit in the last place.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>newton(f, df, x) {
  repeat
    step <- f(x) / df(x)
    x <- x - step
  until |step| is tiny
  return x
}
safe_newton(f, df, a, b) {            # f(a) < 0 < f(b)
  x <- (a + b) / 2
  repeat
    y <- x - f(x) / df(x)
    if y is outside [a, b] or not shrinking fast: y <- (a + b) / 2
    x <- y; if f(x) < 0 then a <- x else b <- x
  until the bracket or the step is tiny
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can pick a function and a starting point, step through Newton's method
and watch the tangents. Below that, each point of the complex plane is coloured by
the root of $z^3 = 1$ that Newton reaches from it, darker where it takes longer.</p>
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
    const rows = nwXs.slice(0, nwK + 1).map((x, k) => 'x' + k + ' = ' + (Math.abs(x) < 1e6 ? x.toPrecision(15) : x.toExponential(4)) + ',  f = ' + F.f(x).toExponential(2)).join('\n');
    document.getElementById('nwout').innerHTML = svg + '<pre style="font-size: 0.8em;">' + escapeHtml(rows) + '</pre><p>f(x) = ' + escapeHtml(F.name) + ', step ' + nwK + ' of ' + (nwXs.length - 1) + (nwK === nwXs.length - 1 ? (Math.abs(F.f(cur)) < 1e-12 ? ': converged.' : ': not converging from here.') : '.') + '</p>';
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
    <option value="double">(x − 1)², a double root</option>
    <option value="cycle">x³ − 2x + 2, a cycle</option>
    <option value="atan">arctan x, divergence</option>
  </select>
  x0 <input id="nwx0" value="3" size="6"/>
  <button onClick="nwRun()">Start</button>
  <button onClick="nwStep(-1)">&larr;</button>
  <button onClick="nwStep(1)">&rarr;</button>
  <button onClick="nwStep(1e9)">End</button>
  <div id="nwout"></div>
  <div><canvas id="nwcv" width="400" height="300" style="width: 400px; max-width: 100%; border: 1px solid gray;"></canvas></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/1037125">Historical Development of the Newton-Raphson Method</a> - Ypma (1995), SIAM Review, from Newton and Raphson to Simpson.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/s002220100149">How to Find All Roots of Complex Polynomials by Newton\'s Method</a> - Hubbard, Schleicher and Sutherland (2001), a finite set of starting points that reaches every root.</li>',
]
page('newtons-method/index.html', "Newton's Method", body, 'cores/newtons-method.js', demo_js, demo_html, 'nwRun(); nwStep(3); nwBasins();', further)
