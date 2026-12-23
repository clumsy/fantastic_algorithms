import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Play a chord, and a trained ear can name its notes. A microphone
records only a long row of numbers, the air pressure at each moment.
Which notes were in it?</p>
<p>The Fourier transform answers that. It turns a signal into its
spectrum, the strength of each frequency in it, and the fast Fourier
transform does so in $O(n \log n)$ time. The same machine multiplies
polynomials, and therefore big integers. The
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
evaluating at $n$ arbitrary points takes $O(n^2)$.</p>
<p>Here is the saving in miniature. Take $A(x) = 3 + 2x + 5x^2 + x^3$ at
$x = 1$ and at $x = -1$. The even terms give $3 + 5 = 8$ both times. The
odd terms give $2 + 1 = 3$, once with a plus and once with a minus. So
$A(1) = 8 + 3 = 11$ and $A(-1) = 8 - 3 = 5$: two values for the work of
one. To repeat this at the next level, the squares of the points must
again come in opposite pairs, and for that you need special points.</p>
<p>The FFT picks the
$n$-th roots of unity, $\omega^k = e^{2\pi i k / n}$, where evaluation
splits in half. Write $A(x) = E(x^2) + x\, O(x^2)$ with $E$ and $O$
built from the even and odd coefficients. Squaring the $n$ roots of
unity gives only the $n/2$-th roots, each twice: $\omega^{k + n/2}$ squares to $\omega^{2k} \omega^n = \omega^{2k}$,
the same as $\omega^k$. Putting $x = \omega^k$ into $A(x) = E(x^2) + x\, O(x^2)$ gives the first formula below.
Putting $x = \omega^{k + n/2}$ in gives the second, because its square is again $\omega^{2k}$ and
$\omega^{n/2} = e^{\pi i} = -1$ flips the sign of the odd part:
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

<h3 id="the-spectrum-of-a-signal">The Spectrum of a Signal</h3>
<p>For a signal of $n$ samples $x_0, \ldots, x_{n-1}$, the <em>discrete
Fourier transform</em> is
$$X_f = \sum_{t=0}^{n-1} x_t \, e^{-2\pi i f t / n}, \qquad f = 0, \ldots, n - 1.$$
That is the evaluation above with the coefficients read as samples. The
sign of the exponent is the convention for signals; it only mirrors the
frequencies. Bin $f$ measures how much of a wave with $f$ cycles in
the $n$ samples the signal contains. At a sample rate $r$ that is
$f r / n$ hertz, and bins above $n/2$ are the same frequencies with
negative sign. A cosine of amplitude $a$ exactly on bin $f$ gives
$|X_f| = n a / 2$, and the inverse transform, $x_t = \frac1n \sum_f X_f
e^{+2\pi i f t / n}$, rebuilds the signal from its spectrum. Two tones
stand out clearly from noise that is louder than either of them sample
by sample:</p>
<img src="img/spectrum.svg" alt="left, 256 samples of two cosines at 20 and 45 cycles plus uniform noise, which looks irregular; right, the magnitude of its DFT, with tall spikes at bins 20 and 45 above a low, flat floor of noise" style="display: block; width: 95%; margin: 2em auto;"/>
<p>A few facts make the transform practical for signals:</p>
<ul>
<li><em>Parseval's theorem</em>: energy is the same in both views,
$\sum_t |x_t|^2 = \frac1n \sum_f |X_f|^2$. So $|X_f|^2$, the <em>power
spectrum</em>, says how the signal's energy is spread over
frequencies.</li>
<li><em>Real signals cost half.</em> For real samples $X_{n-f}$ is the
complex conjugate of $X_f$, so only bins $0$ to $n/2$ carry information.
Packing the even samples as real parts and the odd ones as imaginary parts
computes them with one complex FFT of length $n/2$ and one twiddle per
bin.</li>
<li><em>Any length.</em> Radix $2$ needs $n$ to be a power of two, and
padding with zeros changes the frequencies the bins stand for. Bluestein's
trick writes $ft = (f^2 + t^2 - (f - t)^2)/2$, which turns the DFT into a
convolution with the "chirp" $e^{-i\pi k^2/n}$. A convolution is three
power-of-two FFTs, so any $n$, even a prime, is still $O(n \log n)$.</li>
<li><em>Leakage.</em> A tone that does not fit a whole number of cycles
into the $n$ samples spreads over neighbouring bins, because the transform
treats the signal as periodic and sees a jump at the ends. Multiplying by
a smooth window such as the Hann window, $\sin^2(\pi t / n)$, before
transforming confines the spread.</li>
</ul>
<p>The demo's code matched the $O(n^2)$ definition, within $4 \times 10^{-13}$,
for every length from $1$ to $300$, primes included, and transformed back
exactly. The half-length real transform matched the full one, and
Parseval's theorem held. $65{,}537$ points, a prime, took about seven times
as long as $65{,}536$, still fast.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fft(a, invert) {                      # n = |a| is a power of two
  reorder a by bit-reversed indices
  for len = 2, 4, ..., n {
    let w = exp(+-2 * pi * i / len)
    for each block of len entries, for k < len / 2 {
      let u = a[k], v = a[k + len/2] * w^k
      a[k] <- u + v; a[k + len/2] <- u - v
    }
  }
  if invert then divide every entry by n
}

multiply(p, q) = round(fft(fft(p) * fft(q), invert))

dft(x) of any length n {            # Bluestein
  chirp[k] = exp(-i * pi * k^2 / n)
  a[k] = x[k] chirp[k];  b[k] = conj(chirp[|k|])   # zero-padded to a power of two m >= 2n - 1
  X[f] = chirp[f] * (a convolved with b)[f]        # three FFTs of length m
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can see the spectrum of a sum of tones and noise of any
length, multiply polynomials given by their coefficients, or race the FFT
against the direct product on random polynomials.</p>
'''
demo_js = ESC + r'''

function ffGrowth() {
    growthChart(document.getElementById('ffgrowth'), { sizes: [1000, 10000, 100000],
        make: n => [0, 1].map(() => Array.from({ length: n }, () => Math.floor(Math.random() * 10))),
        methods: [{ name: 'FFT', run: ([a, b]) => multiplyPoly(a, b), order: n => n * Math.log2(n) },
                  { name: 'schoolbook', run: ([a, b]) => { const c = new Array(a.length + b.length - 1).fill(0); for (let i = 0; i < a.length; i++) for (let j = 0; j < b.length; j++) c[i + j] += a[i] * b[j]; return c; }, order: n => n * n }],
        same: (a, b) => a.length === b.length && a.every((x, i) => x === b[i]) });
}

function ffSpectrum() {
    const n = Math.max(8, Math.min(1 << 16, Math.floor(+document.getElementById('ffsn').value) || 8)), noise = Math.max(0, +document.getElementById('ffsnoise').value || 0), win = document.getElementById('ffswin').checked;
    const parts = document.getElementById('ffstones').value.split(',').map(s => s.trim().split(/\s+/).map(Number)).filter(p => p.length >= 2 && p.every(isFinite));
    let x = sines(n, parts.map(([a, f]) => [a, f, 0]), noise);
    if (win) x = x.map((v, t) => v * Math.sin(Math.PI * t / n) ** 2);
    const t0 = performance.now(), P = powerSpectrum(x), ms = performance.now() - t0, mag = P.map(Math.sqrt), top = Math.max(...mag, 1e-12);
    const W = 560, H = 160;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 24) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const step = Math.max(1, Math.floor(mag.length / W));
    for (let f = 0; f < mag.length; f += step) { let m = 0; for (let g = f; g < Math.min(mag.length, f + step); g++) m = Math.max(m, mag[g]); const x0 = 4 + (W - 8) * f / (mag.length - 1); svg += '<line x1="' + x0.toFixed(1) + '" x2="' + x0.toFixed(1) + '" y1="' + H + '" y2="' + (H - (H - 6) * m / top).toFixed(1) + '" stroke="blue"/>'; }
    svg += '<text x="4" y="' + (H + 18) + '" font-size="10" fill="gray">0</text><text x="' + (W - 4) + '" y="' + (H + 18) + '" font-size="10" fill="gray" text-anchor="end">' + (n >> 1) + '</text></svg>';
    const peaks = mag.map((v, f) => [v, f]).filter(([v, f]) => f > 0 && v > top / 4 && v >= (mag[f - 1] || 0) && v >= (mag[f + 1] || 0)).slice(0, 8).map(([v, f]) => 'bin ' + f + ' (' + (2 * v / n / (win ? 0.5 : 1)).toFixed(2) + ')');
    document.getElementById('ffsout').innerHTML = svg + '<p>' + n.toLocaleString('en-US') + ' samples' + ((n & (n - 1)) ? ' (not a power of two: Bluestein)' : '') + ', transformed in ' + ms.toFixed(1) + ' ms. Peaks with estimated amplitudes: ' + (peaks.join(', ') || 'none') + '.' + (parts.some(([, f]) => f !== Math.round(f)) && !win ? ' A tone between bins leaks into its neighbours; try the window.' : '') + '</p>';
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
  <label>tones (amplitude cycles, …) <input id="ffstones" size="18" value="3 20, 1 45.5"/></label>
  <label>samples <input id="ffsn" size="6" value="1000"/></label>
  <label>noise <input id="ffsnoise" size="3" value="1"/></label>
  <label><input type="checkbox" id="ffswin"/> Hann window</label>
  <button onClick="ffSpectrum()">Spectrum</button>
  <div id="ffsout"></div>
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
page('fft/index.html', 'Fast Fourier Transform', body, 'cores/fft.js', demo_js, demo_html, 'ffSpectrum(); ffRun(); ffGrowth();', further)
