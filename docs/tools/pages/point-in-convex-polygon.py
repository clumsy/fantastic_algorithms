import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A huge meadow has a fence with a hundred thousand posts. Somewhere a sheep is bleating. Is it inside or outside?</p>
<p>You could walk along the whole fence and look at each piece, whether the sheep is on the right side of it. That is a hundred thousand looks for one sheep. With a thousand sheep it takes all day.</p>
<p>But the meadow has no dents. Then you can stay at one post and turn your head seventeen times. After that you know.</p>
<p>Computers ask this all the time. Did the mouse click hit the button? Do two things in a game touch each other? Is a ship inside a zone?</p>
<p>I like it because it looks like geometry, but really you only look something up in a sorted list.</p>

<h3 id="a-fan-of-wedges">Eight Posts</h3>
<p>Stand at post $0$ and look at the other seven, one after the other. They come in order, from the far right to the far left. That is so because the fence has no dents.</p>
<p>The sheep stands somewhere between them. So look at the post in the middle and ask, is the sheep to the left or to the right of it? Then half of the posts are done with. It is like looking up a word in a dictionary:</p>
<table class="steps words">
<thead><tr><th>look at</th><th>the sheep is</th><th>so it is between</th></tr></thead>
<tbody>
<tr><td></td><td></td><td>1 and 7</td></tr>
<tr><td>post 4</td><td>to the right</td><td>1 and 4</td></tr>
<tr><td>post 2</td><td>to the left</td><td>2 and 4</td></tr>
<tr><td>post 3</td><td>to the left</td><td class="result">3 and 4</td></tr>
</tbody>
</table>
<p>Now you know the slice in which the sheep stands. In this slice there is only one piece of fence, the one from post $3$ to post $4$. <b>If the sheep is on this side of it, it is inside. If not, it is outside:</b></p>
<img src="img/fan.svg" alt="a meadow with eight posts; from post 0 dashed lines lead to the posts 4, 2 and 3, numbered in the order of the looks; the slice between the posts 3 and 4 is light blue with its outer fence in blue, and the sheep stands in it"/>
<p>Here it is inside. Three looks and one piece of fence were enough. With twice as many posts it is only one look more.</p>

<h3 id="left-or-right">Left or Right?</h3>
<p>How does a computer know what is left and what is right? From post $0$ the sheep is $6$ metres to the east and $6$ to the north. Post $4$ is $5$ to the east and $9$ to the north. Multiply crosswise and subtract:</p>
<p>$$5 \cdot 6 - 9 \cdot 6 = -24$$</p>
<p>If the result is less than nothing, the sheep is to the right of the post. If it is more, it is to the left. For post $2$ you get $8 \cdot 6 - 3 \cdot 6 = 30$, so left. If it is exactly $0$, sheep and post are in one line.</p>
<p>For the last question it is the same. You only stand at post $3$ this time and look at post $4$. If the sheep is to the left, it is inside.</p>
<p>You need no angles for that and no square roots. With whole numbers there isn't even a rounding error. This little sum turns up everywhere in geometry. In books it is called the cross product.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on the fence, and on how often you ask:</p>
<ul>
<li><b>No dents, many posts and many questions.</b> Take this.</li>
<li><b>A dozen posts.</b> Then go round the whole fence. That is just as quick, and simpler.</li>
<li><b>The fence has dents.</b> Walk straight on from the sheep and <a href="../polygon-area/index.html">count how often you cross the fence</a>. If it is an odd number, you were inside.</li>
<li><b>Many meadows side by side, and you want to know in which one the sheep is.</b> See <a href="../trapezoidal-map/index.html">a map cut into strips</a>.</li>
<li><b>There is no fence yet, only points.</b> First put <a href="../convex-hull/index.html">a rubber band around the nails</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Look at the first and the last post first.</b> If the sheep is to the right of post $1$ or to the left of post $7$, it is outside for sure. If you forget that, you get a wrong slice.</p>
<p><b>The order of the posts.</b> They have to go round against the clock. If yours go with the clock, left and right are swapped.</p>
<p><b>On the fence itself.</b> Then the last sum gives $0$. Decide beforehand whether that counts as inside. And don't forget the two pieces that begin at post $0$.</p>
<p><b>On the screen, down is up.</b> There the numbers usually grow downwards. That swaps left and right as well.</p>
<p><b>A single dent is enough to spoil it.</b> Then the posts no longer come in order, and you look in the wrong half.</p>
<p>In books a shape without dents is called convex, and the slices are a fan of triangles.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>side(a, b, p) {          # more than 0: p is left
  return (b.x - a.x) * (p.y - a.y)
       - (b.y - a.y) * (p.x - a.x)
}

is_inside(post[0..n-1], sheep) {
  if side(post[0], post[1], sheep) &lt; 0:
    outside
  if side(post[0], post[n-1], sheep) > 0:
    outside
  from <- 1; to <- n - 1
  while to - from > 1 {
    m <- the middle of from and to
    if side(post[0], post[m], sheep) >= 0
      from <- m
    else
      to <- m
  }
  s <- side(post[from], post[to], sheep)
  inside if s > 0, on the fence if s = 0, else outside
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the mouse over the meadow, or tap, and the sheep goes there. The dashed lines are the looks from the thick post. Take a meadow with more posts. How many looks are needed now? The chart at the bottom compares it with a walk round the whole fence.</p>
'''
demo_js = ESC + r'''

let pcP = [], pcQ = [240, 160];
function pcDraw() {
    const P = pcP, o = P[0], flip = ([x, y]) => [x, -y], Pm = P.map(flip), qm = flip(pcQ), tried = [];
    const res = locate(Pm, qm, s => { if (s.mid >= 0) tried.push(s.mid); });
    let lo = 1, hi = P.length - 1;
    while (hi - lo > 1) { const mid = (lo + hi) >> 1; if (cross(Pm[0], Pm[mid], qm) >= 0) lo = mid; else hi = mid; }
    const inFan = !(cross(Pm[0], Pm[1], qm) < 0 || cross(Pm[0], Pm[P.length - 1], qm) > 0);
    let svg = '<svg id="pcsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a meadow with a fence; click to place the sheep">';
    for (let i = 1; i + 1 < P.length; i++) svg += '<polygon points="' + [o, P[i], P[i + 1]].map(p => p.join(',')).join(' ') + '" fill="' + (inFan && i === lo ? '#dde6ff' : 'none') + '" stroke="#999999" stroke-opacity="0.5" stroke-width="0.7"/>';
    tried.forEach((m, k) => svg += '<line x1="' + o[0] + '" y1="' + o[1] + '" x2="' + P[m][0] + '" y2="' + P[m][1] + '" stroke="gray" stroke-dasharray="4,3"/>');
    svg += '<polygon points="' + P.map(p => p.join(',')).join(' ') + '" fill="none" stroke="currentColor" stroke-width="2"/>';
    if (inFan) svg += '<line x1="' + P[lo][0] + '" y1="' + P[lo][1] + '" x2="' + P[lo + 1][0] + '" y2="' + P[lo + 1][1] + '" stroke="blue" stroke-width="3"/>';
    svg += '<circle cx="' + o[0] + '" cy="' + o[1] + '" r="4" fill="currentColor"/>';
    svg += '<circle cx="' + pcQ[0] + '" cy="' + pcQ[1] + '" r="5" fill="' + (res > 0 ? 'blue' : res === 0 ? 'purple' : 'darkorange') + '"/>';
    document.getElementById('pcfig').innerHTML = svg + '</svg>';
    document.getElementById('pcnote').textContent = P.length + ' posts. ' + (inFan ? 'After ' + tried.length + ' look' + (tried.length === 1 ? '' : 's') + ' one piece of fence is left. ' : 'The sheep isn’t between the first and the last post. ') + 'The sheep is ' + (res > 0 ? 'inside.' : res === 0 ? 'on the fence.' : 'outside.');
}
function pcNew(n) {
    const a0 = Math.random() * 2 * Math.PI, angles = Array.from({ length: n }, () => Math.random() * 2 * Math.PI).sort((a, b) => a - b);
    const pts = angles.map(a => [Math.round(240 + 200 * Math.cos(a + a0)), Math.round(160 + 140 * Math.sin(a + a0))]);
    // keep the convex hull, counter-clockwise in maths coordinates (clockwise on screen)
    const m = pts.map(([x, y]) => [x, -y]).sort((a, b) => a[0] - b[0] || a[1] - b[1]), lo = [], hi = [];
    for (const q of m) { while (lo.length >= 2 && cross(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of m.slice().reverse()) { while (hi.length >= 2 && cross(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); }
    pcP = [...lo.slice(0, -1), ...hi.slice(0, -1)].map(([x, y]) => [x, -y]);
    pcDraw();
}
function pcMove(ev) {
    const svg = document.getElementById('pcsvg'); if (!svg) return;
    const r = svg.getBoundingClientRect(); pcQ = [Math.round((ev.clientX - r.left) * 480 / r.width), Math.round((ev.clientY - r.top) * 320 / r.height)];
    pcDraw();
}
function pcInit() { const f = document.getElementById('pcfig'); f.addEventListener('click', pcMove); f.addEventListener('pointermove', ev => { if (ev.pointerType === 'mouse') pcMove(ev); }); pcNew(16); }
function pcGrowth() {
    growthChart(document.getElementById('pcgrowth'), { sizes: [1000, 4000, 16000],
        make: n => ({ P: parabolaPolygon(n), Q: Array.from({ length: n }, () => { const x = Math.floor(Math.random() * (n + 10)) - 5; return [x, x * x + Math.floor(Math.random() * 2 * n) - n]; }) }),
        methods: [{ name: 'a few looks', run: d => d.Q.reduce((s, q) => s + locate(d.P, q), 0), order: n => n * Math.log2(n) },
                  { name: 'the whole fence', run: d => d.Q.reduce((s, q) => s + locateLinear(d.P, q), 0), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  A meadow with up to <button onClick="pcNew(8)">8</button> <button onClick="pcNew(16)">16</button> <button onClick="pcNew(40)">40</button> posts:
  <div id="pcfig"></div>
  <p id="pcnote"></p>
  <p>There are as many sheep as posts here.</p>
  <div id="pcgrowth"></div>
</div>'''
further = [
 '<li>Computational Geometry: An Introduction - Preparata and Shamos (1985), point location in convex polygons.</li>',
]
page('point-in-convex-polygon/index.html', 'Point in a Convex Polygon in O(log n)', body, 'cores/point-in-convex-polygon.js', demo_js, demo_html, 'pcInit(); pcGrowth();', further)
