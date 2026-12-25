import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Record the hiss of an empty radio channel and play it at half speed. It
sounds duller, because all the high tones have moved down. Now do the same with
pink noise, and you hear no difference at all. It has the same strength in
every octave, so when you shift it by one, everything is as before.</p>
<p>This post describes coloured noise: random signals classified by how
their power is spread over frequencies. White noise has equal power at
every frequency, like white light. Brown noise, the path of a random
walk, has power falling as $1/f^2$. Pink noise, $1/f$, sits between, with
equal power in every octave. The colours are named by analogy with light,
except brown, which is named after Robert Brown, who watched pollen
grains jiggle in 1827. Pink noise turns up in electronics, heartbeats,
river levels and, as Richard Voss and John Clarke found in 1975, the
loudness and pitch of music.</p>
<p>Audio engineers test speakers with it, and
<a href="../fractal-noise/index.html">Perlin Noise and Fractal Brownian Motion</a> and
<a href="../diamond-square/index.html">Diamond-Square Terrain</a> are
its two-dimensional relatives.</p>
<p>I like it because one number, the slope of
a line in a log-log plot, says how a random signal will look and
sound.</p>

<h3 id="the-spectrum-as-a-fingerprint">The Spectrum as a Fingerprint</h3>
<p>Take <a href="../fft/index.html">Fast Fourier Transform</a> of a stretch
of noise and square the magnitudes: the <em>power spectrum</em> $P(f)$. For
each colour it follows a power law $P(f) \propto 1/f^\beta$, a straight
line of slope $-\beta$ on log-log axes:</p>
<ul>
<li><em>White</em>, $\beta = 0$: independent samples. Nothing is predictable
from the past, and it sounds like hiss.</li>
<li><em>Pink</em>, $\beta = 1$: every octave, $100$ to $200$ Hz or $1{,}000$ to
$2{,}000$ Hz, carries the same power. It sounds like steady rain.</li>
<li><em>Brown</em>, $\beta = 2$: slow wandering with small jitter on top. It
sounds like a low roar or distant surf.</li>
<li><em>Blue</em> and <em>violet</em>, $\beta = -1$ and $-2$: the reverse,
with high frequencies dominating.</li>
</ul>
<img src="img/colours.svg" alt="four rows: white, pink, brown and violet noise, each as 512 samples and as a power spectrum on log-log axes drawn to the same scale; the spectra are straight lines of slope 0, -1, -2 and +2" style="display: block; width: 100%; margin: 2em auto;"/>
<p>A single spectrum of noise is itself noisy: each bin's power is
random, with a spread as large as its mean. The measurement here averages
the spectra of overlapping segments, each multiplied by a Hann window to
stop leakage (Welch's method), then fits a line to $\log P$ against
$\log f$.</p>

<h3 id="white-and-brown">White and Brown</h3>
<p>White noise is the easy one: draw independent samples, here normal with
mean $0$. Brown noise is its running sum, $y_t = y_{t-1} + w_t$. The sum
multiplies each frequency component by about $1/(2\pi f)$, because
summing is integration, so the power falls as $1/f^2$. As a walk it
spreads like $\sqrt n$: after $100$ steps its standard deviation is $10$,
after $400$ it is $20$.</p>
<p>That is the same $\sqrt n$ as in
<a href="../monte-carlo/index.html">Monte Carlo Estimation and the 1/√n Law</a>, for the same
reason, because variances of independent steps add. A pure sum wanders off
without bound, so audio uses a leaky integrator, $y_t = a\,y_{t-1} + w_t$
with $a$ just below $1$. It is brown above a corner frequency of about
$(1 - a)/2\pi$ cycles per sample and flat below. Differencing white noise
instead, $w_t - w_{t-1}$, multiplies by $f$ and gives violet noise.</p>

<h3 id="pink">Pink</h3>
<p>No finite filter integrates "half way", so pink noise needs a trick.
The Voss-McCartney algorithm keeps $16$ rows of random numbers and
outputs their sum. At sample $i$ it redraws the row whose number is the
number of trailing zero bits of $i$, so row $0$ changes every other sample,
row $1$ every fourth, row $k$ every $2^{k+1}$. Each row is white noise held
constant for its stretch, so its power sits mostly below its own rate.
Stacked at halving rates, the rows contribute about the same power to
every octave. Martin Gardner described Voss's original version in
<i>Scientific American</i> in 1978. Over $131{,}072$ samples its measured
slope was $1.08$, and the power in successive octaves changed by factors
between $0.92$ and $1.01$, where white noise doubles per octave. Audio code
also uses small filters that approximate $1/f$ over the audible range.</p>

<h3 id="any-slope">Any Slope</h3>
<p>Spectral synthesis makes any colour exactly. Give every frequency bin
$f$ a random phase and an amplitude proportional to $f^{-\beta/2}$, mirror
it so that the result is real, and transform back. Then the power falls
exactly as $1/f^\beta$, for any $\beta$, including fractions. The price is
that the whole block must be made at once, and the result wraps around at
its ends. In the demo's code synthesis hit every target from $\beta = -1$ to
$3$ within $0.03$.</p>
<p>Fractional values connect to the fractal posts.</p>
<p>A profile whose
spectrum falls as $1/f^\beta$ with $1 &lt; \beta &lt; 3$ is <em>fractional
Brownian motion</em>, as Benoit Mandelbrot and John Van Ness defined it in
1968, with Hurst exponent $H = (\beta - 1)/2$. Points $d$ apart then differ
by about $d^H$. Brown noise is $H = 1/2$. Rougher terrain has smaller $H$
and smoother terrain larger, which is what the gain of fractal noise and
the roughness of diamond-square control. At the other end, the blue
spectrum, no low frequencies, is why the points of <a href="../poisson-disk/index.html">Poisson Disk Sampling</a> look evenly spread without looking regular. The same
property makes blue-noise dithering, which spreads quantisation error into
high frequencies where the eye barely sees it.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>white(n)  = n independent normal samples
brown(n)  = running sum of white(n)           # or y <- a y + w for a leaky version
violet(n) = differences of white(n + 1)
pink_voss(n) {
  rows[0..15] <- random; s <- sum(rows)
  for i in 0..n-1 {
    k <- number of trailing zero bits of i    # row k changes every 2^(k+1) samples
    s <- s - rows[k]; rows[k] <- random; s <- s + rows[k]
    output s + random
  }
}
spectral(n, beta) {
  for f in 1..n/2: X[f] <- f^(-beta/2) * random amplitude * e^(i random phase); X[n - f] <- conj(X[f])
  return <a href="../fft/index.html">inverse_fft</a>(X)                       # power ~ 1/f^beta exactly
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can generate each colour, see a stretch of it with its
measured spectrum, and listen to two seconds of it. Start quietly: white
and violet noise are much harsher than brown.</p>
'''
demo_js = ESC + r'''

let cnCtx = null, cnSrc = null;
function cnMake(kind, n, rnd) {
    if (kind === 'white') return normalise(whiteNoise(n, rnd));
    if (kind === 'pink') return normalise(pinkVoss(n, 16, rnd));
    if (kind === 'brown') return normalise(brownNoise(n, rnd, 0.998));
    if (kind === 'violet') return normalise(violetNoise(n, rnd));
    return spectralNoise(n, +document.getElementById('cnbeta').value || 0, rnd);
}
function cnShow() {
    const kind = document.getElementById('cnkind').value, x = cnMake(kind, 1 << 16, Math.random), seg = 1024;
    const P = new Float64Array(seg / 2 + 1); let c = 0;
    for (let s = 0; s + seg <= x.length; s += seg / 2, c++) powerSpectrum(x.slice(s, s + seg).map((v, t) => v * Math.sin(Math.PI * t / seg) ** 2)).forEach((p, f) => { P[f] += p; });
    const beta = spectrumSlope(x), W = 560, H = 120, fx = v => (Math.abs(v) < 0.005 ? 0 : v).toFixed(2);
    const lo = Math.min(...x.slice(0, 800)), hi = Math.max(...x.slice(0, 800));
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (2 * H + 30) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    svg += '<path d="M' + x.slice(0, 800).map((v, t) => (W * t / 799).toFixed(1) + ',' + (H - 10 - (H - 20) * (v - lo) / (hi - lo)).toFixed(1)).join(' L') + '" fill="none" stroke="currentColor" stroke-width="0.8"/>';
    const lp = []; for (let f = 2; f <= seg / 2; f++) lp.push([Math.log10(f), Math.log10(P[f] / c)]);
    const mid = lp.reduce((a, p) => a + p[1], 0) / lp.length, ymin = mid - 3, ymax = mid + 3, x0 = Math.log10(2), x1 = Math.log10(seg / 2);   // a fixed 6 decades, so slopes compare between colours
    svg += '<rect x="0" y="' + (H + 10) + '" width="' + W + '" height="' + H + '" fill="none" stroke="gray" stroke-opacity="0.4"/>';
    svg += '<path d="M' + lp.map(([a, b]) => (W * (a - x0) / (x1 - x0)).toFixed(1) + ',' + Math.max(H + 12, Math.min(2 * H + 8, 2 * H + 5 - (H - 10) * (b - ymin) / (ymax - ymin))).toFixed(1)).join(' L') + '" fill="none" stroke="blue"/>';
    svg += '<g transform="translate(4,' + (2 * H + 24) + ')">' + /*text 10 gray start power against frequency, log-log, 6 decades high: white is flat, brown falls 4 decades*/'' + '</g></svg>';
    document.getElementById('cnfig').innerHTML = svg;
    document.getElementById('cnout').textContent = (kind === 'synth' ? 'Spectral synthesis with β = ' + document.getElementById('cnbeta').value : kind[0].toUpperCase() + kind.slice(1) + ' noise') + ': 65,536 samples, measured slope ' + fx(-beta) + ', so β ≈ ' + fx(beta) + '.';
}
function cnPlay() {
    cnStop();
    const AC = window.AudioContext || window.webkitAudioContext;
    if (!AC) { document.getElementById('cnout').textContent = 'This browser has no Web Audio.'; return; }
    cnCtx = cnCtx || new AC();
    const rate = cnCtx.sampleRate, n = 2 * rate, x = cnMake(document.getElementById('cnkind').value, n, Math.random), vol = +document.getElementById('cnvol').value;
    const buf = cnCtx.createBuffer(1, n, rate), ch = buf.getChannelData(0);
    for (let i = 0; i < n; i++) ch[i] = Math.max(-1, Math.min(1, x[i] * 0.25 * vol)) * Math.min(1, i / 2000, (n - i) / 2000);   // fade in and out
    cnSrc = cnCtx.createBufferSource(); cnSrc.buffer = buf; cnSrc.connect(cnCtx.destination); cnSrc.start();
}
function cnStop() { if (cnSrc) { try { cnSrc.stop(); } catch (e) { } cnSrc = null; } }
'''
demo_html = r'''
<div id="demo">
  <label>colour <select id="cnkind" onchange="cnShow()">
    <option value="white">white</option><option value="pink" selected>pink (Voss-McCartney)</option><option value="brown">brown (leaky sum)</option><option value="violet">violet</option><option value="synth">spectral synthesis</option>
  </select></label>
  <label>β <input id="cnbeta" size="3" value="1.5"/></label>
  <button onClick="cnShow()">Generate</button>
  <button onClick="cnPlay()">Play 2 s</button>
  <button onClick="cnStop()">Stop</button>
  <label>volume <input id="cnvol" type="range" min="0" max="1" step="0.05" value="0.3"/></label>
  <div id="cnfig"></div>
  <p id="cnout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1038/258317a0">1/f Noise in Music and Speech</a> - Voss and Clarke (1975), Nature.</li>',
 '<li>Mathematical Games: White and Brown Music, Fractal Curves and One-Over-f Fluctuations - Gardner (1978), Scientific American 238(4), with Voss\'s algorithm for pink noise.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/1010093">Fractional Brownian Motions, Fractional Noises and Applications</a> - Mandelbrot and Van Ness (1968).</li>',
]
page('coloured-noise/index.html', 'White, Pink and Brown Noise', body, 'cores/coloured-noise.js', demo_js, demo_html, 'cnShow();', further)
