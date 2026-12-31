import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You click on a map, and the program knows which country you meant. How large is that country, and how does the program know that the click was inside, when a border is nothing but a list of
corners? One loop over the corners answers either question.</p>
<p>Surveyors measured fields like this long before there were computers. Today it runs in maps, in games and in every program for drawing.</p>
<p>I like it because geometry turns into bookkeeping.</p>

<h3 id="the-shoelace-formula">A Small Triangle</h3>
<p>Take the triangle with the corners $(1, 1)$, $(4, 1)$ and $(1, 3)$. Its sides are $3$ and $2$ long, so its area is $3$. Now find that out from the corners alone.</p>
<p>Go round along the edges. At each one multiply crosswise, the first $x$ with the second $y$ and the second $x$ with the first $y$, and take the difference:</p>
<table class="steps">
<thead><tr><th>from</th><th>to</th><th>crosswise</th><th></th></tr></thead>
<tbody>
<tr><td>(1, 1)</td><td>(4, 1)</td><td>1 − 4</td><td>−3</td></tr>
<tr><td>(4, 1)</td><td>(1, 3)</td><td>12 − 1</td><td>11</td></tr>
<tr><td>(1, 3)</td><td>(1, 1)</td><td>1 − 3</td><td>−2</td></tr>
<tr><td></td><td></td><td></td><td class="result">6</td></tr>
</tbody>
</table>
<p>Half of $6$ is $3$. This works for every polygon, however many corners it has and however crooked it is, as long as its border doesn't cross itself.</p>
<p><b>Why does it work?</b> Each edge makes a triangle with the point $(0, 0)$, and the number in the last column is twice its area. If the edge runs to the left as seen from there, it counts as positive, otherwise as
negative. The $11$ is too much, because this triangle reaches down to $(0, 0)$. The $-3$ and the $-2$ take away exactly what lies outside.</p>
<p><b>In general</b> for the corners $(x_1, y_1), \ldots, (x_n, y_n)$, and with the first one again after the last,
$$ A = \frac{1}{2} \sum_{i=1}^{n} (x_i\, y_{i+1} - x_{i+1}\, y_i). $$
If you write the corners below each other, the products cross like the laces of a shoe. So it is called the shoelace formula.</p>
<p><b>The sign tells you the direction.</b> If you list the corners clockwise, the result is negative. Many programs use that to find out which side is inside.</p>

<h3 id="alternative-intuition">Alternative Intuition</h3>
<p>Surveyors stretch a straight line past a field and measure how far each corner is from it. Between two corners lies a strip that reaches from the line to the edge. Add up the strips below the far edges, take away the
strips below the near ones, and the field is left:</p>
<img src="img/trapezoids.svg" alt="the example hexagon twice: on the left the trapezoids under its top edges, total 54.5, in blue; on the right the trapezoids under its bottom edges, total 17.5, in red; 54.5 minus 17.5 = 37 is the area" style="display: block; width: 90%; margin: 2em auto;"/>
<p>If you multiply out the area of each strip and add them all up, most of it cancels. The shoelace formula is left.</p>

<h3 id="inside-or-outside">Inside or Outside?</h3>
<p>Stand in a field and walk straight ahead, counting the fences you climb. Far away you are certainly outside, and every fence takes you from inside to outside or back. An odd number of fences means that you started
inside.</p>
<p>A program does the same. It sends a ray from the point to the right and counts the edges that it meets.</p>
<p><b>The ray may hit a corner.</b> There two edges meet, and you might count twice. So count an edge only if one of its ends is above the ray and the other is not. If the border really crosses there, exactly one of the two
counts. If it only touches the ray, none or both do, and the answer stays right.</p>
<p><b>And on the border?</b> Then nobody can say whether it is inside. Decide what you want, and check it separately.</p>
<p><b>If you ask often,</b> looking at every corner each time is slow. First check whether the point is inside the smallest box around the polygon. Most clicks are already out then. If the polygon has no dents,
<a href="../point-in-convex-polygon/index.html">Point in a Convex Polygon in O(log n)</a> is faster.</p>

<h3 id="picks-theorem">Counting Dots</h3>
<p>If all the corners lie on squared paper, there is a third way. Count the dots inside and the dots on the border. Take the first number, add half of the second and take away one:
$$ A = I + \frac{B}{2} - 1. $$
The small triangle has one dot inside, $(2, 2)$. On its border there are $6$. So its area is $1 + 3 - 1 = 3$. This is Pick's theorem.</p>
<p><b>You can also turn it round.</b> You know the area, and the dots on an edge you can count with a greatest common divisor. Then you know how many dots are inside without looking at a single one:</p>
<div id="pgfig"><img src="img/lattice.svg" alt="a lattice hexagon with 34 interior points and 8 boundary points, area 37"/></div>
<p>Step through the sum. A blue triangle is added and a red one is taken away. Drag the corners, click to add one, and double-click to remove one.</p>

<h3 id="picks-theorem-by-angles">Why the Dots Know the Area</h3>
<p>Let every dot stand for the part of a full turn that the polygon fills around it. A dot inside counts $1$. A dot in the middle of an edge counts $\frac{1}{2}$. At a corner it is the angle divided by $360$ degrees. If you glue two
polygons together, these numbers add up, just like areas:</p>
<img src="img/angles.svg" alt="the lattice hexagon with each lattice point's share of a full turn drawn as a wedge: 34 interior points with full circles in blue, 2 points on edges with half circles in orange, and the 6 corners with their angles in red, adding up to 4 times 180 degrees; 34 + 2/2 + 4/2 = 37, the area" style="display: block; width: 85%; margin: 2em auto;"/>
<p>Now cut the polygon into the smallest triangles that there are, without any other dots. Each has the area $\frac{1}{2}$. Its three angles are half a turn together, so its dots count $\frac{1}{2}$ too. So the sum of all the dots is the
area. The $-1$ comes from the corners, whose angles are always one full turn less than if they lay on straight edges.</p>

<h3 id="in-three-dimensions">In Three Dimensions</h3>
<p>The volume of a body works in the same way. Cut its surface into triangles, join each to the point $(0, 0, 0)$, and add up the small pyramids, with a minus for those that lie outside. This is how a program for 3D
printing knows how much material it needs.</p>
<p>For a box of $2$ by $3$ by $4$ in the corner of the room, the three faces that touch the corner give nothing. Each of the three others is the base of a pyramid with the volume $8$. Together that is $24$.</p>
<p>Counting dots doesn't work here. There are thin bodies with dots only at their four corners, and their volume can be anything.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>area(corners) {
  sum <- 0
  for each edge from a to b {
    sum <- sum + a.x * b.y - b.x * a.y
  }
  return sum / 2       # negative: clockwise
}

inside(corners, p) {
  odd <- false
  for each edge from a to b {
    if p is on it: return "on the border"
    if one of a, b is above p and the other is not
       and the edge meets the ray to the right of p {
      odd <- not odd
    }
  }
  return odd
}

# all corners on squared paper
dots_inside(corners) {
  B <- 0
  for each edge from a to b {
    B <- B + gcd(|b.x - a.x|, |b.y - a.y|)
  }
  return |area| - B / 2 + 1
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click on dots to draw a polygon of your own. Dots inside are blue, and dots on the border are red. What happens to the numbers if the
border crosses itself?</p>
'''
demo_js = ESC + r'''

const PG_CODE = ['A <- 0', 'for each side from a to b: A <- A + (a.x * b.y - b.x * a.y) / 2', 'dots inside: |A| - B/2 + 1'];
const pgFigV = [[1, 2], [8, 3], [9, 7], [5, 6], [3, 9], [0, 6]];
let pgPlayer = null;
function pgFigDraw(f) {
    const V = pgFigV, N = 10, S = 34, X = x => 30 + x * S, Y = y => 360 - y * S, W = 390, H = 380;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" aria-label="a lattice polygon and the shoelace sum">';
    for (let x = 0; x <= N; x++) for (let y = 0; y <= N; y++) {
        const r = f.line === 2 && V.length >= 3 ? pointInPolygon(V, [x, y]) : -1;
        svg += '<circle cx="' + X(x) + '" cy="' + Y(y) + '" r="' + (r === -1 ? 1.5 : 3.5) + '" fill="' + (r === 1 ? 'blue' : r === 0 ? 'red' : '#cccccc') + '"/>';
    }
    if (f.edge >= 0) {
        const a = V[f.edge], b = V[(f.edge + 1) % V.length];
        svg += '<polygon points="' + X(0) + ',' + Y(0) + ' ' + X(a[0]) + ',' + Y(a[1]) + ' ' + X(b[0]) + ',' + Y(b[1]) + '" fill="' + (f.term >= 0 ? '#dde6ff' : '#ffe2d9') + '" stroke="' + (f.term >= 0 ? 'blue' : 'red') + '" stroke-width="1"/>';
    }
    if (V.length >= 3) svg += '<polygon points="' + V.map(([x, y]) => X(x) + ',' + Y(y)).join(' ') + '" fill="none" stroke="black" stroke-width="1.5"/>';
    if (f.edge >= 0) { const a = V[f.edge], b = V[(f.edge + 1) % V.length]; svg += '<line x1="' + X(a[0]) + '" y1="' + Y(a[1]) + '" x2="' + X(b[0]) + '" y2="' + Y(b[1]) + '" stroke="darkorange" stroke-width="4"/>'; }
    V.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + X(x) + '" cy="' + Y(y) + '" r="7" fill="white" stroke="black" stroke-width="1.5" style="cursor: grab;"/>');
    return svg + '</svg>';
}
function pgFigInit() {
    pgPlayer = new Player(document.getElementById('pgfig'), { code: PG_CODE, frames: [], draw: pgFigDraw });
    const clamp = v => Math.max(0, Math.min(10, v));
    const refresh = () => { const fr = shoelaceSteps(pgFigV), at = pgPlayer.i; pgPlayer.load(fr); pgPlayer.go(at > 0 ? fr.length - 1 : 0); };
    editable(pgPlayer.view, { points: pgFigV, add: true, remove: true, snap: 1, toData: ([x, y]) => [clamp((x - 30) / 34), clamp((360 - y) / 34)], onChange: refresh });
    pgPlayer.load(shoelaceSteps(pgFigV));
}

let pgV = [[2, 2], [12, 3], [13, 9], [7, 7], [4, 11], [1, 7]];
function pgDraw() {
    const N = 16, S = 24, W = (N + 1) * S;
    let svg = '<svg id="pgsvg" viewBox="0 0 ' + W + ' ' + W + '" width="' + W + '" style="max-width: 100%; border: 1px solid #ccc; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg">';
    const X = x => S / 2 + x * S, Y = y => W - S / 2 - y * S;
    if (pgV.length >= 3) svg += '<polygon points="' + pgV.map(([x, y]) => X(x) + ',' + Y(y)).join(' ') + '" fill="#eef2ff" stroke="black" stroke-width="1.5"/>';
    else if (pgV.length === 2) svg += '<line x1="' + X(pgV[0][0]) + '" y1="' + Y(pgV[0][1]) + '" x2="' + X(pgV[1][0]) + '" y2="' + Y(pgV[1][1]) + '" stroke="black"/>';
    let I = 0, B = 0;
    for (let x = 0; x <= N; x++) for (let y = 0; y <= N; y++) {
        const r = pgV.length >= 3 ? pointInPolygon(pgV, [x, y]) : -1;
        if (r === 1) I++; if (r === 0) B++;
        svg += '<circle cx="' + X(x) + '" cy="' + Y(y) + '" r="' + (r === -1 ? 1.5 : 3) + '" fill="' + (r === 1 ? 'blue' : r === 0 ? 'red' : '#bbb') + '"/>';
    }
    let info = 'Click on the dots.';
    if (pgV.length >= 3) {
        const a = signedArea(pgV), L = latticeCounts(pgV);
        info = 'The formula gives ' + a + (a < 0 ? ', so you went clockwise' : '') + '. There are ' + I + ' dots inside and ' + B + ' on the border. From the area there should be ' + L.interior + ' and ' + L.boundary + (I === L.interior && B === L.boundary ? '.' : '. They differ, because the border crosses itself.');
    }
    document.getElementById('pgout').innerHTML = svg + '</svg><p>' + info + '</p>';
    document.getElementById('pgsvg').addEventListener('click', ev => {
        const r = ev.currentTarget.getBoundingClientRect(), sx = (ev.clientX - r.left) / r.width * W, sy = (ev.clientY - r.top) / r.height * W;
        pgV.push([Math.round((sx - S / 2) / S), Math.round((W - S / 2 - sy) / S)]); pgDraw();
    });
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="pgV = []; pgDraw()">Clear</button>
  <button onClick="pgV.pop(); pgDraw()">Undo</button>
  <div id="pgout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Shoelace_formula">Shoelace formula</a> - Wikipedia.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Pick%27s_theorem">Pick\'s theorem</a> - Wikipedia, with proofs.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Point_in_polygon">Point in polygon</a> - Wikipedia, comparing the crossing number with the winding number.</li>',
]
page('polygon-area/index.html', 'Polygon Area and Point in Polygon', body, 'cores/polygon-area.js', demo_js, demo_html, 'pgDraw(); pgFigInit();', further)
