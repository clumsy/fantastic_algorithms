import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How would you describe a hill to somebody? You could give the height at every metre. Or you say "a gentle slope, with a small wave on it". A few words, and almost everything has been said.</p>
<p>JPEG describes a photo in this way, square by square, and MP3 does it with music. That is why a photo from your phone takes three megabytes and not thirty, and you don't see any difference.</p>
<p>Nasir Ahmed, T. Natarajan and K. R. Rao found this transform in 1974.</p>
<p>I like it because it throws most of the numbers away, and still you see the same picture.</p>

<h3 id="four-pixels">Four Pixels</h3>
<p>Take four pixels in a row that get brighter: $10, 20, 30, 40$. Describe them with four simple shapes. The first is flat. The second goes down once from left to right, the third goes down and up again, and the fourth wiggles quickly. How much of each do you need?</p>
<table class="steps">
<thead><tr><th>shape</th><th>how much</th><th>rounded</th></tr></thead>
<tbody>
<tr><td>flat</td><td>50.0</td><td>50</td></tr>
<tr><td>one slope</td><td>−22.3</td><td>−20</td></tr>
<tr><td>down and up</td><td>0.0</td><td>0</td></tr>
<tr><td>quick wiggle</td><td>−1.6</td><td>0</td></tr>
</tbody>
</table>
<p>The minus means that the slope goes up and not down. The last two are almost nothing. So round everything to tens, and only two numbers are left.</p>
<p><b>Now go back.</b> From $50$ and $-20$ you get the pixels $12, 20, 30$ and $38$. They were $10, 20, 30, 40$. Nobody sees the difference, and you had to store only half as much.</p>
<p>That is all of it. Neighbouring pixels in a photo are nearly always similar, so the slow shapes say almost everything.</p>

<h3 id="how-much-of-each">How Do You Find "How Much"?</h3>
<p>The shapes are cosines. For four pixels the second one is $0.92, 0.38, -0.38, -0.92$. Multiply each pixel by the number below it and add up:
$$10 \cdot 0.92 + 20 \cdot 0.38 - 30 \cdot 0.38 - 40 \cdot 0.92 = -31.5.$$
With the right scale that is $-22.3$. If a shape fits the pixels well, the sum gets large. If it doesn't, the parts cancel.</p>
<p>In general for $N$ pixels $x_0, \ldots, x_{N-1}$ and the shape with the number $k$ the sum is
$$X_k = \sum_{j=0}^{N-1} x_j \cos\frac{\pi k (2j + 1)}{2N}.$$
To go back, take that much of each shape and add them up. Nothing is lost. You lose something only when you round.</p>

<h3 id="what-happens-at-the-edges">Why Cosines?</h3>
<p>The <a href="../fft/index.html">Fourier transform</a> does nearly the same with sines and cosines. But it thinks that the pixels go on again and again. After the bright $40$ comes the dark $10$. That is a cliff, and to build a cliff out of waves you need many of them:</p>
<img src="img/dct.svg" alt="top: a ramp repeated periodically has a jump at every edge, while the same ramp mirrored has none; bottom: the first six DCT basis vectors for N = 8, cosines of increasing frequency sampled at eight points" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The cosines of this transform think that a mirror stands at the end. After $40$ comes $40$ again and then $30$. There is no cliff, so a few slow waves are enough.</p>
<p>That makes a great difference. For a slope of $64$ pixels, three numbers and the average say $99.9\%$ here. With the Fourier transform it is only $69\%$.</p>

<h3 id="jpeg">How JPEG Does It</h3>
<p>A photo is cut into squares of $8 \times 8$ pixels. First each row is transformed and then each column. That gives $64$ numbers, from the average at the top left to the finest pattern at the bottom right.</p>
<p><b>Then comes the rounding.</b> Each number is divided by one from a table, and rounded. The slow shapes are divided by about $16$ and the quickest by about $100$, because your eye sees fine patterns badly. Most numbers become $0$. The slider for the quality makes the whole table
larger or smaller.</p>
<table class="steps">
<thead><tr><th>quality</th><th>numbers left</th></tr></thead>
<tbody>
<tr><td>90</td><td>782 of 4,096</td></tr>
<tr><td>50</td><td>390</td></tr>
<tr><td>10</td><td>153</td></tr>
</tbody>
</table>
<p><b>What is left is packed tightly.</b> Long rows of zeros take almost no room, and <a href="../huffman-coding/index.html">Huffman Coding</a> does the rest.</p>

<h3 id="computing-it-with-an-fft">Doing It Fast</h3>
<p>If you add up every sum by itself, $N$ pixels take $N^2$ multiplications. For $8$ that doesn't matter.</p>
<p><b>For long pieces there is a trick.</b> Sort the pixels, first those at the even places and then those at the odd places backwards. Then one Fourier transform of the same length does all the work, and you only have to turn each result a little. So it takes $O(N \log N)$ steps.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>You see the squares.</b> Each is rounded on its own. With strong compression two neighbours no longer fit together, and the picture falls into tiles. Sound would crackle at such edges, so MP3 lets the pieces overlap.</p>
<p><b>Don't use it for text and drawings.</b> A black letter on white is a cliff, and there you need all the shapes. JPEG makes a grey haze around it. Take PNG for that.</p>
<p><b>Don't save it again and again.</b> Each time everything is rounded anew. Work with the original, and make a JPEG at the end.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># how much of each shape
dct(x) {
  for k in 0 .. N - 1 {
    # shape k at pixel j
    X[k] <- sum of x[j] * cos(pi k (2j + 1) / 2N)
    X[k] <- X[k] * sqrt((k = 0 ? 1 : 2) / N)
  }
}

# one square of 8 x 8 pixels
jpeg(square, table) {
  D <- dct of each row, then of each column
  for each i, j {
    D[i][j] <- round(D[i][j] / table[i][j])
  }
  return D               # most of it is 0
}

# and back: times table, then the shapes added up
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the slider. On the left is the picture as it was and on the right what JPEG makes of it. From where on do you see the squares?</p>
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
    document.getElementById('dcnote').textContent = 'Quality ' + q + ': ' + r.kept.toLocaleString('en-US') + ' of ' + r.total.toLocaleString('en-US') + ' numbers are left (' + (100 * r.kept / r.total).toFixed(1) + '%). On average a pixel is off by ' + Math.sqrt(se / r.total).toFixed(1) + ' of 255.';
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
