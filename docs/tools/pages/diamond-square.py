import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Hold a string by its two ends and pull the middle up or down a little.
You have two shorter pieces now, so do the same to each, but only half as
hard. Go on for ten rounds and the string looks like the skyline of a mountain
range.</p>
<p>This post describes midpoint displacement and its two-dimensional
form, the diamond-square algorithm, which make fractal terrain by
repeatedly filling in midpoints with the average of their neighbours plus
a random offset that shrinks at each scale. Fournier, Fussell and
Carpenter introduced it in 1982 as a fast approximation to fractional
Brownian motion, the model Mandelbrot had proposed for landscapes, and
it was a staple of early computer graphics, games and flight simulators.
It needs no noise function, only random numbers, and its one parameter
directly sets the terrain's roughness, its fractal dimension.</p>
<p>Its known
flaw, creases along the grid, is part of why
<a href="../fractal-noise/index.html">Perlin Noise and Fractal Brownian Motion</a> later took over. I
like it because it shows exactly where the fractal comes from: the same
rule, applied at every scale.</p>

<h3 id="midpoints">Midpoints</h3>
<p>On a line: start with the two ends. Set the midpoint to the average
of the ends plus a random offset of size up to $a$. Then do the same for
the midpoints of both halves, with offsets up to $a \cdot 2^{-H}$, and so
on, halving the segments and multiplying the offset size by $2^{-H}$ each
round. With $H = 1$ the nudges halve every time, and with $H = 0.3$ they keep
$81\%$ of their size, so small stretches stay almost as wild as large
ones:</p>
<img src="img/midpoint.svg" alt="left: three rounds of midpoint displacement on a line, each adding midpoints to the previous profile, shown in gray; right: finished profiles for H = 0.3, 0.6 and 0.9 from the same random numbers, the first jagged and the last smooth" style="display: block; width: 92%; margin: 2em auto;"/>
<p>After $n$ rounds there are $2^n + 1$ points. Points $d$ apart differ
by about $d^H$, the scaling of fractional Brownian motion with Hurst
exponent $H$, so the profile looks statistically the same at every zoom
after stretching heights by $2^H$ per halving of the scale. $H$ near $1$
gives smooth rolling hills; $H$ near $0$ jagged peaks. The graph of the
profile has fractal dimension $2 - H$, and a surface built the same way
$3 - H$.</p>

<h3 id="diamonds-and-squares">Diamonds and Squares</h3>
<p>On a $(2^n + 1) \times (2^n + 1)$ grid, with the four corners set,
each round has two steps with the same offset size:</p>
<ul>
<li><strong>Diamond step.</strong> For each square of the current size,
set its centre to the average of its four corners plus noise.</li>
<li><strong>Square step.</strong> For each edge midpoint of those squares,
set it to the average of its four neighbours, two corners and two
centres, which form a diamond, plus noise; at the border of the map only
three exist.</li>
</ul>
<p>Then halve the size and shrink the noise by $2^{-H}$. Every cell is
set exactly once, from cells set before it, so the whole map takes time
linear in its $4^n$ cells.</p>
<p>The demo's code kept the corners, set every
cell, and stayed within the sum of the offset sizes. The mean squared
height difference grew with distance $d$ like $d^{2H}$: fitted exponents
$0.60$, $1.12$ and $1.57$ for $H = 0.3$, $0.6$ and $0.9$, against the
ideal $0.6$, $1.2$ and $1.8$. The shortfall at large $H$ is a known
limit of the method, whose offsets do not reproduce the long-range
correlations of true fractional Brownian motion.</p>
<p>Miller (1986) pointed out the method's artefacts: cells set early
anchor everything around them, and the averaging along the original grid
lines leaves visible creases and peaks in a grid pattern. Variants that
average over larger neighbourhoods, or Fourier synthesis with a $1/f^\beta$
spectrum, avoid them at more cost.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>diamond_square(n, H) {
  N <- 2^n + 1; set the four corners
  step <- N - 1; a <- 1
  while step > 1 {
    half <- step / 2
    for each square of side step:     # diamond
      centre <- mean(4 corners) + noise(a)
    for each edge midpoint:           # square
      point <- mean(up to 4 neighbours
                    at distance half) + noise(a)
    step <- half; a <- a * 2^-H
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can generate a heightmap, shaded as if lit from the upper
left and coloured by height, and change its size and the roughness $H$.
The same seed with a different $H$ keeps the large shapes and changes the
fine detail.</p>
'''
demo_js = ESC + r'''

let dsSeed = 7;
function dsRun(newSeed) {
    if (newSeed) dsSeed = 1 + Math.floor(Math.random() * 1e9);
    const n = +document.getElementById('dsn').value, H = +document.getElementById('dsh').value;
    document.getElementById('dshv').textContent = H.toFixed(2);
    const t0 = performance.now(), { N, h } = diamondSquare(n, H, dsSeed), ms = performance.now() - t0;
    let lo = Infinity, hi = -Infinity; for (const v of h) { if (v < lo) lo = v; if (v > hi) hi = v; }
    const cv = document.getElementById('dscv'); cv.width = N; cv.height = N;
    const ctx = cv.getContext('2d'), img = ctx.createImageData(N, N), sea = lo + 0.45 * (hi - lo), scale = 6 * N / (hi - lo);
    for (let y = 0; y < N; y++) for (let x = 0; x < N; x++) {
        const v = h[y * N + x], z = (v - lo) / (hi - lo);
        const dx = h[y * N + Math.min(N - 1, x + 1)] - h[y * N + Math.max(0, x - 1)], dy = h[Math.min(N - 1, y + 1) * N + x] - h[Math.max(0, y - 1) * N + x];
        const shade = Math.max(0.35, Math.min(1.25, 0.9 - (dx + dy) * scale / N));
        let c = v < sea ? [40, 90, 160 + 70 * z] : z < 0.5 ? [200, 190, 140] : z < 0.75 ? [70, 135, 60] : z < 0.9 ? [125, 110, 95] : [240, 240, 240];
        if (v >= sea) c = c.map(t => Math.min(255, t * shade));
        img.data.set([c[0], c[1], c[2], 255], 4 * (y * N + x));
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('dsnote').textContent = N + ' × ' + N + ' heightmap, H = ' + H.toFixed(2) + ' (surface dimension about ' + (3 - H).toFixed(2) + '), ' + ms.toFixed(0) + ' ms.';
}
'''
demo_html = r'''
<div id="demo">
  <label>size <select id="dsn" onchange="dsRun(false)"><option value="6">65</option><option value="7">129</option><option value="8" selected>257</option><option value="9">513</option></select></label>
  <label>H <input type="range" id="dsh" min="0.1" max="1" step="0.05" value="0.7" oninput="dsRun(false)"/> <span id="dshv">0.70</span></label>
  <button onClick="dsRun(true)">New seed</button>
  <div><canvas id="dscv" width="257" height="257" style="width: 320px; height: 320px; image-rendering: pixelated; border: 1px solid gray;"></canvas></div>
  <p id="dsnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/358523.358553">Computer Rendering of Stochastic Models</a> - Fournier, Fussell and Carpenter (1982).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/15886.15890">The Definition and Rendering of Terrain Maps</a> - Miller (1986), the diamond-square form and its creases.</li>',
 '<li>The Fractal Geometry of Nature - Mandelbrot (1982), fractional Brownian motion as a model of landscapes.</li>',
]
page('diamond-square/index.html', 'Diamond-Square Terrain', body, 'cores/diamond-square.js', demo_js, demo_html, 'dsRun(false);', further)
