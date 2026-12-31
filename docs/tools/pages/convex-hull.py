import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Hammer some nails into a board and snap a rubber band around them. It comes to rest on the outermost nails and ignores the rest.</p>
<p>A computer has no rubber band. It only has a list of numbers, two for each nail. How does it find out which ones are on the outside?</p>
<p>It helps to know what lies outside when you look for the smallest box for a strange shape, or for the area in which a wolf moves around. And in a game two things can only bump into each other if their rubber bands touch.</p>
<p>I like it because you only have to answer one question, again and again. Do I have to turn left or right here?</p>

<h3 id="turning-left">Six Nails</h3>
<p>Imagine that you drive round the nails from below, from left to right, always close to them. If you really stay outside, <b>you only ever turn left.</b> If you have to turn right somewhere, the last nail was a detour into the inside.</p>
<p>So sort the nails from left to right and take them one after the other. If you have to turn right at the last nail, throw it out and look again at the one before:</p>
<table class="steps words">
<thead><tr><th>next nail</th><th>at the last one you turn</th><th>your way</th></tr></thead>
<tbody>
<tr><td>B</td><td></td><td>A B</td></tr>
<tr><td>C</td><td>left at B</td><td>A B C</td></tr>
<tr><td>D</td><td>left at C</td><td>A B C D</td></tr>
<tr><td>E</td><td>right at D, so D goes; right at C, so C goes; left at B</td><td class="result">A B E</td></tr>
<tr><td>F</td><td>left at E</td><td class="result">A B E F</td></tr>
</tbody>
</table>
<p>One new nail can throw out several. When $D$ is gone, the turn at $C$ is suddenly a different one, so you have to ask again.</p>
<img src="img/six.svg" alt="left the way A, B, C, D and a dashed line on to E, with D and C crossed out; right the finished rubber band, A B E F below in blue and F D A above in red, with C inside"/>
<p>That was the lower half. For the upper half do the same on the way back, from right to left. $D$ comes back in there, because it is one of the uppermost. Only $C$ is left inside for good.</p>
<p>Here you can go through it step by step with more nails. You can also drag them, click to add one, or click twice on one to take it out:</p>
<div id="hullfig"><img src="img/hull.svg" alt="sixteen nails with the lower half of the rubber band in blue and the upper half in red"/></div>

<h3 id="left-or-right">Left or Right?</h3>
<p>How does a computer know which way you turn? You come from $A$ at $(0, 2)$, stand at $B$ at $(2, 0)$, and want to go to $C$ at $(3, 1)$.</p>
<p>From $A$ to $B$ it is $2$ to the right and $2$ down. From $A$ to $C$ it is $3$ to the right and $1$ down. Multiply crosswise and take the difference:</p>
<p>$$2 \cdot (-1) - (-2) \cdot 3 = -2 + 6 = 4$$</p>
<p>If the result is above zero, you turn left. Below zero it is right, and with zero you go straight on. No angles, no roots, only two multiplications. It is a <a href="../dot-and-cross/index.html">cross product</a>.</p>

<h3 id="how-fast">How Long Does It Take?</h3>
<p>Every nail is taken once and thrown out at most once. So after sorting it is hardly any work. With a million nails it takes less than a second, and most of that is the sorting.</p>
<p>By the way, very few lie on the outside. Of a million points scattered in a circle it was only $336$, and in a square only $35$.</p>

<h3 id="rotating-calipers">The Two That Are Farthest Apart</h3>
<p>Which two nails are farthest from each other? Comparing all pairs takes for ever. But both must be on the outside, so $336$ are left of the million.</p>
<p>And even those you needn't compare with each other. Take the board between two rulers, as with a pair of calipers, and turn them once round. The two are among those that the rulers touch at the same time. How that works, and what else you can measure with it, is in <a href="../rotating-calipers/index.html">the post about the calipers</a>.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>This one is almost always right. A few cases are different:</p>
<ul>
<li><b>Points in space.</b> Then the rubber band becomes a sheet, and you need <a href="../convex-hull-3d/index.html">another way</a>.</li>
<li><b>The outline should have dents,</b> for example for a lake. The rubber band can't show those.</li>
<li><b>Is this point inside?</b> If you ask that often, build the outline once and then <a href="../point-in-convex-polygon/index.html">search in it</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Three in a line.</b> Is the one in the middle a corner? Usually you don't want it. So throw it out with zero as well, not only when you turn right.</p>
<p><b>On a screen left is right.</b> There the second number grows downwards. Then you turn right all the time, and you have to swap the sign.</p>
<p><b>Rounding.</b> With whole numbers the test is exact. With others a nail that lies almost on the line can be judged one way now and another way later. Then the outline gets a tiny dent.</p>
<p><b>The ends come twice.</b> $A$ and $F$ are in the lower and in the upper half. Leave one of each out when you put them together.</p>
<p>In books this is the convex hull, and this way of finding it is the monotone chain. A. M. Andrew described it in 1979. Ronald Graham had a similar one in 1972, which goes round by angles.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>turn(a, b, c) =            # > 0: left at b
    (b.x - a.x) * (c.y - a.y)
  - (b.y - a.y) * (c.x - a.x)

half(points) {
  way <- []
  for p in points {
    while way has two or more
      and turn(last but one, last, p) &lt;= 0:
        throw out the last
    add p to way
  }
  return way without its last point
}

rubber_band(points) {
  sort the points from left to right,
    those above each other from bottom to top
  return half(points), then half(points backwards)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Scatter some points and click to add more. The rubber band is blue, and the two that are farthest apart are joined in red. How many points can you add in the middle without anything changing?</p>
'''
demo_js = ESC + r'''

const HULL_CODE = ['sort the nails from left to right', 'for each nail p, there and then back again {', '  while you would not turn left at the last one: it goes', '  take p', 'both halves together are the rubber band'];
const hullPts = [[46, 150], [46, 72], [98, 280], [150, 254], [150, 124], [228, 254], [228, 98], [254, 124], [332, 98], [358, 72], [358, 46], [436, 124], [436, 72], [488, 280], [488, 150], [514, 306]];
let hullPlayer = null;
function hullDrawStep(f) {
    const P = hullPts, W = 560, H = 380;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const chain = (idx, col) => idx.length > 1 ? '<polyline points="' + idx.map(i => P[i].join(',')).join(' ') + '" fill="none" stroke="' + col + '" stroke-width="2.5"/>' : '';
    svg += chain(f.lower, 'blue') + chain(f.upper, 'red');
    if (f.line === 4 && f.lower.length && f.upper.length) svg += chain([f.upper[f.upper.length - 1], f.lower[0]], 'red');
    if (f.popped !== undefined) { const [x, y] = P[f.popped]; svg += '<line x1="' + (x - 9) + '" y1="' + (y - 9) + '" x2="' + (x + 9) + '" y2="' + (y + 9) + '" stroke="gray" stroke-width="2"/><line x1="' + (x - 9) + '" y1="' + (y + 9) + '" x2="' + (x + 9) + '" y2="' + (y - 9) + '" stroke="gray" stroke-width="2"/>'; }
    const onHull = new Set(f.lower.concat(f.upper));
    P.forEach(([x, y], i) => {
        svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="7" fill="' + (onHull.has(i) ? 'black' : 'white') + '" stroke="' + (i === f.cur ? 'darkorange' : 'black') + '" stroke-width="' + (i === f.cur ? 3 : 1.5) + '" style="cursor: grab;"/>';
    });
    return svg + '</svg>';
}
// the question before a step (player.js)
function hullAsk(f, g) {
    if ((f.line !== 1 && f.line !== 2) || f[f.half].length < 2) return null;
    return { q: 'Go over the last two nails of the ' + f.half + ' half and on to the orange one. Do you turn left at the last nail?', a: ['yes, so it stays', 'no, so it goes'], right: g.line === 3 ? 0 : 1,
        why: 'Outside you only ever turn left. ' + (g.line === 3 ? 'That is so here.' : 'Here you don’t, so the last nail isn’t a corner.') };
}

function hullInit() {
    const host = document.getElementById('hullfig');
    hullPlayer = new Player(host, { code: HULL_CODE, frames: [], draw: hullDrawStep, ask: hullAsk });
    const steps = () => hullSteps(hullPts.map(([x, y]) => [x, 380 - y]));      // SVG y points down; the algorithm's points up
    const refresh = () => { const fr = steps(), at = hullPlayer.i; hullPlayer.load(fr); hullPlayer.go(at > 0 ? fr.length - 1 : 0); };
    editable(hullPlayer.view, { points: hullPts, add: true, remove: true, onChange: refresh });
    hullPlayer.load(steps());
}


let chP = [];
function chDraw(msg) {
    const st = { pops: 0 }, H = chP.length ? convexHull(chP, st) : [], D = H.length ? diameter(H) : null, S = 380;
    let svg = '<svg id="chsvg" viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg">';
    if (H.length > 1) svg += '<polygon points="' + H.map(p => p[0] * S + ',' + p[1] * S).join(' ') + '" fill="#eef2ff" stroke="blue" stroke-width="1.5"/>';
    if (D && D.d > 0) svg += '<line x1="' + D.pair[0][0] * S + '" y1="' + D.pair[0][1] * S + '" x2="' + D.pair[1][0] * S + '" y2="' + D.pair[1][1] * S + '" stroke="red" stroke-width="1.5" stroke-dasharray="4 3"/>';
    const small = chP.length > 2000;
    for (const p of chP) svg += '<circle cx="' + p[0] * S + '" cy="' + p[1] * S + '" r="' + (small ? 0.8 : 3) + '" fill="black"/>';
    document.getElementById('chout').innerHTML = svg + '</svg><p>' + escapeHtml(msg) + ' ' + chP.length.toLocaleString() + (chP.length === 1 ? ' point, ' : ' points, ') + H.length + ' of them on the outside. ' + st.pops.toLocaleString() + (st.pops === 1 ? ' was' : ' were') + ' thrown out on the way there and back.</p>';
    document.getElementById('chsvg').addEventListener('click', ev => { const r = ev.currentTarget.getBoundingClientRect(); chP.push([(ev.clientX - r.left) / r.width, (ev.clientY - r.top) / r.height]); chDraw('One more.'); });
}
function chRandom(n, disk) {
    chP = Array.from({ length: n }, () => { if (!disk) return [0.05 + 0.9 * Math.random(), 0.05 + 0.9 * Math.random()]; const a = Math.random() * 2 * Math.PI, r = 0.45 * Math.sqrt(Math.random()); return [0.5 + r * Math.cos(a), 0.5 + r * Math.sin(a)]; });
    chDraw('');
}
'''
demo_html = r'''
<script src="../player.js"></script>
<script src="../livefig.js"></script>
<div id="demo">
  <button onClick="chRandom(30, true)">30 in a circle</button>
  <button onClick="chRandom(100000, true)">100,000 in a circle</button>
  <button onClick="chRandom(100000, false)">100,000 in a square</button>
  <button onClick="chP = []; chDraw('')">Clear</button>
  <div id="chout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0020-0190(79)90072-3">Another Efficient Algorithm for Convex Hulls in Two Dimensions</a> - Andrew (1979), the monotone chain.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Rotating_calipers">Rotating calipers</a> - Wikipedia, with the diameter, width and minimum bounding box.</li>',
 '<li><a href="../welzl/index.html">Welzl\'s Smallest Enclosing Circle</a> - another shape wrapped around a point set.</li>',
]
page('convex-hull/index.html', 'Convex Hull by Monotone Chain', body, 'cores/convex-hull.js', demo_js, demo_html, 'chRandom(30, true); hullInit();', further)
