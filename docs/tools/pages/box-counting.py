import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Halve the squares of your squared paper. A straight line then crosses
twice as many of them, and a filled patch covers four times as many. A
coastline does something in between, say $2.4$ times as many. That factor
tells you how wrinkled it is, and it even gives the coast a dimension: more
than a line, less than a surface.</p>
<p>This post describes box counting, the usual way to measure the
fractal dimension of a set from data: cover it with a grid of boxes of
side $\varepsilon$, count the boxes it touches, and see how the count
grows as the boxes shrink. A smooth curve needs about $1/\varepsilon$
boxes and a filled region $1/\varepsilon^2$; a fractal needs
$\varepsilon^{-D}$ for a dimension $D$ in between.</p>
<p>Mandelbrot's 1967
question, "How long is the coast of Britain?", turned on this: the
measured length keeps growing as the ruler shrinks, at a rate set by the
dimension. Box counting is applied to coastlines and river networks,
cracks and fracture surfaces, tumour and blood-vessel outlines in
medical images, and as a texture feature in image analysis.</p>
<p>I like it
because one loop over the points, repeated at a few scales, measures
something as abstract as dimension.</p>

<h3 id="counting-boxes">Counting Boxes</h3>
<p>For each box size $\varepsilon$, map every point $(x, y)$ to its box
$(\lfloor x/\varepsilon \rfloor, \lfloor y/\varepsilon \rfloor)$ and count
the distinct boxes with a hash set: $O(n)$ per scale for $n$ points.
Then fit a straight line to $\log N(\varepsilon)$ against
$\log(1/\varepsilon)$; its slope is the estimate
$$D \approx \frac{\log N(\varepsilon)}{\log(1/\varepsilon)}.$$
The Koch curve is four copies of itself at one third the size, so
shrinking the boxes by $3$ multiplies the count by $4$, and
$D = \log 4/\log 3 \approx 1.262$:</p>
<img src="img/koch.svg" alt="the Koch curve covered by the 18 boxes of side 1/8 and the 98 boxes of side 1/32 that it touches, and a log-log plot of box counts for box sizes 1/4 to 1/512 with a fitted slope of 1.257" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="choosing-the-scales">Choosing the Scales</h3>
<p>The fit only means something over the range of scales where the set
really is self-similar. Real data has two limits. Boxes much larger than
the set all contain it, and boxes smaller than the spacing of the
samples each hold one point, so the count stops growing at the number of
points and the slope falls to zero.</p>
<p>The demo's tests showed both: a
thousand points of the Sierpiński triangle filled nearly a thousand
boxes of side $2^{-12}$, whatever the true dimension. In between, the
grid's alignment matters for sets built on a particular ratio. The Cantor
dust, built in thirds, measured exactly $2 \log 2/\log 3 \approx 1.262$
with boxes in powers of $1/3$, but $1.309$ with powers of $1/2$. Averaging
over shifted grids, or using many scales and looking for a straight part
of the plot, is the usual remedy.</p>
<p>The demo's code measured a line at $0.97$, a filled square at $2.00$,
the Koch curve at $1.257$, the Sierpiński triangle, sampled by the chaos
game, at $1.61$ against $\log 3/\log 2 \approx 1.585$, and the trace of a
long random walk at $1.78$, on its way to the plane-filling $2$ of
Brownian motion.</p>
<p>Fractal terrain can be checked the same way. A height profile made by
midpoint displacement, the one-dimensional form of <a href="../diamond-square/index.html">Diamond-Square Terrain</a>, has
roughness $H$ and a graph of dimension $2 - H$. Averaged over four profiles
of $4{,}097$ heights, box counting measured $1.61$, $1.43$ and $1.22$ for
$H = 0.2$, $0.5$ and $0.8$, against $1.8$, $1.5$ and $1.2$. The rough
profiles come out low, because the finest boxes are close to the spacing
of the heights, where every curve looks straight.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>box_dimension(points, sizes) {
  for each eps in sizes {
    boxes <- empty set
    for (x, y) in points:
      add (floor(x/eps), floor(y/eps)) to boxes
    record (log(1/eps), log |boxes|)
  }
  return least-squares slope of the records
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can pick a set and the range of box sizes. The demo draws
the set with the boxes of the middle size it touches, plots the counts,
and fits the slope. Try including box sizes far smaller than the point
spacing, and watch the estimate drop.</p>
'''
demo_js = ESC + r'''

let bcPts = null, bcKind = null;
function bcRun() {
    const kind = document.getElementById('bck').value, a = +document.getElementById('bca').value, b = +document.getElementById('bcb').value;
    if (b <= a) { document.getElementById('bcnote').textContent = 'The smallest box must be smaller than the largest.'; return; }
    if (kind !== bcKind) {
        bcKind = kind;
        bcPts = kind === 'koch' ? kochCurve(7) : kind === 'sierpinski' ? sierpinski(200000) : kind === 'cantor' ? cantorDust(6) : kind === 'walk' ? brownianPath(300000) : kind === 'rough' ? midpointProfile(12, 0.3, 7) : kind === 'smooth' ? midpointProfile(12, 0.7, 7) : sierpinski(2000);
    }
    const base = kind === 'cantor' && document.getElementById('bc3').checked ? 3 : 2, sizes = dyadic(a, b, base), counts = boxCounts(bcPts, sizes), D = fitDimension(counts);
    const exact = { koch: Math.log(4) / Math.log(3), sierpinski: Math.log(3) / Math.log(2), cantor: 2 * Math.log(2) / Math.log(3), walk: 2, few: Math.log(3) / Math.log(2), rough: 1.7, smooth: 1.3 }[kind];
    const mid = sizes[Math.floor(sizes.length / 2)], k = Math.round(1 / mid), seen = new Set(), S = 240;
    let svg = '<svg viewBox="0 0 490 260" width="490" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    for (const [x, y] of bcPts) { const i = Math.min(k - 1, Math.floor(x * k)), j = Math.min(k - 1, Math.floor(y * k)), key = i * k + j; if (!seen.has(key)) { seen.add(key); if (k <= 256) svg += '<rect x="' + (5 + i * S / k).toFixed(2) + '" y="' + (5 + S - (j + 1) * S / k).toFixed(2) + '" width="' + (S / k).toFixed(2) + '" height="' + (S / k).toFixed(2) + '" fill="blue" fill-opacity="0.18"/>'; } }
    const step = Math.max(1, Math.floor(bcPts.length / 20000));
    for (let p = 0; p < bcPts.length; p += step) { const [x, y] = bcPts[p]; svg += '<rect x="' + (5 + x * S).toFixed(1) + '" y="' + (5 + S - y * S).toFixed(1) + '" width="0.8" height="0.8" fill="currentColor"/>'; }
    const xs = counts.map(c => Math.log(1 / c.eps)), ys = counts.map(c => Math.log(c.count)), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
    const PX = x => 280 + (x - x0) / Math.max(1e-9, x1 - x0) * 190, PY = y => 230 - (y - y0) / Math.max(1e-9, y1 - y0) * 200;
    xs.forEach((x, i) => svg += '<circle cx="' + PX(x) + '" cy="' + PY(ys[i]) + '" r="3" fill="blue"/>');
    const my = ys.reduce((s, y) => s + y, 0) / ys.length, mx = xs.reduce((s, x) => s + x, 0) / xs.length;
    svg += '<line x1="' + PX(x0) + '" y1="' + PY(my + D * (x0 - mx)) + '" x2="' + PX(x1) + '" y2="' + PY(my + D * (x1 - mx)) + '" stroke="red" stroke-dasharray="4 3"/>';
    svg += '<g transform="translate(375,252)">' + /*math 11 gray middle \log N\text{ against }\log(1/\varepsilon)*/'' + '</g></svg>';
    document.getElementById('bcfig').innerHTML = svg;
    document.getElementById('bcnote').textContent = bcPts.length.toLocaleString('en-US') + ' points; boxes of side 1/' + base ** a + ' to 1/' + (base ** b).toLocaleString('en-US') + ' (shaded: side 1/' + base ** (a + Math.floor((b - a + 1) / 2)) + ', ' + seen.size.toLocaleString('en-US') + ' boxes). Fitted dimension ' + D.toFixed(3) + '; the true value is ' + exact.toFixed(3) + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>set <select id="bck" onchange="bcRun()"><option value="koch">Koch curve</option><option value="sierpinski">Sierpiński triangle (chaos game)</option><option value="cantor">Cantor dust</option><option value="walk">random walk</option><option value="rough">terrain profile, H = 0.3</option><option value="smooth">terrain profile, H = 0.7</option><option value="few">Sierpiński, only 2,000 points</option></select></label><br/>
  <label>largest box 1/2<sup>k</sup>, k = <select id="bca" onchange="bcRun()"><option>1</option><option selected>2</option><option>3</option></select></label>
  <label>smallest box, k = <select id="bcb" onchange="bcRun()"><option>5</option><option>6</option><option>7</option><option selected>8</option><option>10</option><option>12</option></select></label>
  <label><input type="checkbox" id="bc3" onchange="bcRun()"/> powers of 3 instead (for the Cantor dust)</label>
  <div id="bcfig"></div>
  <p id="bcnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1126/science.156.3775.636">How Long Is the Coast of Britain? Statistical Self-Similarity and Fractional Dimension</a> - Mandelbrot (1967).</li>',
 '<li>Fractal Geometry: Mathematical Foundations and Applications - Falconer (1990), with box-counting dimension and its relatives.</li>',
]
page('box-counting/index.html', 'Box-Counting Dimension', body, 'cores/box-counting.js', demo_js, demo_html, 'bcRun();', further)
