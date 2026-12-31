import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You tap on a map, and your phone knows at once which country it is. The map has thousands of border lines. Has it really looked at all of them?</p>
<p>No, only at about twenty. It asks one short question after the other. Is the point left or right of this corner? Is it above or below this line? After the last answer only one piece of the map is left.</p>
<p>But where do the questions come from? Somebody has to choose them well, or you need thousands of them. The surprise is that nobody chooses. You draw the lines one by one, and each line you draw leaves two or three questions behind. You only have to shuffle the lines first.</p>
<p>Maps use it, and so do drawing programs that must know what you clicked on. Robots cut the free floor into such pieces and drive from one to the next.</p>
<p>I like it because shuffling costs nothing, and it does all the work that you would expect to be hard.</p>

<h3 id="the-map">Two Fences</h3>
<p>Take a field with two fences, $s_1$ and $s_2$. From each end of a fence draw a line straight up and straight down, until it hits another fence or the edge of the field:</p>
<img src="img/map.svg" alt="a field with two fences: s1 rises from (2, 6) to (9, 8), and s2 below it from (4, 2) to (12, 5); dashed lines go up and down from their four ends and cut the field into seven pieces A to G; the line down from the right end of s1 stops at s2, so piece E below s2 is not cut there"/>
<p>Now the field falls into seven pieces. Every piece is simple. It has one line above it, one below it, and straight sides left and right.</p>
<p>Look at the line down from the right end of $s_1$. It stops at $s_2$. That is why $E$ below it is one long piece and not two.</p>
<p>How many pieces do you get with more fences? Each new one brings three more, wherever it stands, as long as fences don't cross. So $2$ fences make $7$ pieces and $100$ make $301$.</p>

<h3 id="the-search-structure">The Questions</h3>
<p>Put up the fences one after the other, and write down what each one cuts. First $s_1$, from $p_1$ on the left to $q_1$ on the right. The field was one piece, and now three questions are enough. Are you left of $p_1$? Are you right of $q_1$? If not, are you above or below $s_1$?</p>
<p>Then comes $s_2$, from $p_2$ to $q_2$. It cuts two of the old pieces. Only there you add new questions:</p>
<img src="img/dag.svg" alt="the questions after two fences: first left or right of p1, with A on the left; then left or right of q1; on its left above or below s1, with C above, then left or right of p2, with B on the left, then above or below s2, with D above and E below; on the right of q1 left or right of q2, with G on the right, then above or below s2, with F above and the same E below"/>
<p>Where is the point $(6, 3)$? Begin at the top and follow the answers:</p>
<table class="steps words">
<thead><tr><th>question</th><th>answer</th><th>what is left</th></tr></thead>
<tbody>
<tr><td>left of $p_1$ at $2$?</td><td>no</td><td>B to G</td></tr>
<tr><td>left of $q_1$ at $9$?</td><td>yes</td><td>B, C, D, E</td></tr>
<tr><td>above $s_1$?</td><td>no</td><td>B, D, E</td></tr>
<tr><td>left of $p_2$ at $4$?</td><td>no</td><td>D, E</td></tr>
<tr><td>above $s_2$?</td><td>yes</td><td class="result">D</td></tr>
</tbody>
</table>
<p>Five questions, and you are in $D$. Two different ways lead to $E$ in the drawing, and that is fine. It was cut by the line at first, and then the two halves became one again.</p>

<h3 id="why-the-order-is-random">Shuffle First</h3>
<p>The order decides everything. Take $300$ fences, one above the other, and put them up from the bottom to the top. Each new one cuts the piece that you reach last. So the longest way grows by three questions every time, and in the end it has $900$.</p>
<p>Shuffle the same fences, and the longest way has about $26$.</p>
<p><b>Why does it help?</b> Think of one fixed point in the field. Your way to it only gets longer if the new fence changes the piece you are standing in. That piece has at most four fences around it. One above, one below, and one that ends at each side. When ten fences stand, the chance that the last one was among those four is at most $4$ in $10$. With a thousand it is $4$ in $1{,}000$. So it happens less and less often.</p>
<p>I tried it with $1{,}000$ fences and $10{,}000$ points. A search took $19$ questions on average and never more than $32$. You also don't need much memory, because on average each fence adds only a few pieces and a few questions.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Think about how often you ask, and about what:</p>
<ul>
<li><b>Only one or two questions.</b> Don't build anything. Go through all lines, or <a href="../polygon-area/index.html">count how often a ray crosses the border</a>.</li>
<li><b>Many questions, and the lines stay.</b> Then take this.</li>
<li><b>You want it as simple as possible.</b> <a href="../planar-faces/index.html">Cut the map into vertical strips</a> and search twice. It is easier to write, but it can need far more memory.</li>
<li><b>Only shapes without dents.</b> A simple search over the corners is enough.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Fences mustn't cross.</b> If they do, find <a href="../segment-intersection/index.html">the crossings</a> first and cut the lines there.</p>
<p><b>Two ends exactly one above the other.</b> Then left and right don't tell them apart. Say that the lower one counts as further left. It is as if you had tilted the map a tiny bit. In a real map this happens all the time, because lines meet in corners.</p>
<p><b>Calculate exactly.</b> Whether a point is above or below a line comes down to one <a href="../dot-and-cross/index.html">cross product</a>. With whole numbers it is exact. With rounding a point can end up on the wrong side, and then the pieces no longer fit together.</p>
<p>In books the pieces are trapezoids, and the drawing is a trapezoidal map or vertical decomposition. Raimund Seidel published this way of building it in 1991, and Ketan Mulmuley found a similar one at about the same time.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># a question is about a corner or about a line
find(point) {
  start at the first question
  while it is a question {
    a corner: go left if the point is left of it,
              else right
    a line:   go up if the point is above it,
              else down
  }
  return the piece you have reached
}

add(line) {
  P <- the pieces on its way, from left to right
  cut each piece in P into above and below
  join neighbours above the line if no wall
    is left between them, and the same below
  the first piece also keeps a part left of the line,
    the last piece a part right of it
  replace each piece in P by the new questions
}

build(lines) {
  the whole map is one piece
  shuffle the lines
  for each line: add(line)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move over the drawing, and the page finds the piece you are in and says how many questions it needed. New pieces are red. Then put up the stacked fences, once from the bottom up and once shuffled, and compare the longest way.</p>
'''
demo_js = ESC + r'''

let tmMap, tmAll, tmDone, tmNew = new Set(), tmQ = null;
function tmReset(kind) {
    const S = kind === 'random' ? randomSegments(10, 360, Math.random, 170, 270)
        : Array.from({ length: 14 }, (_, i) => [[20 + 4 * i, 20 + 17 * i], [340 - 4 * i, 26 + 17 * i]]);
    tmAll = S.map(([a, b]) => seg(a, b));
    if (kind !== 'stack') for (let i = tmAll.length - 1; i > 0; i--) { const j = Math.floor(Math.random() * (i + 1)); [tmAll[i], tmAll[j]] = [tmAll[j], tmAll[i]]; }
    tmMap = startMap(-1, -1, 361, 281); tmDone = 0; tmNew = new Set(); tmDraw();
}
function tmAdd(all) {
    if (tmDone >= tmAll.length) return;
    const before = new Set(trapezoids(tmMap));
    do insert(tmMap, tmAll[tmDone++]); while (all && tmDone < tmAll.length);
    tmNew = new Set(trapezoids(tmMap).filter(t => !before.has(t)));
    tmDraw();
}
function tmDraw() {
    const X = x => 10 + x, Y = y => 290 - y, el = document.getElementById('tmfig'), T = trapezoids(tmMap);
    let path = [], hit = null;
    if (tmQ) hit = locate(tmMap, tmQ, path);
    let svg = '<svg viewBox="0 0 382 300" width="382" height="300" xmlns="http://www.w3.org/2000/svg" style="touch-action: none; cursor: crosshair;">';
    for (const t of T) {
        const c = corners(t), fill = t === hit ? '#dde6ff' : tmNew.has(t) ? '#ffe5e5' : 'none';
        svg += '<path d="M' + c.map(p => X(p[0]).toFixed(1) + ',' + Y(p[1]).toFixed(1)).join(' L') + ' Z" fill="' + fill + '" stroke="none"/>';
        if (t.leftp[0] > -1) svg += '<line x1="' + X(t.leftp[0]) + '" y1="' + Y(c[0][1]).toFixed(1) + '" x2="' + X(t.leftp[0]) + '" y2="' + Y(c[3][1]).toFixed(1) + '" stroke="gray" stroke-dasharray="4,3"/>';
    }
    svg += '<rect x="' + X(-1) + '" y="' + Y(281) + '" width="362" height="282" fill="none" stroke="black"/>';
    tmAll.forEach((s, i) => {
        const done = i < tmDone;
        svg += '<line x1="' + X(s.p[0]) + '" y1="' + Y(s.p[1]) + '" x2="' + X(s.q[0]) + '" y2="' + Y(s.q[1]) + '" stroke="' + (done ? 'black' : 'gray') + '" stroke-width="' + (done ? 2.5 : 1) + '"' + (done ? '' : ' stroke-dasharray="2,3"') + '/>';
        if (done) for (const c of [s.p, s.q]) svg += '<circle cx="' + X(c[0]) + '" cy="' + Y(c[1]) + '" r="3" fill="black"/>';
    });
    if (tmQ) svg += '<circle cx="' + X(tmQ[0]) + '" cy="' + Y(tmQ[1]) + '" r="4" fill="blue"/>';
    el.innerHTML = svg + '</svg>';
    document.getElementById('tmout').textContent = tmDone + ' of ' + tmAll.length + ' fences make ' + T.length + ' pieces. The longest way has ' + depth(tmMap) + (depth(tmMap) === 1 ? ' question.' : ' questions.') + (tmQ ? ' Your point needed ' + path.length + '.' : '');
    const s = el.querySelector('svg');
    s.onpointermove = ev => { const r = s.getBoundingClientRect(), x = (ev.clientX - r.left) * 382 / r.width - 10, y = 290 - (ev.clientY - r.top) * 300 / r.height;
        if (x > -1 && x < 361 && y > -1 && y < 281) { tmQ = [Math.floor(x) + 0.5, Math.floor(y) + 0.25]; tmDraw(); } };
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="tmAdd(false)">Add one</button>
  <button onClick="tmAdd(true)">Add all</button>
  <button onClick="tmReset('random')">Other fences</button>
  <button onClick="tmReset('stack')">Stacked, from the bottom up</button>
  <button onClick="tmReset('shuffled')">Stacked, shuffled</button></p>
  <div id="tmfig"></div>
  <p id="tmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0925-7721(91)90012-4">A Simple and Fast Incremental Randomized Algorithm for Computing Trapezoidal Decompositions and for Triangulating Polygons</a> - Seidel (1991), Computational Geometry: Theory and Applications 1(1).</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-77974-2">Computational Geometry: Algorithms and Applications</a> - de Berg, Cheong, van Kreveld and Overmars (2008), chapter 6, Point Location.</li>',
]
page('trapezoidal-map/index.html', 'Trapezoidal Map: Vertical Decomposition and Point Location', body, 'cores/trapezoidal-map.js', demo_js, demo_html, "tmReset('random'); tmAdd(true); tmNew.clear(); tmDraw();", further)
