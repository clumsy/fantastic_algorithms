import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Take a number $c$. Start at $0$, square, add $c$, and repeat. With
$c = 1$ you get $1, 2, 5, 26, 677$ and soon leave every bound. With
$c = -1$ you go $-1, 0, -1, 0$ for ever. Colour each point of the plane by
which of the two happens, and you have the most famous picture in
mathematics.</p>
<p>This post is about drawing it well and quickly,
rather than about the set itself. The basic loop, iterating
$z \to z^2 + c$ from $z = 0$ and counting the steps until $|z|$ exceeds
$2$, is well known; what makes a good renderer is four refinements. A
fractional escape count removes the bands of integer counts, a distance
estimate draws the thin filaments that pixels miss, a closed-form test
skips the two largest regions inside the set, and Mariani-Silver
subdivision skips large areas of equal colour entirely. Mandelbrot
published the first pictures in 1980; Douady and Hubbard proved the set
connected, which is what makes the subdivision trick sound. The same
techniques carry over to Julia sets and to other escape-time fractals.</p>
<p>I like the distance estimate most: one extra complex multiplication per
step turns a pixel's count into the distance to an infinitely detailed
boundary.</p>

<h3 id="smooth-colouring">Smooth Colouring</h3>
<p>Points escape after an integer number of steps $n$, so colouring by
$n$ gives bands. Escape with a large radius $R$ instead of $2$, say
$256$; once $|z|$ is large, each step squares it, so $\log\log|z|$
grows by $\log 2$ per step. So how far a point overshoots $R$ says what
fraction of the last step it really needed. The fractional count
$$\nu = n + 1 - \log_2 \log |z_n|$$
is then continuous in $c$, and colouring by $\nu$ blends the bands into
smooth gradients. The demo's tests compared neighbouring points
$10^{-7}$ apart and found $\nu$ changing by less than $0.0003$ away from
the boundary.</p>

<h3 id="distance-estimation">Distance Estimation</h3>
<p>The set's boundary is full of filaments thinner than a pixel; sampled
at pixel centres they break into dust or vanish. Iterate the derivative
along with $z$, $z'_{n+1} = 2 z_n z'_n + 1$ from $z'_0 = 0$. At escape,
$$d \approx \frac{2\, |z_n| \log |z_n|}{|z'_n|}$$
estimates the distance from $c$ to the set, within a factor of $4$ by
the Koebe quarter theorem (Milnor and Thurston). Colouring every pixel
with $d$ below a fraction of the pixel size draws the filaments as
continuous lines. On the real axis to the right of $1/4$, where the true
distance is $c - 1/4$, the demo's estimate was within that factor.</p>

<h3 id="skipping-work">Skipping Work</h3>
<p>Pixels inside the set are the expensive ones: they run all the way
to the iteration limit. Most of them lie in the main cardioid or the
round bulb to its left, and both have closed forms: with
$q = (x - \tfrac14)^2 + y^2$, $c = x + iy$ is in the cardioid when
$q(q + x - \tfrac14) \le y^2/4$, and in the bulb when
$(x + 1)^2 + y^2 \le 1/16$. On random points of the usual view the test
caught about $15\%$, all genuinely inside.</p>
<p>Mariani and Silver's subdivision goes further. Compute the border of
a rectangle; if every border pixel has the same count, fill the inside
without computing it, otherwise split the rectangle in four and
recurse. The Mandelbrot set is connected and so is its complement, so
an inside region cannot hide in a rectangle whose border is all outside,
nor an outside region in one whose border is all inside; for equal
escape counts the rule is a heuristic, but a very good one:</p>
<img src="img/subdivision.svg" alt="the Mandelbrot set in gray levels, with the rectangles that Mariani-Silver filled from their border outlined: large blue ones in the outer region and red ones inside the main cardioid; 7,703 of 10,800 pixels were computed" style="display: block; width: 85%; margin: 2em auto;"/>
<p>On a $200 \times 150$ view in the tests, subdivision computed $59\%$
of the pixels and matched the full render on every one. The saving
grows with the image size and the iteration limit, since the borders
grow linearly but the areas quadratically.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>escape(c) {
  if c in cardioid or bulb: inside
  z <- 0; dz <- 0
  for n = 1 .. max {
    dz <- 2 * z * dz + 1; z <- z^2 + c
    if |z| > R:
      return nu = n + 1 - log2(log |z|),
             d = 2 |z| log |z| / |dz|
  }
  inside
}

fill(rect) {               # Mariani-Silver
  compute the border
  if all equal: paint the inside
  else if small: compute all
  else: fill each quarter
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can click to zoom in by $4$ times around a point, or
shift-click to zoom out, and switch between smooth colouring, the
distance estimate and plain banded counts. The note reports how many
pixels Mariani-Silver actually computed.</p>
'''
demo_js = ESC + r'''

let mbView = { cx: -0.6, cy: 0, w: 3.2 };
function mbRender() {
    const W = 360, H = 270, mode = document.getElementById('mbm').value, maxIter = +document.getElementById('mbi').value;
    const view = { x0: mbView.cx - mbView.w / 2, y0: mbView.cy - mbView.w * H / W / 2, w: mbView.w }, scale = view.w / W, t0 = performance.now();
    const cv = document.getElementById('mbcv'), ctx = cv.getContext('2d'), img = ctx.createImageData(W, H);
    let computed = W * H;
    if (mode === 'bands') {
        const ms = renderMS(W, H, view, maxIter); computed = ms.computed;
        for (let k = 0; k < W * H; k++) { const n = ms.counts[k], c = n >= maxIter ? [0, 0, 0] : n % 2 ? [37, 99, 235] : [235, 240, 255]; img.data.set([c[0], c[1], c[2], 255], 4 * k); }
    } else {
        for (let j = 0; j < H; j++) for (let i = 0; i < W; i++) {
            const r = escape(view.x0 + (i + 0.5) * scale, view.y0 + (H - j - 0.5) * scale, maxIter);
            let c;
            if (r.inside) c = [0, 0, 0];
            else if (mode === 'distance') { const t = Math.min(1, r.dist / scale / 2); c = [255 * t, 255 * t, 255 * (0.3 + 0.7 * t)]; }
            else c = mbPalette(Math.sqrt(r.smooth) / 3);
            img.data.set([c[0], c[1], c[2], 255], 4 * (j * W + i));
        }
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('mbnote').textContent = 'Centre ' + mbView.cx.toPrecision(10) + (mbView.cy >= 0 ? ' + ' : ' − ') + Math.abs(mbView.cy).toPrecision(10) + 'i, width ' + mbView.w.toExponential(2) + ', ' + maxIter + ' iterations, ' + (performance.now() - t0).toFixed(0) + ' ms' +
        (mode === 'bands' ? '; Mariani-Silver computed ' + (100 * computed / (W * H)).toFixed(0) + '% of the pixels.' : '.') + (mbView.w < 1e-13 ? ' Doubles run out of precision about here.' : '');
}
const MB_STOPS = [[10, 20, 70], [40, 100, 200], [240, 240, 240], [255, 160, 30], [120, 40, 10]];
function mbPalette(t) {                         // a repeating ramp: navy, blue, white, orange, brown
    t = (t % 1 + 1) % 1 * (MB_STOPS.length - 1);
    const k = Math.floor(t), f = t - k, a = MB_STOPS[k], b = MB_STOPS[k + 1];
    return [a[0] + f * (b[0] - a[0]), a[1] + f * (b[1] - a[1]), a[2] + f * (b[2] - a[2])];
}
function mbClick(e) {
    const cv = document.getElementById('mbcv'), r = cv.getBoundingClientRect(), W = 360, H = 270;
    const i = (e.clientX - r.left) / r.width * W, j = (e.clientY - r.top) / r.height * H;
    mbView.cx += (i / W - 0.5) * mbView.w; mbView.cy -= (j / H - 0.5) * mbView.w * H / W;
    mbView.w *= e.shiftKey ? 4 : 0.25;
    mbRender();
}
'''
demo_html = r'''
<div id="demo">
  <label>colour <select id="mbm" onchange="mbRender()"><option value="smooth" selected>smooth</option><option value="distance">distance estimate</option><option value="bands">banded counts</option></select></label>
  <label>iterations <select id="mbi" onchange="mbRender()"><option>100</option><option selected>500</option><option>2000</option></select></label>
  <button onClick="mbView = { cx: -0.6, cy: 0, w: 3.2 }; mbRender()">Reset</button>
  <button onClick="mbView = { cx: -0.7436438870371587, cy: 0.1318259042053566, w: 0.0005 }; mbRender()">Seahorse valley</button>
  <div><canvas id="mbcv" width="360" height="270" onclick="mbClick(event)" style="width: 360px; max-width: 100%; border: 1px solid gray; cursor: zoom-in;"></canvas></div>
  <p id="mbnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1111/j.1749-6632.1980.tb29690.x">Fractal Aspects of the Iteration of z → λz(1 − z) for Complex λ and z</a> - Mandelbrot (1980).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-1-4612-3784-6">The Science of Fractal Images</a> - Peitgen and Saupe, eds. (1988), with the distance estimator.</li>',
 '<li>Étude dynamique des polynômes complexes - Douady and Hubbard (1984-85), Publications Mathématiques d\'Orsay, connectedness of the set.</li>',
]
page('mandelbrot/index.html', 'Rendering the Mandelbrot Set', body, 'cores/mandelbrot.js', demo_js, demo_html, 'mbRender();', further)
