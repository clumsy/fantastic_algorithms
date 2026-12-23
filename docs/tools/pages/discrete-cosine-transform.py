import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How would you describe a hill to somebody? You could give the height at
every metre. Or you say "a gentle slope, with a small wave on it". Three
numbers instead of a thousand, and almost everything has been said. JPEG
describes a photo in this way, square by square.</p>
<p>This post describes the discrete cosine transform (DCT), the transform inside JPEG images, MP3 and AAC audio, and
the H.26x video codecs. It writes a signal of $N$ samples as a sum of $N$ cosines,
$$X_k = \sum_{j=0}^{N-1} x_j \cos\frac{\pi k (2j + 1)}{2N},$$
and for the smooth signals of photographs and sound, almost all of the energy lands in a few low-frequency
coefficients. A codec keeps those, rounds the rest coarsely or drops them, and the eye or ear hardly notices.</p>
<p>Nasir
Ahmed, T. Natarajan and K. R. Rao introduced it in 1974; it is computed with one transform of the same length by
<a href="../fft/index.html">Fast Fourier Transform</a>.</p>
<p>I like it because a small change in what the transform assumes happens beyond the ends of the signal makes
it far better at compression than the Fourier transform it is built from.</p>

<h3 id="what-happens-at-the-edges">What Happens at the Edges</h3>
<p>The discrete Fourier transform treats a block of samples as one period of a repeating signal. A block that starts
dark and ends bright repeats with a jump at every edge, and a jump needs many frequencies to describe: the coefficients
fall off slowly, as $1/k$. The DCT's cosines are symmetric about both ends of the block, so it treats the block as half of a
mirror-symmetric signal of length $2N$. The mirror image has no jump, only a corner, and its coefficients fall off as
$1/k^2$:</p>
<img src="img/dct.svg" alt="top: a ramp repeated periodically has a jump at every edge, while the same ramp mirrored has none; bottom: the first six DCT basis vectors for N = 8, cosines of increasing frequency sampled at eight points" style="display: block; width: 85%; margin: 2em auto;"/>
<p>On a $64$-sample ramp with a slight wiggle, the demo's tests find $99.9\%$ of the energy, apart from the mean, in three
DCT coefficients and only $68.6\%$ in three DFT coefficients. For random samples with strong correlation between
neighbours, the usual model of images, the DCT comes close to the Karhunen-Loève transform, the best possible linear
transform for compaction, without depending on the data.</p>

<h3 id="computing-it-with-an-fft">Computing It with an FFT</h3>
<p>Makhoul's method needs one complex FFT of length $N$. Reorder the samples as the even-indexed ones followed by the
odd-indexed ones reversed, $v = (x_0, x_2, x_4, \dots, x_5, x_3, x_1)$, take the FFT $V$, and rotate:
$X_k = \operatorname{Re}\big(e^{-i\pi k / 2N} V_k\big)$. The reordering turns the mirrored $2N$-point signal into an $N$-point
one with the same cosines. With the scaling $\sqrt{1/N}$ for $X_0$ and $\sqrt{2/N}$ for the rest, the DCT is orthonormal, so its
inverse, the DCT-III, uses the same cosines and the sum of squares is preserved. The demo's code matches the definition
for lengths up to $256$.</p>

<h3 id="jpeg">JPEG</h3>
<p>JPEG cuts an image into $8 \times 8$ blocks and applies the DCT to the rows of each block and then to its columns. Each of
the $64$ coefficients is divided by an entry of a quantisation table and rounded; the table divides high frequencies by
larger numbers, because the eye is less sensitive to fine detail, and a quality setting scales the whole table. Most
coefficients round to zero and the rest are entropy coded.</p>
<p>On a $64 \times 64$ test image, quality $10$ kept $153$ of
$4{,}096$ coefficients with a peak signal-to-noise ratio of $32.6$ dB, quality $50$ kept $390$ at $39.0$ dB, and quality $90$ kept
$782$ at $44.6$ dB. Blocking, the visible seams between blocks at low quality, is the price of coding each block separately;
MP3 and AAC avoid it with the modified DCT, whose windows overlap.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>dct(x[0..N-1]) {                          # N a power of two
  v[j] <- x[2j]; v[N-1-j] <- x[2j+1]   for j in 0 .. N/2 - 1
  V <- <a href="../fft/index.html">fft</a>(v)
  X[k] <- Re(exp(-i * pi * k / (2 * N)) * V[k]) * sqrt((k == 0 ? 1 : 2) / N)
}

jpeg_block(B, Q) {                        # 8 x 8 pixels, quantisation table Q
  D <- dct of every row of B - 128, then of every column
  D[i][j] <- round(D[i][j] / Q[i][j])     # most become 0
  decode: multiply back by Q, inverse DCT, add 128
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the quality slider. The demo compresses a $128 \times 128$ image block by block as JPEG does and shows the decoded
image next to the original, with how many coefficients survived and the error.</p>
'''
demo_js = ESC + r'''

let dcImg = null;
function dcMake() {
    const n = 128;
    dcImg = Array.from({ length: n }, (_, i) => Array.from({ length: n }, (_, j) => {
        let v = 120 + 70 * Math.sin(i / 17) * Math.cos(j / 23) + 30 * Math.sin((i + j) / 7);
        if (Math.hypot(i - 70, j - 48) < 26) v = 225 - Math.hypot(i - 70, j - 48) * 2;
        if (i > 92 && j > 80 && i < 118 && j < 120) v = (Math.floor(i / 4) + Math.floor(j / 4)) % 2 ? 30 : 220;
        return Math.max(0, Math.min(255, Math.round(v)));
    }));
}
function dcPaint(id, img) {
    const c = document.getElementById(id), ctx = c.getContext('2d'), n = img.length, d = ctx.createImageData(n, n);
    img.forEach((row, i) => row.forEach((v, j) => { const k = 4 * (i * n + j); d.data[k] = d.data[k + 1] = d.data[k + 2] = v; d.data[k + 3] = 255; }));
    ctx.putImageData(d, 0, 0);
}
function dcRun() {
    if (!dcImg) dcMake();
    const q = Number(document.getElementById('dcq').value), t0 = performance.now(), r = jpegLike(dcImg, q), ms = performance.now() - t0;
    let se = 0; r.img.forEach((row, i) => row.forEach((v, j) => se += (v - dcImg[i][j]) ** 2));
    dcPaint('dco', dcImg); dcPaint('dcd', r.img);
    document.getElementById('dcnote').textContent = 'Quality ' + q + ': ' + r.kept.toLocaleString('en-US') + ' of ' + r.total.toLocaleString('en-US') + ' coefficients are nonzero (' + (100 * r.kept / r.total).toFixed(1) + '%), peak signal-to-noise ratio ' + (10 * Math.log10(255 * 255 / (se / r.total))).toFixed(1) + ' dB, ' + ms.toFixed(0) + ' ms.';
}
'''
demo_html = r'''
<div id="demo">
  quality <input id="dcq" type="range" min="1" max="100" value="25" oninput="dcRun()"/>
  <div style="display: flex; gap: 1em; flex-wrap: wrap;"><canvas id="dco" width="128" height="128" style="width: 256px; image-rendering: pixelated;"></canvas><canvas id="dcd" width="128" height="128" style="width: 256px; image-rendering: pixelated;"></canvas></div>
  <p id="dcnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/T-C.1974.223784">Discrete Cosine Transform</a> - Ahmed, Natarajan and Rao (1974), IEEE Transactions on Computers.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/TASSP.1980.1163351">A Fast Cosine Transform in One and Two Dimensions</a> - Makhoul (1980), IEEE Transactions on Acoustics, Speech, and Signal Processing.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/103085.103089">The JPEG Still Picture Compression Standard</a> - Wallace (1991), Communications of the ACM.</li>',
]
page('discrete-cosine-transform/index.html', 'Discrete Cosine Transform', body, 'cores/discrete-cosine-transform.js', demo_js, demo_html, 'dcRun();', further)
