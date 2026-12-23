import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to draw mountains. Give every point a random height, and you get
the snow of an old television. Real land is random too, but points next to
each other have almost the same height. So choose the random numbers only at
the crossings of a coarse grid, and blend smoothly in between.</p>
<p>That is the idea of Perlin noise and fractional Brownian motion
(fBm), the standard way to make random-looking detail that is smooth,
repeatable and controllable: terrain heightmaps, clouds, marble and wood
textures, flickering fire, the wobble of a procedural animation. Ken
Perlin devised gradient noise after working on the film <em>Tron</em>,
published it in 1985, and received an Academy Award for technical
achievement for it; and his
2002 revision fixed its artefacts.</p>
<p>One octave of noise is a smooth bumpy
function with features about one unit apart. Summing octaves at doubling
frequencies and halving amplitudes gives detail at every scale, a
statistical fractal.</p>
<p>I like it because a table of $256$ shuffled numbers
and a polynomial produce whole landscapes.</p>

<h3 id="gradient-noise">Gradient Noise</h3>
<p>Place a lattice on the plane and give each lattice point a
pseudo-random gradient, a direction chosen by hashing its coordinates
through a fixed random permutation of $0, \dots, 255$. For a point
$(x, y)$ inside a cell, each of the four corners predicts a value: the
dot product of the corner's gradient with the offset from the corner to
$(x, y)$. The noise blends the four predictions with the fade curve
$f(t) = 6t^5 - 15t^4 + 10t^3$ in each direction. At a lattice point the
offset is zero, so the noise is zero there, and the gradient sets the
slope.</p>
<p>The fade curve decides how much each corner counts. A quarter of the way
across, the near corner still has $90\%$ of the say, and in the middle both
have half. The curve has zero first and second derivatives at $0$ and
$1$, so the result is smooth across cell edges; Perlin's original curve,
$3t^2 - 2t^3$, left a visible jump in the second derivative, which his
2002 paper replaced. Because the hash repeats with period $256$, so does
the noise.</p>
<p>Blending random <em>values</em> at the lattice instead of gradients
(value noise) is simpler, but its features line up with the axes and its
peaks sit at lattice points. Gradient noise moves the extremes between
lattice points, which hides the grid.</p>

<h3 id="octaves">Octaves</h3>
<p>fBm sums octaves of noise:
$$\text{fbm}(x) = \sum_{o=0}^{k-1} g^o\, \text{noise}(\lambda^o x),$$
with lacunarity $\lambda$, usually $2$, and gain $g$, usually $1/2$. So
four octaves have heights in the ratio $1$, $\frac12$, $\frac14$ and
$\frac18$: the first one makes the mountains and the last one the stones.
Each octave adds features at twice the frequency and half the
amplitude:</p>
<img src="img/octaves.svg" alt="four octaves of one-dimensional gradient noise, each with twice the frequency and half the amplitude of the one above, and their sum, which has both large hills and small wiggles" style="display: block; width: 88%; margin: 2em auto;"/>
<p>Over a range of scales the result looks the same when zoomed, after
rescaling heights, which is what makes it read as natural.</p>
<p>The gain sets
the roughness: the sum behaves like fractional Brownian motion with
Hurst exponent $H = -\log_2 g$, so $g = 1/2$ gives $H = 1$ and larger
gains give rougher, more jagged surfaces. Variants change the sum: taking
$1 - |\text{noise}|$ in each octave gives ridged mountains, and warping the
input by another noise gives swirls.</p>
<p>The demo's code checked that its noise is zero on the lattice,
periodic with period $256$, bounded, and has matching slopes from both
sides of each cell edge. Its fBm increments grew as the distance grew,
and less steeply with a larger gain, the rougher setting.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>dot(u, v) = u.x * v.x + u.y * v.y
lerp(a, b, t) = a + t * (b - a)
fade(t) = t^3 * (t * (6 * t - 15) + 10)      # smooth step: flat at 0 and 1

noise(x, y) {
  X, Y <- floor(x), floor(y); u, v <- x - X, y - Y
  for each corner (i, j) in {0,1}^2:
    g <- gradient[hash(X + i, Y + j)]
    n[i][j] <- dot(g, (u - i, v - j))
  a <- lerp(n[0][0], n[1][0], fade(u))
  b <- lerp(n[0][1], n[1][1], fade(u))
  return lerp(a, b, fade(v))
}

fbm(x, y) = sum over o of g^o * noise(2^o * x, 2^o * y)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can change the number of octaves, the gain and the
frequency, and see the result as terrain (water, sand, grass, rock and
snow by height) or as grey values.</p>
'''
demo_js = ESC + r'''

let fnPerm = makePerm(1);
function fnRun(newSeed) {
    if (newSeed) fnPerm = makePerm(1 + Math.floor(Math.random() * 1e9));
    const oct = +document.getElementById('fno').value, gain = +document.getElementById('fng').value, freq = +document.getElementById('fnf').value, mode = document.getElementById('fnm').value;
    document.getElementById('fnov').textContent = oct; document.getElementById('fngv').textContent = gain.toFixed(2);
    const W = 256, cv = document.getElementById('fncv'), ctx = cv.getContext('2d'), img = ctx.createImageData(W, W), t0 = performance.now();
    for (let j = 0; j < W; j++) for (let i = 0; i < W; i++) {
        const x = i / W * freq, y = j / W * freq;
        const h = mode === 'value' ? valueNoise2(fnPerm, x, y) : fbm2(fnPerm, x, y, oct, 2, gain);
        let c;
        if (mode === 'terrain') {
            const z = h * 1.6;
            c = z < -0.05 ? [40, 90, 170 + 60 * z] : z < 0 ? [210, 200, 150] : z < 0.3 ? [70, 140 - 80 * z, 60] : z < 0.5 ? [120, 110, 100] : [240, 240, 245];
        } else { const g = Math.max(0, Math.min(255, 128 + 160 * h)); c = [g, g, g]; }
        img.data.set([c[0], c[1], c[2], 255], 4 * (j * W + i));
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('fnnote').textContent = (mode === 'value' ? 'One octave of value noise, for comparison' : oct + ' octave' + (oct > 1 ? 's' : '') + ' of Perlin noise, gain ' + gain.toFixed(2)) + ', ' + freq + ' lattice cells across; ' + (W * W).toLocaleString('en-US') + ' pixels in ' + (performance.now() - t0).toFixed(0) + ' ms.';
}
'''
demo_html = r'''
<div id="demo">
  <label>octaves <input type="range" id="fno" min="1" max="8" value="6" oninput="fnRun(false)"/> <span id="fnov">6</span></label>
  <label>gain <input type="range" id="fng" min="0.3" max="0.8" step="0.05" value="0.5" oninput="fnRun(false)"/> <span id="fngv">0.50</span></label><br/>
  <label>frequency <select id="fnf" onchange="fnRun(false)"><option>2</option><option selected>4</option><option>8</option></select></label>
  <label>show <select id="fnm" onchange="fnRun(false)"><option value="terrain" selected>terrain</option><option value="grey">grey</option><option value="value">value noise</option></select></label>
  <button onClick="fnRun(true)">New seed</button>
  <div><canvas id="fncv" width="256" height="256" style="width: 320px; height: 320px; border: 1px solid gray;"></canvas></div>
  <p id="fnnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/325165.325247">An Image Synthesizer</a> - Perlin (1985).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/566654.566636">Improving Noise</a> - Perlin (2002), the quintic fade curve.</li>',
 '<li>Texturing and Modeling: A Procedural Approach - Ebert, Musgrave, Peachey, Perlin and Worley (2003), with Musgrave on fractal terrains.</li>',
]
page('fractal-noise/index.html', 'Perlin Noise and Fractal Brownian Motion', body, 'cores/fractal-noise.js', demo_js, demo_html, 'fnRun(false);', further)
