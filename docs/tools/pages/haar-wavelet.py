import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Instead of "$10$ and $4$" you can say "$7$, give or take $3$". It is the same
information. But if two neighbours are equal, the second number is $0$, and you
can leave it out. Do this with all pairs, then with the averages, and again, and
of a long list only a few numbers remain.</p>
<p>This post describes the Haar wavelet transform, the simplest wavelet transform and the oldest, from Alfréd Haar's
1910 paper. It replaces each pair of samples by their average and their difference, then does the same to the
averages, and so on, until one number, the overall average, is left beside differences at every scale.</p>
<p>Where <a href="../discrete-cosine-transform/index.html">Discrete Cosine Transform</a> describes a signal by frequencies that span the
whole block, a Haar coefficient describes one place at one scale, so a sudden jump touches only the few coefficients
whose places contain it. That makes it good for signals with edges: the FBI compresses fingerprints with wavelets,
JPEG 2000 uses a smoother relative, and thresholding wavelet coefficients removes noise without blurring edges. It takes
fewer operations than an FFT, fewer than $2N$ additions and subtractions in all.</p>
<p>I like it because it is the transform you would
invent on a napkin, and it turns out to be an orthonormal basis.</p>

<h3 id="averages-and-differences">Averages and Differences</h3>
<p>Take the samples in pairs and replace $(a, b)$ by $\big((a + b)/\sqrt 2,\ (a - b)/\sqrt 2\big)$: the first half of the
output holds the scaled sums, a half-resolution copy of the signal, and the second half the differences, the detail
that the copy lost. Then transform the first half again, and again, $\log_2 N$ rounds in all. Without the $\sqrt 2$ the
numbers are plain averages and half-differences:</p>
<img src="img/levels.svg" alt="eight samples 6, 6, 6, 6, 2, 2, 10, 4 and three rounds of averages in blue and half-differences in orange; the constant stretches give zero differences in grey, and after three rounds only the overall average 5.25 and four nonzero differences remain" style="display: block; width: 80%; margin: 2em auto;"/>
<p>The rounds halve in size, so the whole transform is $N + N/2 + N/4 + \dots < 2N$ operations. With the $\sqrt 2$ each
round is a rotation of each pair, the transform is orthonormal like the cosine transform, and the inverse runs the
rounds backwards with $(s + d)/\sqrt 2$ and $(s - d)/\sqrt 2$. Each coefficient belongs to a Haar function: $+1$ on one
half of a dyadic interval, $-1$ on the other half, and zero elsewhere.</p>

<h3 id="edges-and-noise">Edges and Noise</h3>
<p>A difference is zero wherever its two halves have the same average, so a piecewise-constant signal has nonzero
coefficients only at the scales and places where an interval contains a jump: about one per level per jump. In the demo's
tests, a $256$-sample signal with four jumps has $23$ nonzero coefficients, and those $23$ rebuild it exactly, while the best
$23$ cosine coefficients leave an error of about $2$, ringing around every edge.</p>
<p>Noise does the opposite: white noise of standard deviation $\sigma$ stays white noise of standard deviation $\sigma$ in
any orthonormal basis, spread evenly over all $N$ coefficients. Among $N$ such coefficients the largest is about
$\sigma\sqrt{2 \ln N}$. Donoho and Johnstone's <em>wavelet shrinkage</em> sets every detail coefficient below that threshold
to zero and keeps the rest. The coefficients of the edges are much larger and survive, so the edges stay sharp, while
almost all of the noise disappears; in the tests the error of a noisy step signal dropped from $1.98$ to $0.38$.</p>

<h3 id="images-and-smoother-wavelets">Images and Smoother Wavelets</h3>
<p>For an image, apply one round to every row and every column, which splits it into a half-size copy and three detail
images, horizontal, vertical and diagonal, then repeat on the copy. The Haar functions are blocky, so a heavily compressed
image shows square artefacts. Daubechies' wavelets of 1988 keep the same structure, a local average and a local difference
at every scale, with longer filters that are smoother and still orthonormal; JPEG 2000 uses the CDF 9/7 wavelet, a
biorthogonal one. The demo sticks to Haar, which is the only wavelet whose filters are two taps long.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>haar(x[0..N-1]) {                      # N a power of two
  for n in N, N/2, ..., 2 {
    for i in 0 .. n/2 - 1 {
      s[i] <- (x[2i] + x[2i+1]) / sqrt(2)
      d[i] <- (x[2i] - x[2i+1]) / sqrt(2)
    }
    x[0 .. n-1] <- s, d                  # averages first, then details
  }
}

denoise(x, sigma) {
  c <- haar(x); t <- sigma * sqrt(2 * ln N)
  zero every c[i], i >= 1, with |c[i]| < t
  return inverse haar(c)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>The signal is a random step function with noise added. Move the slider to keep only the largest coefficients, or
denoise with the threshold above; the plot shows the noisy signal in grey, the result in blue, and the clean signal
dashed.</p>
'''
demo_js = ESC + r'''

let hwClean = [], hwNoisy = [], hwSigma = 2;
function hwNew() {
    const N = 256; hwClean = []; let v = 0;
    for (let i = 0; i < N; i++) { if (i === 0 || Math.random() < 0.025) v = Math.round(Math.random() * 30 - 10); hwClean.push(v); }
    hwNoisy = hwClean.map(x => { let u = 0; while (u === 0) u = Math.random(); return x + hwSigma * Math.sqrt(-2 * Math.log(u)) * Math.cos(2 * Math.PI * Math.random()); });
    hwRun();
}
function hwRun(mode) {
    const k = Number(document.getElementById('hwk').value), out = mode === 'denoise' ? denoise(hwNoisy, hwSigma) : ihaar(keepLargest(haar(hwNoisy), k));
    const N = hwClean.length, W = 480, H = 200, lo = Math.min(...hwNoisy) - 2, hi = Math.max(...hwNoisy) + 2, X = i => 10 + i * (W - 20) / (N - 1), Y = v => H - 10 - (v - lo) / (hi - lo) * (H - 20);
    const line = (a, col, w, dash) => '<polyline points="' + a.map((v, i) => X(i).toFixed(1) + ',' + Y(v).toFixed(1)).join(' ') + '" fill="none" stroke="' + col + '" stroke-width="' + w + '"' + (dash ? ' stroke-dasharray="5,3"' : '') + '/>';
    document.getElementById('hwfig').innerHTML = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg">' + line(hwNoisy, '#bbbbbb', 1) + line(hwClean, 'currentColor', 1.2, true) + line(out, '#2962ff', 2) + '</svg>';
    const rms = (a, b) => Math.sqrt(a.reduce((s, v, i) => s + (v - b[i]) ** 2, 0) / a.length), kept = mode === 'denoise' ? haar(out).filter(v => Math.abs(v) > 1e-9).length : k;
    document.getElementById('hwnote').textContent = (mode === 'denoise' ? 'Thresholded at ' + (hwSigma * Math.sqrt(2 * Math.log(N))).toFixed(2) + ': ' : 'The largest ') + kept + ' of ' + N + ' coefficients kept. Error against the clean signal ' + rms(out, hwClean).toFixed(2) + ', against ' + rms(hwNoisy, hwClean).toFixed(2) + ' for the noisy one.';
}
'''
demo_html = r'''
<div id="demo">
  keep <input id="hwk" type="range" min="1" max="256" value="24" oninput="hwRun()"/> coefficients
  <button onClick="hwRun('denoise')">Denoise by threshold</button> <button onClick="hwNew()">New signal</button>
  <div id="hwfig"></div>
  <p id="hwnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01456326">Zur Theorie der orthogonalen Funktionensysteme</a> - Haar (1910), Mathematische Annalen.</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/81.3.425">Ideal Spatial Adaptation by Wavelet Shrinkage</a> - Donoho and Johnstone (1994), Biometrika.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/cpa.3160410705">Orthonormal Bases of Compactly Supported Wavelets</a> - Daubechies (1988), Communications on Pure and Applied Mathematics.</li>',
]
page('haar-wavelet/index.html', 'Haar Wavelet Transform', body, 'cores/haar-wavelet.js', demo_js, demo_html, 'hwNew();', further)
