import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Draw three dots as the corners of a triangle, and start anywhere. Roll a
die to pick a corner, go half of the way towards it, and make a mark. Do that
a few thousand times. You might expect a grey cloud, but out comes the
Sierpiński triangle, with every hole in its place.</p>
<p>This post describes iterated function systems and the chaos game: a
handful of affine maps, each shrinking the plane, define a fractal as
the one set that is the union of its own images under all the maps, and
applying the maps in a random order to a single point draws that set.
Hutchinson proved in 1981 that such a set always exists and is unique,
and Barnsley turned it into a way to describe images compactly; his fern
is drawn by four maps, $24$ numbers in all. Beyond the pictures, the
same machinery underlies fractal image compression, procedural plants
in graphics, and the "collage theorem" approach of approximating a shape
by finding maps that tile it with copies of itself.</p>
<p>I like it because
the result does not depend on the starting point, the order of the maps,
or chance, though the method is nothing but chance.</p>

<h3 id="the-attractor">The Attractor</h3>
<p>Take maps $w_1, \dots, w_k$, each $w_i(x, y) = (ax + by + e,\ cx + dy + f)$
with a matrix that shrinks distances by some factor below $1$. The
<em>Hutchinson operator</em> sends a set $S$ to
$W(S) = w_1(S) \cup \dots \cup w_k(S)$. It shrinks the Hausdorff distance
between any two compact sets by the largest of the factors, so by the
contraction mapping theorem it has exactly one fixed point, the
<em>attractor</em> $A = W(A)$, and $W$ applied repeatedly to any starting set
converges to it.</p>
<p>Barnsley's fern is four such maps: one squashes
everything onto the stem, one makes the slightly smaller, slightly
rotated copy that continues upward, and two make the bottom pair of
leaflets:</p>
<img src="img/fern.svg" alt="left: Barnsley's fern from 150,000 chaos-game points, coloured by the map that placed them: the stem in brown, the large upper copy in green, and the lower left and right leaflets in blue and red; right: the fern's bounding box and its four images under the maps" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Applying all $k$ maps to every point, the deterministic way, gives
$k^n$ points after $n$ rounds. The chaos game keeps one point and
applies one randomly chosen map per step. With the three dots every
step halves the distance, so after ten steps only a thousandth of it is
left.</p>
<p>In general, each map shrinks the distance
to $A$, so after a few dozen steps the point is within a pixel of the
attractor and stays there, and with every map chosen with positive
probability, the point visits every part of $A$. Its long-run frequencies
are the attractor's invariant measure; probabilities proportional to each
map's determinant, the area it keeps, fill the attractor about evenly.</p>
<p>The demo's code was checked exactly on the Sierpiński triangle with
corners $(0, 0)$, $(1, 0)$, $(0, 1)$, where a point belongs to the
attractor exactly when $x$ and $y$ never have a $1$ in the same binary
place: all $100{,}000$ chaos-game points passed for $40$ places, each
corner triangle got a third of them, a start at $(1000, -1000)$ was in
the triangle after $40$ steps, and every point lay next to the $6{,}561$
points of $8$ rounds of the deterministic iteration.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>chaos_game(maps, probabilities, n) {
  (x, y) <- any point
  repeat 20 times:              # reach the attractor
    (x, y) <- w(x, y), w random
  repeat n times {
    pick map w with its probability
    (x, y) <- w(x, y)
    plot (x, y)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can draw four attractors with the chaos game, colouring
each point by the map that placed it, and switch between the usual
probabilities and probabilities by area. With equal probabilities the
fern's stem map, which keeps no area, gets a quarter of the points and
the fronds look thin.</p>
'''
demo_js = ESC + r'''

function cgRun() {
    const kind = document.getElementById('cgk').value, n = +document.getElementById('cgn').value, mode = document.getElementById('cgp').value;
    let maps = IFS[kind];
    if (mode === 'area') maps = evenProbabilities(maps);
    else if (mode === 'equal') maps = maps.map(m => [...m.slice(0, 6), 1]);
    const t0 = performance.now(), { xs, ys, which } = chaosGame(maps, n), ms = performance.now() - t0;
    let x0 = Infinity, x1 = -Infinity, y0 = Infinity, y1 = -Infinity;
    for (let i = 0; i < n; i++) { if (xs[i] < x0) x0 = xs[i]; if (xs[i] > x1) x1 = xs[i]; if (ys[i] < y0) y0 = ys[i]; if (ys[i] > y1) y1 = ys[i]; }
    const W = 360, cv = document.getElementById('cgcv'), ctx = cv.getContext('2d'), sc = (W - 10) / Math.max(x1 - x0, y1 - y0), img = ctx.createImageData(W, W);
    const COLS = [[160, 82, 45], [42, 138, 42], [37, 99, 235], [220, 38, 38]];
    for (let i = 0; i < n; i++) {
        const px = Math.floor(5 + (xs[i] - x0) * sc + (W - 10 - (x1 - x0) * sc) / 2), py = Math.floor(W - 5 - (ys[i] - y0) * sc - (W - 10 - (y1 - y0) * sc) / 2);
        if (px < 0 || py < 0 || px >= W || py >= W) continue;
        const c = COLS[which[i] % 4], o = 4 * (py * W + px);
        img.data[o] = c[0]; img.data[o + 1] = c[1]; img.data[o + 2] = c[2]; img.data[o + 3] = Math.min(255, img.data[o + 3] + 110);
    }
    ctx.putImageData(img, 0, 0);
    document.getElementById('cgnote').textContent = n.toLocaleString('en-US') + ' points in ' + ms.toFixed(0) + ' ms; probabilities ' + maps.map(m => (m[6] / maps.reduce((s, q) => s + q[6], 0)).toFixed(2)).join(', ') + '; contraction factors ' + maps.map(m => contraction(m).toFixed(2)).join(', ') + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>system <select id="cgk" onchange="cgRun()"><option value="fern">Barnsley's fern</option><option value="sierpinski">Sierpiński triangle</option><option value="dragon">Heighway dragon</option><option value="maple">maple leaf</option></select></label>
  <label>points <select id="cgn" onchange="cgRun()"><option>2000</option><option>20000</option><option selected>200000</option><option>1000000</option></select></label>
  <label>probabilities <select id="cgp" onchange="cgRun()"><option value="given" selected>usual</option><option value="area">by area</option><option value="equal">equal</option></select></label>
  <div><canvas id="cgcv" width="360" height="360" style="width: 360px; height: 360px; max-width: 100%; border: 1px solid gray;"></canvas></div>
  <p id="cgnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1512/iumj.1981.30.30055">Fractals and Self Similarity</a> - Hutchinson (1981), existence and uniqueness of the attractor.</li>',
 '<li><a rel="external" href="https://doi.org/10.1098/rspa.1985.0057">Iterated Function Systems and the Global Construction of Fractals</a> - Barnsley and Demko (1985).</li>',
 '<li>Fractals Everywhere - Barnsley (1988), with the fern and the collage theorem.</li>',
]
page('chaos-game/index.html', 'Iterated Function Systems and the Chaos Game', body, 'cores/chaos-game.js', demo_js, demo_html, 'cgRun();', further)
