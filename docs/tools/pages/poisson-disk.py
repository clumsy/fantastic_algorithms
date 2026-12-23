import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Scatter a hundred trees over a meadow at random, and some will stand
on top of each other while whole corners stay bare. A real forest doesn't
look like that. The trees keep their distance, and yet nobody planted
them in rows.</p>
<p>Poisson disk sampling gives such points: random, but no two closer
than a distance $r$, and packed until there is almost no room for
another. Bridson's algorithm finds them quickly. Points drawn
independently and uniformly clump together and leave holes; Poisson
disk points look random but evenly spread, like cells in a
retina. Graphics uses them to place objects, to choose
pixel samples for antialiasing and to make stippled drawings, and games
use them to scatter rocks and plants. Throwing random darts and keeping
those far enough from all accepted ones gets the same result but slows
down badly as the region fills. Bridson's algorithm, from a one-page
SIGGRAPH sketch in 2007, takes $O(n)$ time for $n$ points, in any
dimension. I like it because it grows the sample outward from points
already placed, so it only ever looks where there might still be
room.</p>

<h3 id="clumps-and-holes">Clumps and Holes</h3>
<p>Uniform random points are independent: where one lands says nothing
about the next, so some land almost on top of each other and some
regions stay empty by chance. The Poisson disk condition, every pair at
least $r$ apart, removes the clumps. Asking for a <em>maximal</em> set, one
where no further point fits, removes the holes: every spot in the region
is then within $r$ of some point. The result has a spectrum without low
frequencies, which is why it looks pleasant to the eye and works well as
a sampling pattern: there is no regular grid to cause aliasing, and no
large gap to miss detail.</p>
<img src="img/compare.svg" alt="two squares with 104 points each: on the left uniform random points with clumps and empty patches, on the right evenly spread Poisson disk points with one point's ring between r and 2r drawn dashed" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="growing-from-active-points">Growing from Active Points</h3>
<p>Start with one random point and mark it <em>active</em>. Repeatedly
pick a random active point and try up to $k$ candidates (Bridson uses
$k = 30$) uniformly in the ring between $r$ and $2r$ around it. A
candidate that is at least $r$ from every existing point joins the
sample and becomes active. If all $k$ fail, the area around the point is
probably full, and it is retired. The sample is complete when no active
point remains. New points are never closer than $r$ to anything, and they
appear next to existing ones, so the sample grows like a crystal from
its seed.</p>
<p>Checking a candidate against every point would cost $O(n)$. Instead
lay a grid of square cells $r / \sqrt{2}$ wide over the region. A cell's
diagonal is then $r$, so it holds at most one point, and any point
within $r$ of a candidate lies in the $5 \times 5$ block of cells around
it: two cells to either side are $1.41\,r$ wide, so everything beyond them
is too far away to matter. A check costs $O(1)$. Each point is added once and retired once,
after at most $k$ failed candidates, so the whole sample takes $O(kn)$.
The grid needs $O(A / r^2)$ cells for area $A$, which is $O(n)$ since a
maximal sample has about one point per $r^2$ of area. In $d$ dimensions
the cells are $r / \sqrt{d}$ wide and the work per check grows with $d$,
but the method is the same.</p>
<p>"Almost no room" is a probabilistic promise: a point is retired after
$k$ misses, and a small sliver near it may still have fit a point. In
the tests here, at most $1.8\%$ of the area was left with room for
another point. Dart throwing until $20{,}000$ consecutive misses packs
slightly more densely ($767$ points against $707$ in a $100 \times 100$
square with $r = 3$), at far greater cost.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>poisson_disk(w, h, r, k = 30) {
  grid <- cells of side r / sqrt(2), all empty
  add a uniformly random point; active <- [it]
  while active is not empty {
    p <- a random active point
    repeat up to k times {
      q <- uniform in the ring r <= |q - p| <= 2 * r
      if q is inside and no point in the 5 x 5 cells around q is within r {
        add q to the sample, the grid and active; stop trying
      }
    }
    if no candidate was added: remove p from active
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through Bridson's algorithm. Active points are red, retired
points black, and each step shows the ring around the point being
grown. The growth chart compares it with dart throwing (keep a random
point if it is at least $r$ from all accepted points, stop after $3000$
consecutive misses) on regions sized for $n$ points.</p>
'''
demo_js = ESC + r'''

const PD_CODE = ['pick a random active point', 'try up to k points in the ring [r, 2r]', 'one fits: add it and make it active', 'all k failed: retire the point', 'no active points left: done'];
let pdPlayer = null, pdW = 440, pdH = 260, pdR = 24;
function pdDraw(f) {
    let svg = '<svg viewBox="0 0 ' + (pdW + 20) + ' ' + (pdH + 20) + '" width="' + (pdW + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the sample so far">';
    svg += '<rect x="10" y="10" width="' + pdW + '" height="' + pdH + '" fill="none" stroke="#999999"/>';
    if (f.ring) { const [x, y] = f.pts[f.ring]; svg += '<circle cx="' + (10 + x) + '" cy="' + (10 + y) + '" r="' + pdR + '" fill="none" stroke="blue" stroke-dasharray="4,3"/><circle cx="' + (10 + x) + '" cy="' + (10 + y) + '" r="' + 2 * pdR + '" fill="none" stroke="blue" stroke-dasharray="4,3"/>'; }
    for (let i = 0; i < f.n; i++) { const [x, y] = f.pts[i]; svg += '<circle cx="' + (10 + x).toFixed(1) + '" cy="' + (10 + y).toFixed(1) + '" r="' + (i === f.last ? 5 : 3.5) + '" fill="' + (f.active.has(i) ? 'red' : 'black') + '"/>'; }
    return svg + '</svg>';
}
function pdRun() {
    pdR = +document.getElementById('pdr').value;
    const frames = [], active = new Set([0]);
    const steps = [];
    const res = poissonDisk(pdW, pdH, pdR, 30, Math.random, s => steps.push(s));
    const pts = res.points;
    let n = 1;
    frames.push({ line: 0, pts, n, active: new Set(active), ring: null, last: 0, note: 'one random point to start, active' });
    steps.forEach(s => {
        if (s.kind === 'add') { n++; active.add(s.point); frames.push({ line: 2, pts, n, active: new Set(active), ring: s.from, last: s.point, note: 'point ' + s.point + ' fits in the ring around point ' + s.from + '; ' + active.size + ' active' }); }
        else { active.delete(s.point); frames.push({ line: 3, pts, n, active: new Set(active), ring: s.point, last: -1, note: '30 tries around point ' + s.point + ' failed: retired; ' + active.size + ' active' }); }
    });
    let closest = Infinity;
    for (let i = 0; i < pts.length; i++) for (let j = i + 1; j < pts.length; j++) closest = Math.min(closest, Math.hypot(pts[i][0] - pts[j][0], pts[i][1] - pts[j][1]));
    frames.push({ line: 4, pts, n, active: new Set(), ring: null, last: -1, note: pts.length + ' points after ' + res.tries + ' candidate tries; the closest pair is ' + closest.toFixed(1) + ' apart, r = ' + pdR });
    if (!pdPlayer) pdPlayer = new Player(document.getElementById('pdplayer'), { code: PD_CODE, frames: [], draw: pdDraw });
    pdPlayer.load(frames);
    pdPlayer.go(1e9);
}
function pdGrowth() {
    // a square with room for about n points at r = 1 (a maximal sample has about 0.63 points per r^2)
    growthChart(document.getElementById('pdgrowth'), { sizes: [500, 2000, 8000],
        make: n => Math.sqrt(n / 0.63),
        methods: [{ name: 'Bridson', run: s => poissonDisk(s, s, 1).points.length, order: n => n },
                  { name: 'dart throwing', run: s => dartThrowing(s, s, 1).points.length, order: n => n * n }] });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../growth.js"></script>
<div id="demo">
  <label>r <select id="pdr" onchange="pdRun()"><option>16</option><option selected>24</option><option>36</option></select></label>
  <button onClick="pdRun()">New sample</button>
  <div id="pdplayer"></div>
  <div id="pdgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/1278780.1278807">Fast Poisson Disk Sampling in Arbitrary Dimensions</a> - Bridson (2007), the one-page sketch.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/7529.8927">Stochastic Sampling in Computer Graphics</a> - Cook (1986), on why such patterns avoid aliasing.</li>',
 '<li><a href="../welzl/index.html">Welzl\'s Smallest Enclosing Circle</a> - another randomised algorithm on points in the plane.</li>',
]
page('poisson-disk/index.html', 'Poisson Disk Sampling', body, 'cores/poisson-disk.js', demo_js, demo_html, 'pdRun(); pdGrowth();', further)
