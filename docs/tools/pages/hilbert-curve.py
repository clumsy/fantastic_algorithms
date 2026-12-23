import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A postman has to call at every house of a square town, laid out as a grid.
Going row by row, he passes the house next door at once, but gets to the one
across the street only a whole row later. Is there a walk that keeps both
kinds of neighbours close together? Mostly, yes: finish one quarter of the
town before you enter the next, and do the same inside each quarter.</p>
<p>This is the Hilbert curve, a path that visits every cell
of a $2^k \times 2^k$ grid, moving only between neighbouring cells, and
how to convert between a cell $(x, y)$ and its position $d$ along the
path in $O(k)$ steps. As $k$ grows the curve fills the square, which is
how David Hilbert presented it in 1891, following Peano's first
space-filling curve. In programming its value is the key $d$: points
close in the plane mostly get close keys, so sorting by $d$ keeps nearby
data together. Spatial databases and R-tree bulk loading, geographic
cell systems such as Google's S2, image and matrix traversal that is kind
to the cache, and load balancing in parallel simulations all use it.</p>
<p>I like it because a fractal turns out to be a practical sort order.</p>

<h3 id="four-copies">Four Copies</h3>
<p>The order-$k$ curve is four copies of the order-$(k - 1)$ curve, one
per quadrant: the two upper copies unchanged, the lower-left one
reflected across its diagonal and the lower-right one across the other
diagonal, so that the end of each copy meets the start of the next:</p>
<img src="img/orders.svg" alt="Hilbert curves of orders 1, 2 and 3 on 2 by 2, 4 by 4 and 8 by 8 grids, and the Morton curve of order 3, whose long jumps are dashed" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The recursion gives the conversion. Write $d$ in base $4$; its most
significant digit says which quadrant the cell is in, the next one which
quadrant of that quadrant, and so on. Take $d = 27$ on the $8 \times 8$
grid. In base $4$ it is $123$: the cell is in quadrant $1$ of the whole grid,
in quadrant $2$ of that, and in quadrant $3$ of that. (The quadrants
are numbered $0$ to $3$ in the order in which the path visits them.)</p>
<p>Going from the smallest scale up,
each digit adds the quadrant's offset and reflects the coordinates built
so far into that quadrant's orientation. The reverse reads one bit of
$x$ and one of $y$ per level. Both take $O(k)$ bit operations; Skilling
(2004) gives versions for any number of dimensions.</p>

<h3 id="locality">Locality</h3>
<p>The simpler <em>Morton</em> or Z-order key just interleaves the bits
of $x$ and $y$. It is cheaper but makes long jumps, as in the right-hand
panel, so a small region of the plane can fall into many separate key
ranges. A database query for a rectangle needs one range scan per
contiguous run of keys. Moon, Jagadish, Faloutsos and Saltz (2001) derived
the Hilbert curve's expected number of runs: it grows with the query's
perimeter, not its area, and is smaller than for the Z-order curve. In the demo's tests, random rectangles up to $40 \times 40$ in a
$256 \times 256$ grid needed $21$ runs on average with Hilbert keys and
$40$ with Morton keys. In return, a Hilbert key is not as easy to
compare or split as a Morton key, whose quadtree structure is visible in
the bits.</p>
<p>The demo's code checked that the curve is a bijection with every
step between neighbours and that the two conversions invert each other,
for every cell of every grid up to $512 \times 512$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>d_to_xy(n, d) {           # n = 2^k
  x <- 0; y <- 0; t <- d
  for s = 1, 2, 4, ..., n/2 {
    rx <- 1 and (t >> 1)
    ry <- 1 and (t xor rx)
    if ry = 0 {           # reflect into place
      if rx = 1: x, y <- s-1-x, s-1-y
      swap x and y
    }
    x <- x + s * rx; y <- y + s * ry
    t <- t / 4
  }
  return (x, y)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can draw the curve of a chosen order and place a random
rectangle on it. The cells inside are coloured by the run of consecutive
keys they belong to, for the Hilbert key and for the Morton key; fewer
colours mean fewer range scans.</p>
'''
demo_js = ESC + r'''

let hcRect = null;
function hcRandom() { const k = +document.getElementById('hck').value, n = 2 ** k, w = 1 + Math.floor(Math.random() * Math.max(1, n / 3)), h = 1 + Math.floor(Math.random() * Math.max(1, n / 3)); hcRect = [Math.floor(Math.random() * (n - w + 1)), Math.floor(Math.random() * (n - h + 1)), w, h]; hcRun(); }
function hcRun() {
    const k = +document.getElementById('hck').value, n = 2 ** k, S = 230 / n;
    if (!hcRect || hcRect[0] + hcRect[2] > n || hcRect[1] + hcRect[3] > n) hcRect = [Math.floor(n / 4), Math.floor(n / 5), Math.max(1, Math.floor(n / 3)), Math.max(1, Math.floor(n / 4))];
    const [x0, y0, w, h] = hcRect, colours = ['blue', 'red', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta'];
    const panel = (ox, key, title) => {
        const pts = [], ks = [];
        for (let d = 0; d < n * n; d++) pts.push(key === 'h' ? hilbertD2XY(n, d) : mortonD2XY(d));
        let svg = '';
        for (let x = x0; x < x0 + w; x++) for (let y = y0; y < y0 + h; y++) ks.push([key === 'h' ? hilbertXY2D(n, x, y) : mortonXY2D(x, y), x, y]);
        ks.sort((a, b) => a[0] - b[0]);
        let run = 0;
        ks.forEach(([d, x, y], i) => { if (i && d !== ks[i - 1][0] + 1) run++; svg += '<rect x="' + (ox + x * S) + '" y="' + (10 + (n - 1 - y) * S) + '" width="' + S + '" height="' + S + '" fill="' + colours[run % colours.length] + '" fill-opacity="0.35"/>'; });
        if (k <= 7) svg += '<path d="' + pts.map(([x, y], i) => (i ? 'L' : 'M') + (ox + (x + 0.5) * S).toFixed(1) + ',' + (10 + (n - 0.5 - y) * S).toFixed(1)).join(' ') + '" fill="none" stroke="currentColor" stroke-width="' + (k <= 4 ? 1.5 : 0.8) + '" stroke-opacity="0.7"/>';
        svg += '<rect x="' + ox + '" y="10" width="' + n * S + '" height="' + n * S + '" fill="none" stroke="gray"/><text x="' + (ox + 115) + '" y="262" text-anchor="middle" font-size="12" fill="gray">' + title + ': ' + (run + 1) + ' run' + (run ? 's' : '') + '</text>';
        return { svg, runs: run + 1 };
    };
    const a = panel(5, 'h', 'Hilbert'), b = panel(250, 'm', 'Morton');
    document.getElementById('hcfig').innerHTML = '<svg viewBox="0 0 490 270" width="490" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">' + a.svg + b.svg + '</svg>';
    document.getElementById('hcnote').textContent = 'A ' + w + ' × ' + h + ' rectangle at (' + x0 + ', ' + y0 + ') in a ' + n + ' × ' + n + ' grid: ' + a.runs + ' runs of consecutive Hilbert keys, ' + b.runs + ' of Morton keys.';
}
'''
demo_html = r'''
<div id="demo">
  <label>order <select id="hck" onchange="hcRect = null; hcRun()"><option>2</option><option>3</option><option selected>4</option><option>5</option><option>6</option><option>7</option></select></label>
  <button onClick="hcRandom()">Random rectangle</button>
  <div id="hcfig"></div>
  <p id="hcnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01199431">Ueber die stetige Abbildung einer Line auf ein Flächenstück</a> - Hilbert (1891).</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/69.908985">Analysis of the Clustering Properties of the Hilbert Space-Filling Curve</a> - Moon, Jagadish, Faloutsos and Saltz (2001).</li>',
 '<li><a rel="external" href="https://doi.org/10.1063/1.1751381">Programming the Hilbert Curve</a> - Skilling (2004), in any number of dimensions.</li>',
]
page('hilbert-curve/index.html', 'Hilbert Curve', body, 'cores/hilbert-curve.js', demo_js, demo_html, 'hcRun();', further)
