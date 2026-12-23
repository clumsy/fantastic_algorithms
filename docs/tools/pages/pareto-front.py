import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are choosing a laptop by speed and battery life. One of them is
slower than another and also runs out sooner. You can strike it off
without knowing which of the two matters more to you. What is left when
you have struck off all you can?</p>
<p>The Pareto front: the points that no other point beats in every
coordinate at once. Databases call it the <em>skyline</em> query,
and geometers the <em>maxima</em> of a point set. Comparing every pair
takes $O(n^2)$; a sort and one sweep take $O(n \log n)$ in two and three
dimensions. I'm fond of it because the front is usually tiny: of a
million random points in the plane, only about $14$ survive.</p>

<h3 id="dominance">Dominance</h3>
<p>Point $p$ <em>dominates</em> $q$ if it is at least as good in every
coordinate and strictly better in one; here larger is better. The front
is the set of points nobody dominates. In two dimensions it is a
staircase: going right, every point on it is faster and has a shorter
battery life than the one before:</p>
<img src="img/front.svg" alt="twenty laptops plotted by speed and battery life; four on a red staircase form the Pareto front, and one of them dominates a shaded rectangle below and to its left" style="display: block; width: 55%; margin: 2em auto;"/>

<h3 id="one-sweep">One Sweep</h3>
<p>Sort the points by decreasing $x$. Every point that comes before $p$
in this order is at least as far right, so it dominates $p$ exactly when
its $y$ is also at least $p$'s (ties aside). Keeping the best $y$ seen so
far answers that in $O(1)$, and $p$ is on the front when its $y$ beats
it. Sorting dominates: $O(n \log n)$, and $O(n)$ for points that come
already sorted.</p>
<p>Say the laptops, sorted by speed, are $(9, 2), (7, 5), (6, 4)$ and
$(3, 8)$. The best battery life so far goes from $2$ to $5$. The third
laptop has only $4$, so it is out. The last has $8$ and is in. Three of
the four are on the front.</p>
<p>In three dimensions the sweep keeps, instead of one best $y$, the
two-dimensional front of the $(y, z)$ values seen so far: a staircase
with $y$ increasing and $z$ decreasing. A new point is dominated if some
step has $y' \ge y$ and $z' \ge z$, and the first step with $y' \ge y$
has the largest such $z'$, so one binary search decides. A surviving
point then removes the steps it covers. With a balanced search tree for
the staircase this is $O(n \log n)$; the demo's code keeps it in an
array, whose insertions can cost $O(n)$ but stay cheap because the
staircase is a front too, and small. Kung, Luccio and Preparata gave the
$O(n \log n)$ bound in 1975, and for $d \ge 4$ their divide and conquer
takes $O(n \log^{d - 2} n)$.</p>

<h3 id="how-big-is-the-front">How Big Is the Front</h3>
<p>For $n$ points with independent random coordinates, the expected size
of the front is the harmonic number $H_n \approx \ln n + 0.58$ in two
dimensions and $\sum_{i \le n} H_i / i \approx (\ln n)^2 / 2$ in three.</p>
<p>In two dimensions that is easy to see. Take the points from right to
left. The $i$-th is on the front when its $y$ is the best of the first
$i$. Each of those is equally likely to be the best, so the chance is
$1/i$, and $1 + \frac12 + \frac13 + \cdots$ grows very slowly.</p>
<p>Over $20$ runs of $100{,}000$ points, the demo's code averaged $11.5$
points in 2D against $H_n = 12.1$, and $75.3$ in 3D against an expected
$73.9$. Fronts grow with the dimension, though: with many criteria,
almost every point is best at something, which is why multi-objective
optimisers keep only a sample of the front.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>front_2d(P) {
  sort P by decreasing x, then decreasing y
  best <- -infinity; F <- []
  for p in P: if p.y > best then { append p to F; best <- p.y }
  return F
}

front_3d(P) {
  sort P by decreasing x
  S <- empty staircase of (y, z), y increasing, z decreasing
  for p in P {
    s <- the first step of S with s.y >= p.y
    if s exists and s.z >= p.z then continue         # dominated
    append p to the front
    remove the steps with y <= p.y and z <= p.z; insert (p.y, p.z)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the points, click to add one, or double-click to remove one. The
front is red, and the region dominated by the middle point of the front
is shaded.</p>
'''
demo_js = ESC + r'''

let pfP = [];
function pfRandom(n) {                              // in place: the drag handler holds this array
    pfP.length = 0;
    for (let i = 0; i < n; i++) {                   // in a quarter disk, so the front curves and holds more points
        const r = 300 * Math.sqrt(Math.random()), a = Math.random() * Math.PI / 2;
        pfP.push([Math.round(20 + r * Math.cos(a) * 1.2), Math.round(320 - r * Math.sin(a))]);
    }
    pfDraw();
}
function pfDraw() {
    const W = 400, H = 340, data = pfP.map(([x, y]) => [x, H - y]);     // SVG y points down; larger is better upwards
    const front = new Set(pareto2d(data)), F = [...front].sort((a, b) => pfP[a][0] - pfP[b][0]);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%; cursor: crosshair; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg" aria-label="points and their Pareto front">';
    if (F.length) { const m = F[F.length >> 1]; svg += '<rect x="0" y="' + pfP[m][1] + '" width="' + pfP[m][0] + '" height="' + (H - pfP[m][1]) + '" fill="#eef2ff"/>'; }
    if (F.length) {
        let d = 'M0,' + pfP[F[0]][1];
        F.forEach((i, k) => { d += ' L' + pfP[i][0] + ',' + pfP[i][1] + ' L' + pfP[i][0] + ',' + (k + 1 < F.length ? pfP[F[k + 1]][1] : H); });
        svg += '<path d="' + d + '" fill="none" stroke="red" stroke-dasharray="5,3" stroke-width="1.5"/>';
    }
    pfP.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="' + (front.has(i) ? 'red' : 'white') + '" stroke="' + (front.has(i) ? 'red' : 'black') + '" stroke-width="1.5" style="cursor: grab;"/>');
    const host = document.getElementById('pffig');
    host.innerHTML = svg + '</svg>';
    document.getElementById('pfnote').textContent = front.size + ' of ' + pfP.length + ' points on the front (red); larger x and larger y are better.';
}
function pfRun3d() {
    const n = 100000, P = Array.from({ length: n }, () => [Math.random(), Math.random(), Math.random()]);
    let t = performance.now(); const f3 = pareto3d(P).length; const ms3 = performance.now() - t;
    t = performance.now(); const f2 = pareto2d(P.map(p => [p[0], p[1]])).length; const ms2 = performance.now() - t;
    let H = 0, E3 = 0; for (let i = 1; i <= n; i++) { H += 1 / i; E3 += H / i; }
    document.getElementById('pf3d').textContent = n.toLocaleString() + ' random points: ' + f2 + ' on the 2D front (expected ' + H.toFixed(1) + '), ' + ms2.toFixed(0) + ' ms; ' + f3 + ' on the 3D front (expected ' + E3.toFixed(1) + '), ' + ms3.toFixed(0) + ' ms.';
}
function pfGrowth() {
    growthChart(document.getElementById('pfgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Array.from({ length: n }, () => { const a = Math.random(), b = Math.random() * (1 - a); return [a, b, 1 - a - b]; }),
        methods: [{ name: 'sweep', run: P => pareto3d(P).length, order: n => n * Math.log2(n) },
                  { name: 'compare every pair', run: P => paretoBrute(P).length, order: n => n * n }],
        same: (a, b) => a === b });
}
function pfInit() {
    pfRandom(24);
    editable(document.getElementById('pffig'), { points: pfP, add: true, remove: true, onChange: () => pfDraw() });
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="pfRandom(24)">Random points</button>
  <button onClick="pfRun3d()">100,000 random points in 3D</button>
  <div id="pffig"></div>
  <p id="pfnote"></p>
  <p id="pf3d"></p>
  <p>The growth chart finds the 3D front of $n$ points on the plane $x + y + z = 1$, where every point is on the front, by the sweep and by comparing every pair. On random points the pairwise check would look better than this: it stops at the first point that dominates, and most points are dominated early.</p>
  <div id="pfgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/321906.321910">On Finding the Maxima of a Set of Vectors</a> - Kung, Luccio and Preparata (1975), the sweeps and the divide and conquer.</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/ICDE.2001.914855">The Skyline Operator</a> - Börzsönyi, Kossmann and Stocker (2001), the same question as a database query.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - another sorted sweep that keeps only the outermost points.</li>',
]
page('pareto-front/index.html', 'Pareto Fronts', body, 'cores/pareto-front.js', demo_js, demo_html, 'pfInit(); pfGrowth();', further)
