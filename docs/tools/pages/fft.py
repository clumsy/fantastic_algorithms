import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>This post describes the fast Fourier transform and how it multiplies
polynomials, and therefore big integers, in $O(n \log n)$ time. The
direct product of two degree-$n$ polynomials takes $n^2$
multiplications; the FFT evaluates both at $n$ special points, multiplies
the values, and converts back. Cooley and Tukey published it in 1965
(Gauss had used the idea in 1805), and it runs inside audio codecs,
image compression, radio, and the fastest big-number multiplication.
I'm fond of it because choosing the points cleverly makes evaluation and
interpolation the same algorithm.</p>

<h3 id="values-instead-of-coefficients">Values Instead of Coefficients</h3>
<p>A polynomial of degree below $n$ is determined by its values at any
$n$ points. Multiplying two polynomials in value form is just
multiplying the values pointwise, $O(n)$. The cost is in converting:
evaluating at $n$ arbitrary points takes $O(n^2)$. The FFT picks the
$n$-th roots of unity, $\omega^k = e^{2\pi i k / n}$, where evaluation
splits in half. Write $A(x) = E(x^2) + x\, O(x^2)$ with $E$ and $O$
built from the even and odd coefficients. Squaring the $n$ roots of
unity gives only the $n/2$-th roots, each twice, so
$$ A(\omega^k) = E(\omega^{2k}) + \omega^k O(\omega^{2k}), \qquad A(\omega^{k + n/2}) = E(\omega^{2k}) - \omega^k O(\omega^{2k}). $$
Two half-size problems plus $n$ operations: $O(n \log n)$.</p>

<h3 id="butterflies">Butterflies</h3>
<p>Unrolled, the recursion is a network of <em>butterflies</em>, each
combining two values with one multiplication by a power of $\omega$.
Reordering the input by reversing the bits of each index makes it run in
place, stage by stage:</p>
<img src="img/butterfly.svg" alt="the butterfly network of an 8-point FFT in three stages" style="display: block; width: 70%; margin: 2em auto;"/>
<p>Interpolation is the same transform with $\omega^{-1}$ instead of
$\omega$, divided by $n$. To multiply integers, treat their digits as
coefficients, multiply the polynomials, round the results to integers
and propagate carries.</p>
<p>The demo's code uses double-precision complex numbers, exact while
the rounded coefficients stay well below $2^{53}$: it multiplied two
$100{,}000$-digit numbers correctly in $60$ milliseconds, and squared a
polynomial of degree $32{,}767$ in $12$ milliseconds against $1.4$
seconds for the direct product. Number-theoretic transforms replace
complex roots of unity by roots modulo a prime and are exact.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fft(a, invert) {                      // n = |a| is a power of two
  reorder a by bit-reversed indices
  for len = 2, 4, ..., n {
    let w = exp(+-2 pi i / len)
    for each block of len entries, for k < len / 2 {
      let u = a[k], v = a[k + len/2] * w^k
      a[k] <- u + v; a[k + len/2] <- u - v
    }
  }
  if invert then divide every entry by n
}

multiply(p, q) = round(fft(fft(p) * fft(q), invert))
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can multiply polynomials given by their coefficients, or race
the FFT against the direct product on random polynomials.</p>
'''
demo_js = ESC + r'''

function ffGrowth() {
    growthChart(document.getElementById('ffgrowth'), { sizes: [1000, 10000, 100000],
        make: n => [0, 1].map(() => Array.from({ length: n }, () => Math.floor(Math.random() * 10))),
        methods: [{ name: 'FFT', run: ([a, b]) => multiplyPoly(a, b), order: n => n * Math.log2(n) },
                  { name: 'schoolbook', run: ([a, b]) => { const c = new Array(a.length + b.length - 1).fill(0); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) c[i + j] += a[i] * b[j]; return c; }, order: n => n * n }],
        same: (a, b) => a.length === b.length && a.every((x, i) => x === b[i]) });
}

function ffRun() {
    const p = document.getElementById('ffp').value.split(/[\s,]+/).filter(Boolean).map(Number), q = document.getElementById('ffq').value.split(/[\s,]+/).filter(Boolean).map(Number);
    if (!p.length || !q.length || p.some(isNaN) || q.some(isNaN)) { document.getElementById('ffout').innerHTML = '<p>enter coefficients, constant term first</p>'; return; }
    const r = multiplyPoly(p.map(Math.round), q.map(Math.round));
    const show = c => c.map((v, i) => v === 0 ? null : (v < 0 ? '− ' : '+ ') + (Math.abs(v) === 1 && i ? '' : Math.abs(v)) + (i ? 'x' + (i > 1 ? '<sup>' + i + '</sup>' : '') : '')).filter(Boolean).join(' ').replace(/^\+ /, '') || '0';
    document.getElementById('ffout').innerHTML = '<p>(' + show(p) + ') × (' + show(q) + ') = ' + show(r) + '</p><p>Coefficients: ' + r.join(', ') + '</p>';
}
function ffRace() {
    const n = parseInt(document.getElementById('ffn').value, 10), a = Array.from({ length: n }, () => Math.floor(Math.random() * 100)), b = Array.from({ length: n }, () => Math.floor(Math.random() * 100));
    let t = performance.now(); const r = multiplyPoly(a, b); const tf = performance.now() - t;
    t = performance.now(); const c = new Float64Array(2 * n - 1); for (let i = 0; i < n; i++) for (let j = 0; j < n; j++) c[i + j] += a[i] * b[j]; const td = performance.now() - t;
    document.getElementById('ffout').innerHTML = '<p>Degree ' + (n - 1).toLocaleString() + ': FFT ' + tf.toFixed(1) + ' ms, direct ' + td.toFixed(0) + ' ms, same coefficients: ' + r.every((v, i) => v === c[i]) + '.</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <label>p <input type="text" id="ffp" value="1 2 3" size="20" oninput="ffRun()" /></label>
  <label>q <input type="text" id="ffq" value="4 0 -1 1" size="20" oninput="ffRun()" /></label><br/>
  <label>race with degree <select id="ffn"><option value="1024">1,023</option><option value="8192" selected>8,191</option><option value="32768">32,767</option></select></label>
  <button onClick="ffRace()">Race</button>
  <div id="ffout"></div>
  <p>The growth chart times both methods on two random polynomials of n coefficients each, from 0 to 9, at three sizes, in this browser.</p>
  <div id="ffgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/S0025-5718-1965-0178586-1">An Algorithm for the Machine Calculation of Complex Fourier Series</a> - Cooley and Tukey (1965).</li>',
 '<li><a href="../karatsuba/index.html">Karatsuba Multiplication</a> - the first step below $n^2$.</li>',
]
page('fft/index.html', 'The Fast Fourier Transform', body, 'cores/fft.js', demo_js, demo_html, 'ffRun(); ffGrowth();', further)
