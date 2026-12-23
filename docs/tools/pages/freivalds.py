import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Somebody hands you the product of two $1000 \times 1000$ matrices.
Is it right? Doing the multiplication again the schoolbook way takes a
billion multiplications. Freivalds' algorithm takes $60$ million, and
leaves less than one chance in a million of being fooled.</p>
<p>It checks a claimed product without computing it. For $n \times n$
matrices, multiplying costs $n^3$ multiplications and checking the
claimed answer $C$ costs $3n^2$ per round. A wrong $C$ survives each
round with probability at most $\frac{1}{2}$, so twenty rounds are
plenty.
I'm fond of it because verifying is often far cheaper than computing,
and this is the cleanest example of that.</p>

<h3 id="one-random-vector">One Random Vector</h3>
<p>If $AB = C$, then $A(Bx) = Cx$ for every vector $x$. Pick $x$ at
random with entries $0$ or $1$ and compare the two sides. Each side is
a matrix-vector product, so the comparison costs three of those, never
a matrix-matrix product. Here $C$ is wrong in one entry, row $2$,
column $3$ (red):</p>
<img src="img/check.svg" alt="A(Bx) and Cx differ in the second entry for x = (1, 0, 1)" style="display: block; width: 85%; margin: 2em auto;"/>
<p>The vector $x = (1, 0, 1)$ includes column $3$, so the error shows
up in the second entry: $13$ against $14$. With $x = (1, 1, 0)$ the
error would have been invisible. A single wrong entry in column $j$ is
caught exactly when $x_j = 1$, half of the time; the demo's code caught
one in $49.3\%$ of $4{,}000$ single rounds.</p>

<h3 id="why-one-half">Why One Half</h3>
<p>Think of $x$ as a row of switches, one for each column. Take a column
that holds an error and leave all the other switches as they are. Its
switch adds the error or leaves it out, so the result differs between
on and off, and at most one of the two can look right.</p>
<p>Let $D = AB - C$. The check fails to notice exactly when $Dx = 0$.
If $D$ is not zero, some entry $d_{ij} \neq 0$. Fix every entry of
$x$ except $x_j$. The $i$-th entry of $Dx$ is then $d_{ij} x_j$ plus a
constant, and at most one of the two choices $x_j = 0$ or $x_j = 1$
can make it zero. So a wrong $C$ passes with probability at most
$\frac{1}{2}$, and $k$ independent rounds pass with probability at most
$2^{-k}$. A check can only err in one direction: a correct $C$ always
passes.</p>
<p>The same idea, generalised to polynomials, is the Schwartz-Zippel
lemma: a non-zero polynomial of degree $d$ vanishes at a random point
of a set of size $S$ with probability at most $d / S$. It tests
whether two complicated formulas are identical by evaluating both at a
random point.</p>
<p>For $1000 \times 1000$ integer matrices, the demo's code computed
the product in $857$ milliseconds in Node, and $20$ rounds of checking
took $93$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>freivalds(A, B, C, rounds) {
  repeat rounds times {
    let x = random vector with entries in {0, 1}
    if A(Bx) != Cx then return "AB != C"      # certainly
  }
  return "AB = C"                              # wrong with probability <= 2^-rounds
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can build random $n \times n$ matrices, compute their
product, optionally corrupt one entry, and check it. The second button
runs many single rounds to show the catch rate.</p>
'''
demo_js = ESC + r'''

let fv = null;
function fvBuild() {
    const n = Math.max(2, Math.min(800, parseInt(document.getElementById('fvn').value, 10) || 300));
    const R = () => Array.from({ length: n }, () => Array.from({ length: n }, () => Math.floor(Math.random() * 21) - 10));
    const A = R(), B = R();
    let t = performance.now(); const C = matMul(A, B); const tm = performance.now() - t;
    fv = { n, A, B, C, tm, wrong: null };
    if (document.getElementById('fvwrong').checked) { const i = Math.floor(Math.random() * n), j = Math.floor(Math.random() * n); C[i][j] += 1; fv.wrong = [i, j]; }
    fvCheck();
}
function fvCheck() {
    if (!fv) return;
    const st = { rounds: 0 }, t = performance.now(), r = freivalds(fv.A, fv.B, fv.C, 20, st), tc = performance.now() - t;
    document.getElementById('fvout').innerHTML = '<p>n = ' + fv.n + '. Computing AB took ' + fv.tm.toFixed(1) + ' ms; ' +
        (fv.wrong ? 'then entry (' + (fv.wrong[0] + 1) + ', ' + (fv.wrong[1] + 1) + ') of C was changed by 1. ' : 'C is the correct product. ') +
        'Freivalds: <b>' + (r.equal ? 'AB = C' : 'AB ≠ C') + '</b> after ' + st.rounds + ' round' + (st.rounds > 1 ? 's' : '') + ' (' + tc.toFixed(1) + ' ms)' +
        (r.equal ? '' : ', seen in row ' + (r.row + 1)) + '.</p>';
}
function fvRate() {
    if (!fv || !fv.wrong) { document.getElementById('fvout').innerHTML = '<p>build with one wrong entry first</p>'; return; }
    let caught = 0; const trials = 500;
    for (let t = 0; t < trials; t++) if (!freivalds(fv.A, fv.B, fv.C, 1).equal) caught++;
    document.getElementById('fvout').innerHTML += '<p>Single rounds that caught the error: ' + caught + ' of ' + trials + ' (' + (100 * caught / trials).toFixed(1) + '%).</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>n <input type="number" id="fvn" value="300" min="2" max="800" style="width: 5em;" /></label>
  <label><input type="checkbox" id="fvwrong" checked /> one wrong entry</label>
  <button onClick="fvBuild()">Build and check</button>
  <button onClick="fvRate()">500 single rounds</button>
  <div id="fvout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Freivalds%27_algorithm">Freivalds\' algorithm</a> - Wikipedia; the original is Freivalds\' 1977 IFIP paper, "Probabilistic machines can use less running time".</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/322217.322225">Fast Probabilistic Algorithms for Verification of Polynomial Identities</a> - Schwartz (1980), the polynomial version.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-09519-5_73">Probabilistic Algorithms for Sparse Polynomials</a> - Zippel (1979), the same lemma found independently.</li>',
]
page('freivalds/index.html', "Freivalds' Algorithm", body, 'cores/freivalds.js', demo_js, demo_html, 'fvBuild();', further)
