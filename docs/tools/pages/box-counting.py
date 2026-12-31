import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How long is the coast of Britain? With a ruler of $100$ kilometres you get one number. With a ruler of one kilometre you get a much larger one, because now you go into every bay. And with a ruler of one metre it is larger still. It never settles.</p>
<p>So length is the wrong question. But how fast it grows is a fine one. That tells you how wrinkled a line is, and doctors, geologists and image programs measure it for the edges of tumours, for cracks in rock and for rivers.</p>
<p>Benoit Mandelbrot asked the question about Britain in 1967.</p>
<p>I like it because you need nothing but squared paper.</p>

<h3 id="squared-paper">Squared Paper</h3>
<p>Draw a straight line, a jagged coast and a filled square. Count how many boxes each of them touches. Then halve the boxes and count again:</p>
<table class="steps">
<thead><tr><th>side</th><th>line</th><th>coast</th><th>patch</th></tr></thead>
<tbody>
<tr><td>1/8</td><td>12</td><td>18</td><td>64</td></tr>
<tr><td>1/16</td><td>25</td><td>44</td><td>256</td></tr>
<tr><td>1/32</td><td>51</td><td>98</td><td>1,024</td></tr>
<tr><td></td><td class="result">× 2</td><td class="result">× 2.4</td><td class="result">× 4</td></tr>
</tbody>
</table>
<p>The line needs twice as many each time, and the patch four times as many. The coast is in between.</p>
<p><b>Turn that into a dimension.</b> $2$ is $2^1$, and a line has one dimension. $4$ is $2^2$, and a patch has two. $2.4$ is about $2^{1.26}$. So the coast has the dimension $1.26$. It is more than a line and less than a patch.</p>
<p>The coast in the table is the Koch curve. It is made of four pieces, each like the whole but a third as large. So with boxes a third as large you need four times as many, and the exact dimension is $\log 4 / \log 3 \approx 1.262$.</p>

<h3 id="counting-boxes">Doing It with a Program</h3>
<p>You have the shape as a list of points. Divide both numbers of a point by the side of a box and round down. That is the box where it lies. Put all boxes into a set, and the set forgets the doubles. Then count what is in it.</p>
<p><b>Do this for several sizes.</b> A single factor depends a little on where the grid happens to lie. Above it was once $2.44$ and once $2.23$. So draw all the counts on paper with powers of two on both axes. They lie nearly on a straight line, and its slope is the dimension:</p>
<img src="img/koch.svg" alt="the Koch curve covered by the 18 boxes of side 1/8 and the 98 boxes of side 1/32 that it touches, and a log-log plot of box counts for box sizes 1/4 to 1/512 with a fitted slope of 1.257" style="display: block; width: 95%; margin: 2em auto;"/>
<p>In general a shape with the dimension $D$ needs about $\varepsilon^{-D}$ boxes of the side $\varepsilon$.</p>

<h3 id="choosing-the-scales">Which Sizes?</h3>
<p><b>Not too small.</b> You have only so many points. When the boxes get smaller than the gaps between them, each point sits alone in its box. Then the count doesn't grow any more, and the slope is $0$. You are measuring your list and not the shape.</p>
<p><b>Not too large.</b> If one box covers everything, the count is $1$, and you learn nothing.</p>
<p><b>Look at the picture before you believe the number.</b> Take only the part where the points really lie on a line. If there is no such part, the shape has no dimension of this kind.</p>
<p><b>Sometimes the grid plays a trick.</b> A shape that is built in thirds doesn't like boxes that are halved. One of them measured $1.31$ and not $1.26$. With boxes in thirds it came out exactly.</p>

<h3 id="what-comes-out">What Comes Out</h3>
<table class="steps">
<thead><tr><th>shape</th><th>measured</th><th>exact</th></tr></thead>
<tbody>
<tr><td>straight line</td><td>0.97</td><td>1</td></tr>
<tr><td>Koch curve</td><td>1.26</td><td>1.262</td></tr>
<tr><td>Sierpiński triangle</td><td>1.61</td><td>1.585</td></tr>
<tr><td>random walk</td><td>1.78</td><td>2</td></tr>
<tr><td>filled square</td><td>2.00</td><td>2</td></tr>
</tbody>
</table>
<p>The coast of Britain has about $1.25$, and that of South Africa, which is quite smooth, about $1.02$.</p>
<p><b>The random walk is far off.</b> It fills the plane only after a very long time, and until then it has holes. Real data often behave like that. So say to one digit what you have measured, and not to three.</p>
<p><b>You can also use it backwards.</b> If you make mountains with <a href="../diamond-square/index.html">Diamond-Square Terrain</a>, you choose how rough they are. Then measure whether they are.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>dimension(points, sizes) {
  for each side in sizes {
    boxes <- empty set
    for (x, y) in points {
      add (x / side, y / side), rounded down, to boxes
    }
    note (log(1 / side), log(number of boxes))
  }
  return the slope of the line through the notes
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a shape and which boxes to use. Then make the smallest boxes far too small, and see how the number falls.</p>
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
    document.getElementById('bcnote').textContent = bcPts.length.toLocaleString('en-US') + ' points, boxes from 1/' + base ** a + ' to 1/' + (base ** b).toLocaleString('en-US') + '. In the picture they are 1/' + base ** (a + Math.floor((b - a + 1) / 2)) + ', and it takes ' + seen.size.toLocaleString('en-US') + ' of them. The measured dimension is ' + D.toFixed(3) + ', and the exact one is ' + exact.toFixed(3) + '.';
}
'''
demo_html = r'''
<div id="demo">
  <label>shape <select id="bck" onchange="bcRun()"><option value="koch">Koch curve</option><option value="sierpinski">Sierpiński triangle</option><option value="cantor">Cantor dust</option><option value="walk">random walk</option><option value="rough">rough mountains</option><option value="smooth">smooth mountains</option><option value="few">Sierpiński, only 2,000 points</option></select></label><br/>
  <label>largest box 1/2<sup>k</sup>, k = <select id="bca" onchange="bcRun()"><option>1</option><option selected>2</option><option>3</option></select></label>
  <label>smallest box, k = <select id="bcb" onchange="bcRun()"><option>5</option><option>6</option><option>7</option><option selected>8</option><option>10</option><option>12</option></select></label>
  <label><input type="checkbox" id="bc3" onchange="bcRun()"/> thirds and not halves (for the Cantor dust)</label>
  <div id="bcfig"></div>
  <p id="bcnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1126/science.156.3775.636">How Long Is the Coast of Britain? Statistical Self-Similarity and Fractional Dimension</a> - Mandelbrot (1967).</li>',
 '<li>Fractal Geometry: Mathematical Foundations and Applications - Falconer (1990), with box-counting dimension and its relatives.</li>',
]
page('box-counting/index.html', 'Box-Counting Dimension', body, 'cores/box-counting.js', demo_js, demo_html, 'bcRun();', further)
