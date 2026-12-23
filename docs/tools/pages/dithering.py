import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A printer has black ink and white paper, and nothing in between. How does it print
grey? Suppose every pixel should be $40\%$ white. The first becomes black, and you
owe the picture $40\%$. The second then has $80\%$ and becomes white, which is $20\%$
too much. Go on like that, and out of five pixels two are white, exactly
$40\%$.</p>
<p>This post describes dithering: showing an image with fewer levels than it has, in the extreme only black and white pixels, so that it
still looks right from a distance.</p>
<p>Printers do it with ink that is either there or not, newspapers did it with halftone dots, e-ink
readers and thermal receipt printers do it with their few grey levels, and GIFs did it with their 256 colours. The eye averages over
small areas, so what matters is that the share of white pixels in every region matches the grey it stands for.</p>
<p>I like dithering because
the best simple method is one loop that rounds each pixel and hands the rounding error to its neighbours, and the result looks better
than methods that think much harder.</p>

<h3 id="ordered-dithering">Ordered Dithering</h3>
<p>Rounding every pixel to the nearest of black and white, a plain threshold, turns every grey below one half into black and every grey
above into white. Ordered dithering instead compares each pixel with its own threshold, from a matrix tiled over the image. Bayer's
matrices of 1973, built recursively from $\begin{pmatrix} 0 & 2 \\ 3 & 1 \end{pmatrix}$, spread the thresholds of an $n \times n$ tile as evenly
as possible, so a grey of level $k / n^2$ turns into exactly $k$ white pixels per tile, scattered rather than clumped:</p>
<img src="img/strips.svg" alt="a gradient from black to white shown three ways with black and white pixels: a plain threshold is half black and half white; ordered dithering with a Bayer matrix gives regular cross-hatched patterns that thin out from left to right; Floyd-Steinberg error diffusion gives irregular dots whose density follows the gradient" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Each pixel is decided on its own, so ordered dithering is trivially parallel and stable from frame to frame, which suits video and
graphics hardware. Its price is the visible grid of the pattern.</p>

<h3 id="error-diffusion">Error Diffusion</h3>
<p>Floyd and Steinberg's 1976 method visits the pixels row by row. Each is rounded to black or white, and the error, the original value minus the
rounded one, is added to the neighbours not yet visited: $7/16$ to the right, and $3/16$, $5/16$ and $1/16$ to the three below. Nothing is
lost, so the total brightness of the output equals that of the input up to the error left at the edges, and every region gets about the
right density of white.</p>
<p>The weights were chosen so that a flat grey of one half turns into a checkerboard. Variants change the kernel:
Atkinson's, from the original Macintosh, passes on only $6/8$ of the error, which keeps contrast but loses detail in highlights and shadows,
and serpentine order, alternating the direction of the rows, removes some diagonal artefacts.</p>
<p>To compare methods, the demo's tests blur both the original and the dithered image with a Gaussian of a pixel and a half, as the eye does
at a distance, and measure the difference: on a photo-like test image the error was $0.311$ for a threshold, $0.022$ for ordered dithering,
$0.011$ for Floyd-Steinberg, and $0.046$ for Atkinson's kernel.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>ordered(img, B)                         # B: n x n Bayer matrix
  out[i][j] <- img[i][j] > (B[i mod n][j mod n] + 1/2) / n^2

floyd_steinberg(img) {
  for each row i, for each column j {
    q <- img[i][j] >= 1/2 ? 1 : 0
    err <- img[i][j] - q; out[i][j] <- q
    img[i][j+1]   += err * 7/16
    img[i+1][j-1] += err * 3/16
    img[i+1][j]   += err * 5/16
    img[i+1][j+1] += err * 1/16
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Pick a method to dither the image on the left to pure black and white. The number below is the error after blurring both, as in the tests;
look at the result from a distance, or squint.</p>
'''
demo_js = ESC + r'''

let diImg = null;
function diMake() {
    const W = 192, H = 144;
    diImg = Array.from({ length: H }, (_, i) => Array.from({ length: W }, (_, j) => {
        let v = j / (W - 1) * 0.6 + 0.2 + 0.15 * Math.sin(i / 11) * Math.cos(j / 17);
        const d = Math.hypot(i - 70, j - 120); if (d < 40) v = 0.95 - d / 40 * 0.8;
        if (i > 100 && j < 70) v = ((Math.floor(j / 10) % 2) ? 0.3 : 0.7);
        return Math.max(0, Math.min(1, v));
    }));
}
function diPaint(id, img) {
    const c = document.getElementById(id), ctx = c.getContext('2d'), H = img.length, W = img[0].length, d = ctx.createImageData(W, H);
    img.forEach((row, i) => row.forEach((v, j) => { const k = 4 * (i * W + j), g = Math.round(255 * v); d.data[k] = d.data[k + 1] = d.data[k + 2] = g; d.data[k + 3] = 255; }));
    ctx.putImageData(d, 0, 0);
}
function diRun(m) {
    if (!diImg) diMake();
    const out = m === 'threshold' ? threshold(diImg) : m === 'ordered' ? ordered(diImg) : m === 'atkinson' ? diffuse(diImg, ATKINSON) : diffuse(diImg, FLOYD_STEINBERG, m === 'serpentine');
    diPaint('dio', diImg); diPaint('did', out);
    document.getElementById('dinote').textContent = ({ threshold: 'Threshold', ordered: 'Ordered, 8 x 8 Bayer', floyd: 'Floyd-Steinberg', serpentine: 'Floyd-Steinberg, serpentine', atkinson: 'Atkinson' })[m] + ': ' + out.flat().filter(v => v).length.toLocaleString('en-US') + ' white pixels for a total brightness of ' + Math.round(diImg.flat().reduce((a, b) => a + b, 0)).toLocaleString('en-US') + '; error after blurring ' + perceivedError(diImg, out).toFixed(3) + '.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="diRun('threshold')">Threshold</button> <button onClick="diRun('ordered')">Ordered</button> <button onClick="diRun('floyd')">Floyd-Steinberg</button>
  <button onClick="diRun('serpentine')">Serpentine</button> <button onClick="diRun('atkinson')">Atkinson</button>
  <div style="display: flex; gap: 1em; flex-wrap: wrap;"><canvas id="dio" width="192" height="144" style="width: 288px; image-rendering: pixelated;"></canvas><canvas id="did" width="192" height="144" style="width: 288px; image-rendering: pixelated;"></canvas></div>
  <p id="dinote"></p>
</div>'''
further = [
 '<li>An Optimum Method for Two-Level Rendition of Continuous-Tone Pictures - Bayer (1973), IEEE International Conference on Communications.</li>',
 '<li>An Adaptive Algorithm for Spatial Greyscale - Floyd and Steinberg (1976), Proceedings of the Society for Information Display 17(2).</li>',
 '<li><a rel="external" href="https://doi.org/10.7551/mitpress/2421.001.0001">Digital Halftoning</a> - Ulichney (1987), MIT Press.</li>',
]
page('dithering/index.html', 'Dithering', body, 'cores/dithering.js', demo_js, demo_html, 'diRun("floyd");', further)
