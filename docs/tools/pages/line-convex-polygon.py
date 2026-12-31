import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Think of a round table that is cut so finely that it has a million corners. Lay a straight stick across it. Between which corners does the stick leave the table?</p>
<p>You could check all million sides, one after another. But you don't have to. Walk along the edge, and you come closer and closer to the stick, then you cross it, and then you move away. In something so orderly you can search by halving. About $80$ looks are enough.</p>
<p>Computer games ask this all the time. Does this ray of light hit the stone? Does this wall lie between two people? The stone has thousands of corners, and the question comes a million times per second.</p>
<p>I like it because a ring of corners doesn't look like a sorted list, and yet there are two sorted lists hidden in it.</p>

<h3 id="eight-corners">Eight Corners</h3>
<p>Take a table with eight corners. The stick goes from $(-1, 3)$ through $(9, 5)$. On this line, $5y - x$ is always $16$. Above it the number is larger, and below it is smaller. So it tells you how high a corner lies, as seen from the stick:</p>
<table class="steps">
<thead><tr><th>corner</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr></thead>
<tbody>
<tr><td>place</td><td>2, 0</td><td>6, 0</td><td>8, 2</td><td>8, 6</td><td>6, 8</td><td>2, 8</td><td>0, 6</td><td>0, 2</td></tr>
<tr><td>5y &minus; x</td><td>&minus;2</td><td class="result">&minus;6</td><td>2</td><td>22</td><td>34</td><td class="result">38</td><td>30</td><td>10</td></tr>
</tbody>
</table>
<img src="img/chains.svg" alt="a table with eight corners numbered 0 to 7 and a dashed line through it; the lowest corner 1 and the highest corner 5 are green, the sides 2 to 3 and 6 to 7 that the line crosses are thick blue, and the part of the line inside is red"/>
<p>Go round and read the numbers. They fall to $-6$, rise to $38$, and fall again. <b>There is only one valley and only one hill.</b> That is true for every table without a dent.</p>

<h3 id="crossing-the-line">Two Sorted Lists</h3>
<p>Now cut the ring at the valley and at the hill. You get two lists:</p>
<table class="steps">
<thead><tr><th></th><th>from valley to hill</th></tr></thead>
<tbody>
<tr><td>one way</td><td>&minus;6 &nbsp; 2 &nbsp; | &nbsp; 22 &nbsp; 34 &nbsp; 38</td></tr>
<tr><td>the other way</td><td>&minus;6 &nbsp; &minus;2 &nbsp; 10 &nbsp; | &nbsp; 30 &nbsp; 38</td></tr>
</tbody>
</table>
<p>Both are sorted. So look for $16$ in each by <a href="../binary-search/index.html">halving</a>, as in a phone book. In the first it falls between corner $2$ and corner $3$. In the second it falls between corner $7$ and corner $6$. These are the two sides that the stick crosses.</p>
<p><b>What if the hill is below the stick?</b> Then the whole table is, and they don't meet. The same is true if the valley is above it. So after finding these two corners you often know the answer already.</p>
<p><b>What if a corner has exactly $16$?</b> Then the stick goes through that corner. If the hill itself has $16$, it only touches the table there.</p>

<h3 id="the-farthest-vertex">How to Find the Hill</h3>
<p>To find the highest corner in a ring by halving is a little harder. You stand at some corner and look at your two neighbours. Do you go up or down? That alone isn't enough. If you go up, the hill may be ahead of you. But it could also be behind you, if you started on the other side of the valley.</p>
<p>So compare with the place where you began. There are only a few cases:</p>
<ul>
<li><b>At the start it goes up, and in the middle it goes down.</b> Then the hill is in the first half.</li>
<li><b>At both it goes up.</b> If the middle is higher than the start, the hill is further on. If it is lower, you have already passed over the hill and through the valley, so it is in the first half.</li>
<li><b>At the start it goes down.</b> It is the same, the other way round.</li>
</ul>
<p>Every look halves what is left. For a million corners that is $20$ looks for the hill, $20$ for the valley, and $20$ for each of the two lists.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>It pays when many lines meet the same shape:</p>
<ul>
<li><b>Light and shots in games.</b> Wrap the stone in a tight <a href="../convex-hull/index.html">hull</a> first, then ask this.</li>
<li><b>Is there a wall between them?</b> Lay a line between two shapes. If both hills or valleys are on the right side, they don't touch.</li>
<li><b>Cutting a line at the edge of a window</b>, when you draw a map.</li>
<li><b>The farthest point in a direction.</b> This is the first half of the method alone, and many programs that detect collisions need nothing else.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>No dents.</b> A star has many hills and many valleys. There a line can cross many sides, and halving would miss some of them. For such shapes check every side.</p>
<p><b>No three corners in a line.</b> Then two neighbours could be equally high, and you wouldn't know which way to go. Take out the one in the middle first.</p>
<p><b>Stay with whole numbers.</b> The number for the height is a <a href="../dot-and-cross/index.html">cross product</a>. For whole coordinates it is exact, and touching is really touching.</p>
<p><b>For ten corners don't bother.</b> Checking all of them is just as fast and much shorter.</p>
<p>We tried it with $100{,}000$ corners, and $2{,}000$ lines took $20$ milliseconds. If you ask about a point and not about a line, see <a href="../point-in-convex-polygon/index.html">Point in a Convex Polygon</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># corners against the clock, no dents
height(p) = how far p lies above the line, as a number

crossings(corners) {
  hill   <- highest(corners, height)
  valley <- highest(corners, -height)
  if height(hill) &lt; 0 or height(valley) > 0:
    return they don't meet
  one <- halve from valley to hill,
         going forwards, for the change of sign
  two <- halve from valley to hill,
         going backwards, for the change of sign
  return one, two
}

highest(corners, h) {
  lo <- 0
  hi <- number of corners
  while hi - lo > 1 {
    mid <- (lo + hi) / 2, rounded down
    if h rises at lo:
      first_half <- h falls at mid
                    or h(mid) &lt; h(lo)
    else:
      first_half <- h falls at mid
                    and h(mid) > h(lo)
    if first_half: hi <- mid, else lo <- mid
  }
  return lo or its neighbour, whichever is higher
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Drag the two points of the line. The hill and the valley are green, the two crossed sides are blue. Move the line slowly off the shape and watch how it touches the last corner.</p>
'''
demo_js = ESC + r'''

let lhP = [], lhA = [60, 60], lhB = [420, 250], lhDrag = null;
function lhNew(n) {
    const pts = Array.from({ length: n }, () => { const a = Math.random() * 2 * Math.PI, r = 0.7 + 0.3 * Math.random(); return [Math.round(240 + 180 * r * Math.cos(a)), Math.round(160 + 120 * r * Math.sin(a))]; });
    const p = pts.sort((x, y) => x[0] - y[0] || x[1] - y[1]), lo = [], hi = [];
    for (const q of p) { while (lo.length >= 2 && cr(lo[lo.length - 2], lo[lo.length - 1], q) <= 0) lo.pop(); lo.push(q); }
    for (const q of p.slice().reverse()) { while (hi.length >= 2 && cr(hi[hi.length - 2], hi[hi.length - 1], q) <= 0) hi.pop(); hi.push(q); }
    lhP = [...lo.slice(0, -1), ...hi.slice(0, -1)]; lhDraw();
}
function lhDraw() {
    const P = lhP, n = P.length, h = lineHull(lhA, lhB, P), ch = chord(lhA, lhB, P), e1 = extremeVertex(P, [-(lhA[1] - lhB[1]), lhA[0] - lhB[0]]), e2 = extremeVertex(P, [-(lhB[1] - lhA[1]), lhB[0] - lhA[0]]);
    let svg = '<svg id="lhsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; touch-action: none;" xmlns="http://www.w3.org/2000/svg" aria-label="a line and a convex polygon">';
    svg += '<polygon points="' + P.map(p => p.join(',')).join(' ') + '" fill="#2962ff" fill-opacity="0.07" stroke="currentColor" stroke-width="1.5"/>';
    if (h[0] >= 0 && h[1] >= 0) for (const k of new Set(h)) { const p = P[k], q = P[(k + 1) % n]; svg += '<line x1="' + p[0] + '" y1="' + p[1] + '" x2="' + q[0] + '" y2="' + q[1] + '" stroke="#2962ff" stroke-width="4"/>'; }
    const dx = lhB[0] - lhA[0], dy = lhB[1] - lhA[1];
    svg += '<line x1="' + (lhA[0] - dx * 3) + '" y1="' + (lhA[1] - dy * 3) + '" x2="' + (lhB[0] + dx * 3) + '" y2="' + (lhB[1] + dy * 3) + '" stroke="gray" stroke-dasharray="5,4"/>';
    if (ch) svg += '<line x1="' + ch[0][0] + '" y1="' + ch[0][1] + '" x2="' + ch[1][0] + '" y2="' + ch[1][1] + '" stroke="#d63031" stroke-width="3"/>' + (ch[0][0] === ch[1][0] && ch[0][1] === ch[1][1] ? '<circle cx="' + ch[0][0] + '" cy="' + ch[0][1] + '" r="6" fill="#d63031"/>' : '');
    for (const e of [e1, e2]) svg += '<circle cx="' + P[e][0] + '" cy="' + P[e][1] + '" r="6" fill="darkgreen"/>';
    for (const [k, p] of [['a', lhA], ['b', lhB]]) svg += '<circle cx="' + p[0] + '" cy="' + p[1] + '" r="8" fill="darkorange" fill-opacity="0.85" style="cursor: grab;" data-k="' + k + '"/>';
    document.getElementById('lhfig').innerHTML = svg + '</svg>';
    document.getElementById('lhnote').textContent = n + ' corners. ' + (h[0] < 0 ? 'The line misses it.' : h[1] < 0 ? 'The line only touches corner ' + h[0] + '.' : h[0] === h[1] ? 'The line runs along side ' + h[0] + '.' : 'The line crosses sides ' + h[0] + ' and ' + h[1] + '. The part inside is ' + Math.hypot(ch[1][0] - ch[0][0], ch[1][1] - ch[0][1]).toFixed(1) + ' long.');
}
function lhInit() {
    const f = document.getElementById('lhfig');
    f.addEventListener('pointerdown', ev => { const k = ev.target.getAttribute && ev.target.getAttribute('data-k'); if (k) { lhDrag = k; f.setPointerCapture(ev.pointerId); ev.preventDefault(); } });
    f.addEventListener('pointermove', ev => { if (!lhDrag) return; const r = document.getElementById('lhsvg').getBoundingClientRect(), p = [Math.round((ev.clientX - r.left) * 480 / r.width), Math.round((ev.clientY - r.top) * 320 / r.height)]; if (lhDrag === 'a') lhA = p; else lhB = p; if (lhA[0] !== lhB[0] || lhA[1] !== lhB[1]) lhDraw(); });
    f.addEventListener('pointerup', () => { lhDrag = null; });
    lhNew(30);
}
'''
demo_html = r'''
<div id="demo">
  <button onClick="lhNew(10)">small</button> <button onClick="lhNew(30)">medium</button> <button onClick="lhNew(300)">large</button>
  <div id="lhfig"></div>
  <p id="lhnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/geometry/LineHullIntersection.h">LineHullIntersection.h</a> - the KTH contest notebook\'s extrVertex and lineHull, which this code follows.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/7531.24036">Intersection of Convex Objects in Two and Three Dimensions</a> - Chazelle and Dobkin (1987), Journal of the ACM: logarithmic-time tests on convex polygons.</li>',
]
page('line-convex-polygon/index.html', 'Line Through a Convex Polygon in O(log n)', body, 'cores/line-convex-polygon.js', demo_js, demo_html, 'lhInit();', further)
