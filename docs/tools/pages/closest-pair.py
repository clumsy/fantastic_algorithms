import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A radar screen shows ten thousand aircraft. Which two are closest to
each other? There are fifty million pairs, and nearly all of them are so
far apart that nobody would think of comparing them. The trick is to
make the program not think of it either.</p>
<p>The divide-and-conquer algorithm of Shamos and Hoey finds the closest
pair of points in the plane. Comparing all pairs
takes $O(n^2)$; this takes $O(n \log n)$, which is optimal for
comparison-based algorithms. It is the textbook example of a
divide-and-conquer whose combine step looks expensive but is not.
Collision detection, clustering and air-traffic monitoring ask this
question. I'm fond of it because a packing argument shows each point
needs only a handful of comparisons across the divide.</p>

<h3 id="divide">Divide</h3>
<p>Sort the points by $x$ and split them at the median into a left and a
right half. Solve each half recursively; let $d$ be the smaller of the
two answers. The closest pair overall is either one of those or a pair
with one point on each side, and such a pair is closer than $d$ only if
both points lie within $d$ of the dividing line (the shaded strip):</p>
<div id="cpfig"><img src="img/strip.svg" alt="points split by a vertical line; the best pair crosses the line inside the strip" style="display: block; width: 65%; margin: 2em auto;"/></div>
<p>In this example the best pairs on each side (blue) are beaten by a
pair straddling the line (red), which is exactly what the strip
check finds. Drag the points to move the line and the strip, click to
add a point, double-click to remove one.</p>

<h3 id="the-strip">The Strip</h3>
<p>The strip can still hold every point, so comparing all pairs in it
would be quadratic again. Sort the strip by $y$ and compare each point
only with the points above it that are less than $d$ higher. Those lie
in a $2d \times d$ rectangle, and within each half of the rectangle,
points are at least $d$ apart.</p>
<p>How many points fit into a $d \times d$ square if no two are closer
than $d$? Cut it into four small squares with sides $d/2$. Two points in
the same small square would be at most $0.71\,d$ apart, which is too
close. So each holds at most one point, and the big square at most four.
The rectangle holds at most eight, the point itself included, which
leaves at most $7$ others to check. The combine step is linear, and
$T(n) = 2T(n/2) + O(n) = O(n \log n)$.</p>
<p>Producing the $y$ order by merging the halves' orders, as in merge
sort, avoids sorting inside each call. On $200{,}000$ random points
the demo's code computed about one distance per point and took $0.19$
seconds; comparing all pairs of only $20{,}000$ of them took $0.57$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>closest(P) {                          # P sorted by x; returns P sorted by y
  if |P| <= 3 then compare all pairs; sort P by y; return
  split P at the median x into L and R
  closest(L); closest(R)               # d = best distance so far
  merge L and R by y
  strip <- points with |x - mid x| < d, in y order
  for each p in strip:
    compare p with the earlier strip points less than d below it
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can scatter random points and find the closest pair,
compared with checking every pair.</p>
'''
demo_js = ESC + r'''

function cpGrowth() {
    growthChart(document.getElementById('cpgrowth'), { sizes: [1000, 10000, 100000],
        make: n => Array.from({ length: n }, () => [Math.random(), Math.random()]),
        methods: [{ name: 'divide and conquer', run: P => closestPair(P).distance, order: n => n * Math.log2(n) },
                  { name: 'all pairs', run: P => { let b = Infinity; for (let i = 0; i < P.length; i++) for (let j = i + 1; j < P.length; j++) { const d = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]); if (d < b) b = d; } return b; }, order: n => n * n }],
        same: (a, b) => a === b });
}

const cpFigP = [[69, 208], [115, 291], [134, 60], [143, 292], [176, 144], [214, 277], [248, 296], [263, 271], [276, 243], [281, 236], [307, 132], [362, 80], [377, 258], [393, 266], [405, 94], [428, 296], [445, 95], [452, 77]];
function cpFigDraw() {
    const P = cpFigP, host = document.getElementById('cpfig'), W = 520, H = 340;
    let svg = '<svg class="fig" viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="display: block; margin: 2em auto 0.5em; max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" aria-label="points split by a vertical line, with the strip around it">', note = 'Add points: the split needs at least four.';
    const seg = (pr, col, w) => pr ? '<line x1="' + P[pr[0]][0] + '" y1="' + P[pr[0]][1] + '" x2="' + P[pr[1]][0] + '" y2="' + P[pr[1]][1] + '" stroke="' + col + '" stroke-width="' + w + '"/>' : '';
    let s = null;
    if (P.length >= 4) {
        s = closestSplit(P);
        const d = isFinite(s.d) ? s.d : 0;
        svg += '<rect x="' + (s.midX - d) + '" y="0" width="' + 2 * d + '" height="' + H + '" fill="#eef2ff"/>';
        svg += '<line x1="' + s.midX + '" y1="0" x2="' + s.midX + '" y2="' + H + '" stroke="#999999" stroke-dasharray="5,2"/>';
        svg += seg(s.left.pair, 'blue', 1.5) + seg(s.right.pair, 'blue', 1.5) + seg(s.cross, 'red', 2.5);
        if (s.cross) for (const i of s.cross) svg += '<circle cx="' + P[i][0] + '" cy="' + P[i][1] + '" r="11" fill="none" stroke="red" stroke-width="1.5"/>';
        note = 'Left best ' + s.left.distance.toFixed(1) + ', right best ' + s.right.distance.toFixed(1) + ', so d = ' + s.d.toFixed(1) + '; ' + s.strip.length + ' of ' + P.length + ' points lie in the strip. ' +
            (s.cross ? 'A pair across the line is closer: ' + s.distance.toFixed(1) + '.' : 'No pair across the line beats d.');
    }
    const strip = new Set(s ? s.strip : []);
    P.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="' + (strip.has(i) ? 'blue' : 'black') + '" stroke="black" stroke-width="1" style="cursor: grab;"/>');
    host.innerHTML = svg + '</svg><p class="player-note" style="text-align: center;">' + note + '</p>';
}
function cpFigInit() {
    cpFigDraw();
    editable(document.getElementById('cpfig'), { points: cpFigP, add: true, remove: true, onChange: cpFigDraw });
}

function cpRun() {
    const n = Math.max(2, Math.min(300000, parseInt(document.getElementById('cpn').value, 10) || 500));
    const P = Array.from({ length: n }, () => [Math.random(), Math.random()]);
    const st = { distances: 0 }, t = performance.now(), r = closestPair(P, st), ms = performance.now() - t;
    let brute = '';
    if (n <= 20000) { const t2 = performance.now(); let b = Infinity; for (let i = 0; i < n; i++) for (let j = i + 1; j < n; j++) { const d = Math.hypot(P[i][0] - P[j][0], P[i][1] - P[j][1]); if (d < b) b = d; } brute = ' All pairs: ' + (n * (n - 1) / 2).toLocaleString() + ' distances, ' + (performance.now() - t2).toFixed(1) + ' ms, same answer: ' + (b === r.distance) + '.'; }
    let svg = '';
    if (n <= 3000) {
        const S = 380, X = p => 10 + p[0] * (S - 20), Y = p => 10 + p[1] * (S - 20);
        svg = '<svg viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg">';
        P.forEach(p => svg += '<circle cx="' + X(p) + '" cy="' + Y(p) + '" r="' + (n > 500 ? 1.2 : 2.5) + '" fill="black"/>');
        const [a, b] = r.pair; svg += '<circle cx="' + X(P[a]) + '" cy="' + Y(P[a]) + '" r="8" fill="none" stroke="red" stroke-width="2"/><circle cx="' + X(P[b]) + '" cy="' + Y(P[b]) + '" r="8" fill="none" stroke="red" stroke-width="2"/></svg>';
    }
    document.getElementById('cpout').innerHTML = svg + '<p>' + n.toLocaleString() + ' points: closest distance ' + r.distance.toExponential(3) + ', ' + st.distances.toLocaleString() + ' distances computed, ' + ms.toFixed(1) + ' ms.' + brute + '</p>';
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <label>points <input type="number" id="cpn" value="500" min="2" max="300000" style="width: 7em;" /></label>
  <button onClick="cpRun()">Random points</button>
  <div id="cpout"></div>
  <p>The growth chart times both methods on random points in the unit square, at three sizes, in this browser.</p>
  <div id="cpgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/SFCS.1975.8">Closest-Point Problems</a> - Shamos and Hoey (1975), the divide-and-conquer algorithm.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/800113.803652">Divide-and-Conquer in Multidimensional Space</a> - Bentley and Shamos (1976), the extension to higher dimensions.</li>',
]
page('closest-pair/index.html', 'Closest Pair of Points', body, 'cores/closest-pair.js', demo_js, demo_html, 'cpRun(); cpFigInit(); cpGrowth();', further)
