import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A printer has black ink and white paper, and nothing in between. How does it print grey?</p>
<p>It prints black dots and leaves white gaps. From a distance your eye mixes the two. Hold a newspaper photo very close, and you see only dots.</p>
<p>The hard part is where to put them. If you simply round every point to black or white, a light grey sky becomes white paper and a dark grey coat becomes a black hole. The trick is to remember what you got wrong, and to make up for it a moment later.</p>
<p>Printers do that, and so do receipts from the till and e-book readers. The first Macintosh showed photos like this on a screen that knew only black and white. Today some games do it because it looks good.</p>
<p>I like it because one short loop, which does nothing but pass on its mistakes, beats methods that think much harder.</p>

<h3 id="error-diffusion">One Row of Grey</h3>
<p>All pixels in a row should be $40\%$ white. Go from left to right. If you have at least $50\%$, print white, and otherwise black. Then pass on what is left over or missing:</p>
<table class="steps">
<thead><tr><th>pixel</th><th>wanted</th><th>plus debt</th><th>printed</th><th>new debt</th></tr></thead>
<tbody>
<tr><td>1</td><td>40</td><td>40</td><td>black, 0</td><td>40</td></tr>
<tr><td>2</td><td>40</td><td>80</td><td class="result">white, 100</td><td>&minus;20</td></tr>
<tr><td>3</td><td>40</td><td>20</td><td>black, 0</td><td>20</td></tr>
<tr><td>4</td><td>40</td><td>60</td><td class="result">white, 100</td><td>&minus;40</td></tr>
<tr><td>5</td><td>40</td><td>0</td><td>black, 0</td><td>0</td></tr>
</tbody>
</table>
<p>Two of five pixels are white, and that is exactly $40\%$. Then it begins again.</p>
<p><b>Nothing is lost.</b> Each mistake is paid back by the next pixel. So every part of the row has the right brightness, and that is all your eye needs.</p>

<h3 id="floyd-steinberg">Passing On in Four Directions</h3>
<p>In a picture there are many rows. If each row does it alone, they all make the same pattern, and you see vertical stripes. So share the debt among four neighbours that haven't been printed yet:</p>
<table class="steps">
<tbody>
<tr><td></td><td class="result">this pixel</td><td>7</td></tr>
<tr><td>3</td><td>5</td><td>1</td></tr>
</tbody>
</table>
<p>The right one gets $7$ of $16$ parts, and the three below get $3$, $5$ and $1$. If you owe $40\%$, that makes $17.5\%$, $7.5\%$, $12.5\%$ and $2.5\%$.</p>
<p>Robert Floyd and Louis Steinberg chose these numbers in 1976. They tried many, and with these a medium grey becomes a clean chessboard.</p>

<h3 id="ordered-dithering">A Fixed Pattern</h3>
<p>There is another way, in which no pixel needs to know anything about the others. Put a small pattern of limits over the picture, again and again. With four pixels it looks like this:</p>
<table class="steps">
<tbody>
<tr><td>12%</td><td>62%</td></tr>
<tr><td>87%</td><td>37%</td></tr>
</tbody>
</table>
<p>A pixel becomes white if it is lighter than its limit. For $40\%$ that is true in two of the four places. For $70\%$ it is true in three. So the darker the grey, the fewer white dots, and they are always spread out well.</p>
<p>With only four places you get five shades of grey. In practice people use $8 \times 8$, and that gives $65$. Bryce Bayer worked out good patterns for it in 1973. If you have a digital camera, you know his name from the colour filter in it.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Here is the same strip from black to white in three ways:</p>
<img src="img/strips.svg" alt="a strip from black to white in black and white pixels: simply rounded it is half black and half white; with a fixed pattern it has regular crosses that get lighter from left to right; with the debt passed on it has fine irregular dots"/>
<p>To compare them, we blurred a photo and its dots, as your eye does from a distance, and measured the difference:</p>
<table class="steps">
<thead><tr><th>method</th><th>difference</th></tr></thead>
<tbody>
<tr><td>simply round</td><td>0.311</td></tr>
<tr><td>Atkinson</td><td>0.046</td></tr>
<tr><td>fixed pattern, 8 &times; 8</td><td>0.022</td></tr>
<tr><td>Floyd and Steinberg</td><td class="result">0.011</td></tr>
</tbody>
</table>
<ul>
<li><b>A single picture.</b> Pass on the debt. It is the best and still simple.</li>
<li><b>A film or a game.</b> Take the fixed pattern. If one pixel changes, the others stay as they are. If you pass on the debt, one small change makes all dots after it jump, and the picture flickers.</li>
<li><b>A strong look.</b> Bill Atkinson passed on only three quarters of the debt on the first Macintosh. Light parts become quite white and dark parts quite black, and that has its own charm.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Half grey isn't half as bright.</b> The number $128$ in a picture file looks half as bright as $255$, but it stands for only about $22\%$ of the light. Turn the numbers into real light first, or your print gets too bright.</p>
<p><b>Don't make the picture smaller afterwards.</b> The dots then mix in an ugly way. First bring it to its final size, then print dots.</p>
<p><b>Ink runs.</b> A single black dot on paper is larger than a pixel, so real printers use a little less ink than you would think.</p>
<p>With colours you do the same for each ink. And if you have more than two shades, round to the nearest one and pass on what is left. In books the first method is called error diffusion, and the second is ordered dithering.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>pass_it_on(picture) {
  for each row, for each pixel from left to right {
    v <- picture[row][x]              # 0 to 1
    if v >= 1/2: p <- 1, else p <- 0
    debt <- v - p
    out[row][x] <- p
    picture[row][x+1]   += debt * 7/16
    picture[row+1][x-1] += debt * 3/16
    picture[row+1][x]   += debt * 5/16
    picture[row+1][x+1] += debt * 1/16
  }
}

fixed_pattern(picture, limits) {      # n x n limits
  for each pixel:
    out[row][x] <- picture[row][x]
                   > limits[row mod n][x mod n]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a method, and the picture on the left is printed on the right with only black and white. Step back from the screen or half close your eyes. The number says how different the two look from a distance.</p>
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
    document.getElementById('dinote').textContent = ({ threshold: 'Simply rounded', ordered: 'Fixed pattern, 8 x 8', floyd: 'Floyd and Steinberg', serpentine: 'Floyd and Steinberg, there and back', atkinson: 'Atkinson' })[m] + ': ' + out.flat().filter(v => v).length.toLocaleString('en-US') + ' white pixels. The picture has as much light as ' + Math.round(diImg.flat().reduce((a, b) => a + b, 0)).toLocaleString('en-US') + ' of them. Difference from a distance: ' + perceivedError(diImg, out).toFixed(3) + '.';
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="diRun('threshold')">Simply round</button> <button onClick="diRun('ordered')">Fixed pattern</button> <button onClick="diRun('floyd')">Pass it on</button>
  <button onClick="diRun('serpentine')">There and back</button> <button onClick="diRun('atkinson')">Atkinson</button>
  <div style="display: flex; gap: 1em; flex-wrap: wrap;"><canvas id="dio" width="192" height="144" style="width: 288px; image-rendering: pixelated;"></canvas><canvas id="did" width="192" height="144" style="width: 288px; image-rendering: pixelated;"></canvas></div>
  <p id="dinote"></p>
</div>'''
further = [
 '<li>An Optimum Method for Two-Level Rendition of Continuous-Tone Pictures - Bayer (1973), IEEE International Conference on Communications.</li>',
 '<li>An Adaptive Algorithm for Spatial Greyscale - Floyd and Steinberg (1976), Proceedings of the Society for Information Display 17(2).</li>',
 '<li><a rel="external" href="https://doi.org/10.7551/mitpress/2421.001.0001">Digital Halftoning</a> - Ulichney (1987), MIT Press.</li>',
]
page('dithering/index.html', 'Dithering', body, 'cores/dithering.js', demo_js, demo_html, 'diRun("floyd");', further)
