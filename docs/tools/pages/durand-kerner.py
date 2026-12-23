import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Five guests look for five chairs in the dark. If each searches alone, two
may end up at the same chair and one chair stays empty. If they push each
other away when they get too close, everybody finds one. The roots of a
polynomial can be found in the same way, all at once.</p>
<p>This post describes the Durand-Kerner method, which finds all $n$ complex roots of a degree-$n$
polynomial at once. It keeps $n$ guesses and moves each of them by a step that also depends on where the
others are. It also covers Aberth's refinement, which converges faster.</p>
<p>
<a href="../newtons-method/index.html">Newton's Method</a> finds one root from one start. To get all of them,
you would have to divide each root out and start again, and the rounding errors of each division pile up on
the next root. Durand-Kerner needs no division of the polynomial and no starting guesses beyond a circle.
Weierstrass described the iteration in 1891, and Durand (1960) and Kerner (1966) rediscovered it as a
practical method. Aberth's 1973 version is the core of MPSolve, one of the most reliable polynomial
solvers. Polynomial roots give the poles of filters and control systems, the eigenvalues of small matrices
through their characteristic polynomial, and the intersections of curves.</p>
<p>I like it because its update looks
too simple to work, yet the guesses behave like charges that repel each other into place.</p>

<h3 id="all-roots-at-once">All Roots at Once</h3>
<p>Make the polynomial monic, so $p(z) = \prod_j (z - r_j)$. If every guess but $z_i$ were already exact,
$z_j = r_j$ for $j \ne i$, then $p(z_i) = (z_i - r_i) \prod_{j \ne i}(z_i - z_j)$, and dividing $p(z_i)$ by
$\prod_{j \ne i}(z_i - z_j)$ would leave exactly $z_i - r_i$, the error of $z_i$.
So update every guess with
$$z_i \leftarrow z_i - \frac{p(z_i)}{\prod_{j \ne i} (z_i - z_j)}.$$
Take $x^2 - 3x + 2$, with roots $1$ and $2$, and guess $0$ and $4$. The
guesses move to $0.5$ and $2.5$, then to $0.875$ and $2.125$, then to
$0.9875$ and $2.0125$.</p>
<p>Near the roots this converges quadratically, like Newton's method. The denominator is the derivative of $p$ if the other guesses
were exact, and it also pushes guesses apart. Two guesses heading for the same root make their
denominators small, and their steps throw them away from each other.</p>
<p>Start the guesses spread on a circle that contains all the roots. Fujiwara's bound
$|z| \le 2 \max_i |a_i/a_0|^{1/i}$ gives the radius. Rotate the angles off the real axis. For a polynomial
with real coefficients, real starting guesses stay real for ever, and on $x^2 + 1$ the demo's code confirmed
it: from $1$ and $-3$ the guesses wandered along the real line and never found $\pm i$. From the
circle they converged at once. For a degree-7 example:</p>
<img src="img/paths.svg" alt="seven coloured paths in the complex plane, each starting on a dashed circle of radius 2.61 and ending on one of seven roots marked with crosses, after 14 iterations; some paths swing past other roots before settling" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="aberth">Aberth's Method</h3>
<p>Aberth's iteration takes Newton's step $w_i = p(z_i)/p'(z_i)$ and corrects it for the other guesses:
$$z_i \leftarrow z_i - \frac{w_i}{1 - w_i \sum_{j \ne i} \frac{1}{z_i - z_j}}.$$
This is Newton's method applied to $p(z) / \prod_{j \ne i} (z - z_j)$, a function with the other
guesses' roots divided out. It converges cubically near simple roots, and in place, using each new
guess as soon as it is computed. On $400$ random polynomials of degree $1$ to $20$ with known roots, Durand-Kerner
took $30.1$ iterations on average and Aberth $15.0$, and both found every root to within $2 \times 10^{-10}$.</p>

<h3 id="when-to-stop">When to Stop</h3>
<p>A guess cannot be closer to a root than the rounding error of evaluating $p$ allows. The demo's code stops
moving a guess once $|p(z)|$ falls below about $4 n \varepsilon \sum |a_k| |z|^{n-k}$, the error
Horner's rule can make, and gives it one more step. A tolerance on the step size instead stalled
on $13\%$ of the random polynomials, which then ran to the iteration limit.</p>
<p>Two cases are hard, whatever the method:</p>
<ul>
<li><em>Multiple roots.</em> At a double root the convergence slows to linear, and only about half of the
digits can be trusted: a root of multiplicity $m$ is only determined to $\varepsilon^{1/m}$. The demo's
double root at $1$ came out with error $4 \times 10^{-8}$, about the square root of the
$2 \times 10^{-16}$ precision.</li>
<li><em>Ill-conditioned roots.</em> Wilkinson's polynomial $(x - 1)(x - 2)\cdots(x - 20)$ has coefficients
up to $1.4 \times 10^{19}$, beyond the $2^{53}$ that doubles store exactly. The rounding alone moved its middle
roots by up to $0.55$. Changing the $x^{19}$ coefficient by $2^{-23}$ turned ten of them into complex
pairs with imaginary parts up to $2.8$. The roots were found correctly. It was the polynomial that the
computer stored that differed. Libraries such as MPSolve detect this and switch to more digits.</li>
</ul>
<p>The other route to all roots is to build the companion matrix, whose eigenvalues are the roots, and run
a QR eigenvalue algorithm. That is what <code>numpy.roots</code> does, at $O(n^3)$, against $O(n^2)$ per
iteration here. Durand-Kerner and Aberth suit high degrees and multiple precision.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>durand_kerner(a[0..n]) {              # p(z) = a0 z^n + ... + an
  divide all a by a0
  r <- 2 max |a_i|^(1/i)              # Fujiwara: every root has |z| <= r
  z_k <- r * exp(i * (2 * pi * k / n + 0.4))  for k = 0..n-1
  repeat until every z_k is done {
    for each k not done:
      if |p(z_k)| is at rounding level: mark done after one more step
      z_k <- z_k - p(z_k) / prod_{j != k} (z_k - z_j)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter polynomial coefficients and watch the guesses move to the roots, step by step,
with either method.</p>
'''
demo_js = ESC + r'''

let dkHist = null, dkStep = 0, dkC = null;
function dkParse() {
    const parts = document.getElementById('dkc').value.split(',').map(s => s.trim()).filter(s => s.length);
    const c = parts.map(s => {
        const t = s.replace(/\s+/g, '');
        if (/^[-+]?(\d+\.?\d*|\.\d+)(e[-+]?\d+)?$/i.test(t)) return [Number(t), 0];
        const m = t.match(/^([-+]?(?:\d+\.?\d*|\.\d+)(?:e[-+]?\d+)?)?([-+](?:\d+\.?\d*|\.\d+)?(?:e[-+]?\d+)?)i$/i) || t.match(/^()([-+]?(?:\d+\.?\d*|\.\d+)?)i$/i);
        if (!m) return null;
        const im = m[2] === '' || m[2] === '+' ? 1 : m[2] === '-' ? -1 : Number(m[2]);
        return [m[1] ? Number(m[1]) : 0, im];
    });
    if (c.length < 2 || c.length > 41 || c.some(a => !a || !isFinite(a[0]) || !isFinite(a[1])) || (c[0][0] === 0 && c[0][1] === 0)) return null;
    return c;
}
function dkRun() {
    const out = document.getElementById('dkout'), c = dkParse();
    if (!c) { out.textContent = 'Enter 2 to 41 coefficients, highest degree first, separated by commas, e.g. 1, 0, 0, -1 or 1, 2i, -3. The first must be nonzero.'; return; }
    dkC = c;
    const method = document.getElementById('dkm').value;
    if (method === 'dk') { const r = durandKerner(c, { trace: true }); dkHist = r.history; }
    else {                                    // record Aberth one sweep at a time
        dkHist = [startPoints(monic(c))]; let z = dkHist[0].map(a => a.slice());
        for (let k = 0; k < 500; k++) { const r = aberth(c, { start: z, maxIter: 1 }); z = r.roots.map(a => a.slice()); dkHist.push(z); if (r.converged || dkHist[dkHist.length - 1].every((q, i) => cabs(csub(q, dkHist[dkHist.length - 2][i])) <= 1e-15 * Math.max(1, cabs(q)))) break; }
    }
    dkStep = dkHist.length - 1; dkDraw();
}
function dkGo(d) { if (!dkHist) return; dkStep = Math.max(0, Math.min(dkHist.length - 1, dkStep + d)); dkDraw(); }
function dkDraw() {
    const all = dkHist.flat(), R = Math.max(1e-9, ...all.map(cabs)) * 1.08, W = 360, S = W / 2 / R, X = q => W / 2 + q[0] * S, Y = q => W / 2 - q[1] * S;
    const cols = ['#d63031', '#2962ff', '#27ae60', '#e67e22', '#8e44ad', '#8b4513', '#7f8c8d', '#c0392b', '#16a085', '#2c3e50'];
    let svg = '<svg viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg"><line x1="0" y1="' + W / 2 + '" x2="' + W + '" y2="' + W / 2 + '" stroke="gray" stroke-opacity="0.4"/><line x1="' + W / 2 + '" y1="0" x2="' + W / 2 + '" y2="' + W + '" stroke="gray" stroke-opacity="0.4"/>';
    const n = dkHist[0].length;
    for (let i = 0; i < n; i++) {
        const col = cols[i % cols.length], pts = dkHist.slice(0, dkStep + 1).map(z => X(z[i]).toFixed(1) + ',' + Y(z[i]).toFixed(1)).join(' ');
        svg += '<polyline points="' + pts + '" fill="none" stroke="' + col + '" stroke-width="1.2"/><circle cx="' + X(dkHist[0][i]) + '" cy="' + Y(dkHist[0][i]) + '" r="3" fill="none" stroke="' + col + '"/><circle cx="' + X(dkHist[dkStep][i]) + '" cy="' + Y(dkHist[dkStep][i]) + '" r="3.5" fill="' + col + '"/>';
    }
    svg += '</svg>';
    const z = dkHist[dkStep], fmt = q => q[0].toPrecision(10) + (Math.abs(q[1]) < 1e-12 * Math.max(1, Math.abs(q[0])) ? '' : (q[1] < 0 ? ' − ' : ' + ') + Math.abs(q[1]).toPrecision(10) + 'i');
    const res = z.map(q => cabs(horner(monic(dkC), q)));
    document.getElementById('dkout').innerHTML = svg + '<p>Iteration ' + dkStep + ' of ' + (dkHist.length - 1) + '. Guesses, with |p(z)| for the monic polynomial:</p><pre style="font-size: 0.8em;">' + escapeHtml(z.map((q, i) => fmt(q) + '    |p| = ' + res[i].toExponential(1)).join('\n')) + '</pre>';
}
'''
demo_html = r'''
<div id="demo">
  coefficients <input id="dkc" value="1, 0, 0, 0, 0, -1" size="40"/>
  <select id="dkm" onchange="dkRun()"><option value="dk">Durand-Kerner</option><option value="ab">Aberth</option></select>
  <button onClick="dkRun()">Solve</button>
  <button onClick="dkGo(-1e9)">Start</button>
  <button onClick="dkGo(-1)">&larr;</button>
  <button onClick="dkGo(1)">&rarr;</button>
  <button onClick="document.getElementById('dkc').value='1, -10, 35, -50, 24, 0, 0, 1';dkRun()">Example</button>
  <div id="dkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF02162564">Ein Gesamtschrittverfahren zur Berechnung der Nullstellen von Polynomen</a> - Kerner (1966), Numerische Mathematik.</li>',
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1973-0329236-7">Iteration Methods for Finding All Zeros of a Polynomial Simultaneously</a> - Aberth (1973), Mathematics of Computation.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF02207694">Numerical Computation of Polynomial Zeros by Means of Aberth\'s Method</a> - Bini (1996), Numerical Algorithms, the method behind MPSolve.</li>',
]
page('durand-kerner/index.html', 'Durand-Kerner: All Roots of a Polynomial', body, 'cores/durand-kerner.js', demo_js, demo_html, 'dkRun();', further)
