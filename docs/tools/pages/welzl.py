import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Where do you put a radio mast so that it reaches every house in the
village with the shortest possible range? Only two or three houses
matter, the ones at the very edge. The trouble is finding out which.</p>
<p>The answer is the centre of the smallest circle enclosing all the
points. Welzl's algorithm finds it in expected linear time. Games use
the same circle as a bounding disk for collision tests. Trying every pair and triple of points would take $O(n^4)$ time.
Welzl's method is about ten lines once the points are shuffled. I'm
fond of it because randomness turns an obvious but slow incremental
method into a fast one, with an analysis that fits in a paragraph.</p>

<h3 id="two-or-three-points">Two or Three Points</h3>
<p>The smallest enclosing circle is unique, and it is determined by at
most three of the points on its boundary: either two points at the ends
of a diameter, or three points around it. All other points are inside
and could be moved a little without changing anything:</p>
<div id="wzfig"><img src="img/circle.svg" alt="eleven points inside their smallest enclosing circle, which passes through two of them" style="display: block; width: 40%; margin: 2em auto;"/></div>
<p>The player runs the three loops of the pseudocode below on these
points in their numbered order, skipping the shuffle. The points fixed
on the boundary are blue and the point being tested is ringed in orange.
Drag the points, click to add one, double-click to remove one.</p>

<h3 id="adding-points">Adding Points</h3>
<p>Add the points one at a time, keeping the smallest circle of the
points so far. A new point inside the circle changes nothing. A new
point outside it must lie <em>on</em> the boundary of the new smallest
circle. Otherwise the new circle would contain the new point strictly
inside, and could be shrunk towards the old one.</p>
<img src="img/step.svg" alt="a new point outside the old circle; the new circle passes through it" style="display: block; width: 40%; margin: 2em auto;"/>
<p>So rebuild the circle of the earlier points with the new one fixed
on the boundary. That is the same problem with one constraint, solved
the same way: add the earlier points one at a time, and when one falls
outside, it too must be on the boundary. With two fixed points, a third
outside point fixes the circle completely. That gives three nested
loops.</p>

<h3 id="why-random-order">Why Random Order</h3>
<p>The nested loops look cubic, and for a bad order they are.</p>
<p>Take the hundredth point. At most three of the first hundred pin
their circle, and in a random order each of the hundred is equally
likely to be the one that came last. So a rebuild happens at most $3$
times in $100$. It goes over the hundred points again, which makes about
three looks on average. For the thousandth point it's $3$ times in
$1000$ and a thousand points: three again.</p>
<p>In general, in a random order the $i$-th point falls outside the circle of the points
before it only if it is one of the at most three points that define the
circle of the first $i$ points. Every one of those $i$ points is equally
likely to have come last, so this happens with probability at most
$3/i$. The expensive rebuild then costs $O(i)$, so the expected cost of
step $i$ is $O(1)$, and the same argument applies inside the inner
loops. The total is $O(n)$ expected, whatever the input.</p>
<p>For $100{,}000$ random points in a disk, the demo's code made
between about $9$ and $16$ in-circle tests per point across runs.
Seidel's algorithm for linear programming in a fixed number of
dimensions rests on the same argument, often called backwards analysis,
and also runs in expected linear time.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>enclosing_circle(P) {
  shuffle P
  let c = circle of radius 0 at P[0]
  for i in 1 .. n-1: if P[i] outside c {
    c <- circle at P[i] of radius 0
    for j in 0 .. i-1: if P[j] outside c {
      c <- circle with diameter P[i], P[j]
      for k in 0 .. j-1: if P[k] outside c {
        c <- circle through P[i], P[j], P[k]
      }
    }
  }
  return c
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click to add points, or draw random ones. The points on the circle
are shown in blue.</p>
'''
demo_js = ESC + r'''

const WZ_CODE = ['c <- circle of radius 0 at P[0]', 'for i in 1 .. n-1: if P[i] outside c {', '  c <- circle at P[i] of radius 0', '  for j in 0 .. i-1: if P[j] outside c {', '    c <- circle with diameter P[i], P[j]', '    for k in 0 .. j-1: if P[k] outside c {', '      c <- circle through P[i], P[j], P[k]', 'return c'];
const wzFigP = [[141, 141], [227, 155], [151, 136], [93, 148], [174, 104], [76, 181], [76, 102], [185, 221], [238, 77], [178, 132], [88, 226]];
let wzPlayer = null;
function wzFigDraw(f) {
    const P = wzFigP, fixed = new Set(f.fixed);
    let svg = '<svg viewBox="0 0 300 300" width="300" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="points and their enclosing circle">';
    if (f.c) svg += '<circle cx="' + f.c.x + '" cy="' + f.c.y + '" r="' + Math.max(f.c.r, 0.5) + '" fill="none" stroke="blue" stroke-width="1.5"/>';
    P.forEach(([x, y], i) => {
        if (i === f.test) svg += '<circle cx="' + x + '" cy="' + y + '" r="11" fill="none" stroke="darkorange" stroke-width="2.5"/>';
        svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="' + (fixed.has(i) ? 'blue' : 'white') + '" stroke="black" stroke-width="1.2" style="cursor: grab;"/>';
        svg += '<text x="' + (x + 8) + '" y="' + (y - 7) + '" font-size="12" fill="gray" pointer-events="none">' + (i + 1) + '</text>';
    });
    return svg + '</svg>';
}
function wzFigInit() {
    wzPlayer = new Player(document.getElementById('wzfig'), { code: WZ_CODE, frames: [], draw: wzFigDraw });
    const refresh = () => { const fr = welzlSteps(wzFigP), at = wzPlayer.i; wzPlayer.load(fr); wzPlayer.go(at > 0 ? fr.length - 1 : 0); };
    editable(wzPlayer.view, { points: wzFigP, add: true, remove: true, onChange: refresh });
    wzPlayer.load(welzlSteps(wzFigP));
    wzPlayer.go(wzPlayer.frames().length - 1);
}

let wzPoints = [];
function wzRender(msg) {
    const st = { tests: 0 }, c = enclosingCircle(wzPoints, st), S = 400;
    let svg = '<svg id="wzsvg" viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" xmlns="http://www.w3.org/2000/svg" style="border: 1px solid #ccc; cursor: crosshair; max-width: 100%;">';
    if (c) svg += '<circle cx="' + c.x * S + '" cy="' + c.y * S + '" r="' + Math.max(c.r * S, 0.5) + '" fill="none" stroke="blue" stroke-width="1.5"/>';
    const big = wzPoints.length > 2000;
    for (const p of wzPoints) {
        const on = c && Math.abs(Math.hypot(p[0] - c.x, p[1] - c.y) - c.r) < 1e-9 * (1 + c.r);
        svg += '<circle cx="' + p[0] * S + '" cy="' + p[1] * S + '" r="' + (on ? 4 : big ? 1 : 3) + '" fill="' + (on ? 'blue' : 'black') + '"/>';
    }
    svg += '</svg>';
    document.getElementById('wzout').innerHTML = svg + '<p>' + escapeHtml(msg) + ' ' + wzPoints.length.toLocaleString() + ' points' +
        (c ? '; radius ' + (c.r * S).toFixed(1) + ' px; ' + st.tests.toLocaleString() + ' in-circle tests (' + (st.tests / wzPoints.length).toFixed(1) + ' per point).' : '.') + '</p>';
    document.getElementById('wzsvg').addEventListener('click', ev => {
        const r = ev.currentTarget.getBoundingClientRect();
        wzPoints.push([(ev.clientX - r.left) / r.width, (ev.clientY - r.top) / r.height]);
        wzRender('Added a point.');
    });
}
function wzRandom(n) {
    wzPoints = Array.from({ length: n }, () => { const a = Math.random() * 2 * Math.PI, q = 0.42 * Math.sqrt(Math.random()); return [0.5 + q * Math.cos(a), 0.5 + q * Math.sin(a) * 0.7]; });
    wzRender('Random points in an ellipse.');
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="wzRandom(12)">12 random points</button>
  <button onClick="wzRandom(50000)">50,000 random points</button>
  <button onClick="wzPoints = []; wzRender('Cleared.')">Clear</button>
  <div id="wzout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BFb0038202">Smallest Enclosing Disks (Balls and Ellipsoids)</a> - Welzl (1991), the original paper.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Smallest-circle_problem">Smallest-circle problem</a> - Wikipedia, with Megiddo\'s deterministic linear-time algorithm.</li>',
]
page('welzl/index.html', "Welzl's Smallest Enclosing Circle", body, 'cores/welzl.js', demo_js, demo_html, 'wzRandom(12); wzFigInit();', further)
