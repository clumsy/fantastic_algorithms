import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are looking for the nearest café. You have found one $200$ metres away. The river is $300$ metres away. Do you have to look at the cafés on the other side?</p>
<p>No. All of them are further away than $300$ metres. With one look at the river you have ruled out half of the city.</p>
<p>A program can do the same. It has no river, so it draws lines. It cuts the city in two, then each half in two, and so on. When it looks for the nearest place, it hardly ever has to cross a line.</p>
<p>Maps find the nearest restaurant like this. Robots compare what they see with what they know, astronomers match stars, and printers look for the ink that is closest to a colour. Jon Bentley described it in 1975, when he was still a student.</p>
<p>I like it because it is only one thought, and you use it yourself every time you cross a town.</p>

<h3 id="splitting-at-medians">Six Cafés</h3>
<p>Six cafés are at $(2,3)$, $(5,4)$, $(9,6)$, $(4,7)$, $(8,1)$ and $(7,2)$.</p>
<p><b>First cut from left to right.</b> Sort them by the first number: $2, 4, 5, 7, 8, 9$. Take one from the middle, here $(7,2)$, and draw an upright line through it. Three cafés are on the left and two on the right.</p>
<p><b>Then cut each half the other way.</b> Now sort by the second number. On the left the middle one is $(5,4)$, and on the right it is $(9,6)$. Draw a level line through each. Then upright again, and so on, until every piece holds only one café.</p>
<table class="steps">
<thead><tr><th>level</th><th>cut</th><th>cafés on the lines</th></tr></thead>
<tbody>
<tr><td>1</td><td>upright</td><td>(7,2)</td></tr>
<tr><td>2</td><td>level</td><td>(5,4) &nbsp; (9,6)</td></tr>
<tr><td>3</td><td>upright</td><td>(2,3) &nbsp; (4,7) &nbsp; (8,1)</td></tr>
</tbody>
</table>
<p>Each cut halves what is left. So a million cafés need only $20$ levels.</p>

<h3 id="the-search">Where Is the Nearest One?</h3>
<p>You stand at $(9,2)$. Begin with the first line and always go to your own side first:</p>
<table class="steps">
<thead><tr><th>café</th><th>distance</th><th>best so far</th><th>go to</th></tr></thead>
<tbody>
<tr><td>(7,2)</td><td>2</td><td>2</td><td>right, because 9 &gt; 7</td></tr>
<tr><td>(9,6)</td><td>4</td><td>2</td><td>down, because 2 &lt; 6</td></tr>
<tr><td>(8,1)</td><td>1.4</td><td class="result">1.4</td><td>the end</td></tr>
</tbody>
</table>
<p><b>Now go back up, and ask at each line whether you must cross it.</b> The level line at $6$ is $4$ away. The best café is $1.4$ away, so nothing on the other side can be nearer. The upright line at $7$ is $2$ away. That is more than $1.4$, too. So you skip the whole left half.</p>
<p>You looked at three cafés out of six. With more of them you save much more. Here are $150$, and the search looks at only $10$:</p>
<img src="img/splits.svg" alt="150 points in a square with upright and level lines between them; the red point asks for its nearest neighbour, which is blue, and the dashed circle through it touches only a few pieces"/>
<p>The dashed circle is the best distance so far. You only have to look into pieces that it touches.</p>
<p><b>The three nearest?</b> Keep the best three, and compare each line with the third. <b>All in this window of the map?</b> Go into a half only if the window reaches into it.</p>

<h3 id="the-curse-of-dimensionality">When There Are Too Many Directions</h3>
<p>A café has two numbers. A colour has three. A picture described by a computer may have $500$. The idea works for any number of them. You cut by the first, the second, the third, and then begin again. But look what happens among $20{,}000$ random points:</p>
<table class="steps">
<thead><tr><th>numbers per point</th><th>points looked at</th></tr></thead>
<tbody>
<tr><td>2</td><td>22</td></tr>
<tr><td>4</td><td>72</td></tr>
<tr><td>8</td><td>903</td></tr>
<tr><td>16</td><td class="result">19,371</td></tr>
</tbody>
</table>
<p>With $16$ it looks at nearly all of them. Why? Two random points then differ a little in every direction, and all of that adds up. So everybody is far from everybody. But a line looks at only one direction, so it is always near. You have to cross every one of them.</p>
<p><b>This is called the curse of dimensionality.</b> As a rule, a tree like this helps up to about ten numbers.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Count the numbers that describe one point:</p>
<ul>
<li><b>A few hundred points.</b> Look at all of them. That is faster than you think.</li>
<li><b>Two or three numbers, points that stay.</b> Take this tree.</li>
<li><b>Points that come and go.</b> Put a grid over the map and keep a list for each square. Or build the tree again now and then. New points can be hung at the bottom, but the tree gets crooked.</li>
<li><b>Hundreds of numbers.</b> Give up the idea of the exactly nearest one. Take a method that finds a very near one, for example with groups from <a href="../k-means/index.html">k-means</a>, or make the lists shorter first with <a href="../johnson-lindenstrauss/index.html">random mixtures</a>.</li>
</ul>
<p><b>Don't compare roots.</b> The square of a distance is enough to see which is smaller, and it saves time.</p>
<p><b>The first distance must be good.</b> That is why you go to your own side first. Then most lines are far enough away when you come back to them.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>build(points, level) {
  if there are none: return nothing
  c <- level mod k           # which number to cut by
  sort points by number c
  m <- the one in the middle
  left  <- build(those before m, level + 1)
  right <- build(those after m, level + 1)
  return m with left and right
}

nearest(node, q) {            # best: so far
  if node is nothing: return
  if node is nearer to q than best: best <- node
  d <- q[c] - node[c]         # c as in build
  if d &lt; 0: own <- left, other <- right
  else:     own <- right, other <- left
  nearest(own, q)
  if d^2 &lt; distance^2 from q to best:
    nearest(other, q)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Move the mouse over the points, or tap. The nearest one is found at once, and the points that the search looked at are blue. Take $3{,}000$ points, and see how few of them it needs.</p>
'''
demo_js = ESC + r'''

let kdP = [], kdT = null, kdQ = [240, 160];
function kdNew(n) { kdP = Array.from({ length: n }, () => [10 + Math.random() * 460, 10 + Math.random() * 300]); kdT = kdBuild(kdP); kdDraw(); }
function kdDraw() {
    const visited = new Set(), res = kdNearestTrace(kdP, kdT, kdQ, visited);
    let svg = '<svg id="kdsvg" viewBox="0 0 480 320" width="480" style="max-width: 100%; cursor: crosshair;" xmlns="http://www.w3.org/2000/svg" aria-label="points with their k-d tree">';
    const lines = (node, x0, x1, y0, y1) => { if (!node) return; const p = kdP[node.i]; if (node.axis === 0) { svg += '<line x1="' + p[0] + '" y1="' + y0 + '" x2="' + p[0] + '" y2="' + y1 + '" stroke="#bbbbbb"/>'; lines(node.left, x0, p[0], y0, y1); lines(node.right, p[0], x1, y0, y1); } else { svg += '<line x1="' + x0 + '" y1="' + p[1] + '" x2="' + x1 + '" y2="' + p[1] + '" stroke="#bbbbbb"/>'; lines(node.left, x0, x1, y0, p[1]); lines(node.right, x0, x1, p[1], y1); } };
    lines(kdT, 0, 480, 0, 320);
    kdP.forEach((p, i) => svg += '<circle cx="' + p[0].toFixed(1) + '" cy="' + p[1].toFixed(1) + '" r="' + (i === res[0] ? 5 : 2.5) + '" fill="' + (i === res[0] ? 'red' : visited.has(i) ? '#2962ff' : 'currentColor') + '"/>');
    svg += '<circle cx="' + kdQ[0] + '" cy="' + kdQ[1] + '" r="' + Math.sqrt(res[1]).toFixed(1) + '" fill="none" stroke="red" stroke-dasharray="3,3"/><circle cx="' + kdQ[0] + '" cy="' + kdQ[1] + '" r="4" fill="darkorange"/>';
    document.getElementById('kdfig').innerHTML = svg + '</svg>';
    document.getElementById('kdnote').textContent = 'The search looked at ' + visited.size + ' of ' + kdP.length.toLocaleString('en-US') + ' points. The tree has ' + kdDepth(kdT) + ' levels.';
}
// the same search as kdNearest, also recording which nodes it visits
function kdNearestTrace(P, root, q, visited) {
    let best = -1, bd = Infinity;
    const go = node => { if (!node) return; visited.add(node.i); const d = sqd(P[node.i], q); if (d < bd) { bd = d; best = node.i; } const diff = q[node.axis] - P[node.i][node.axis]; go(diff < 0 ? node.left : node.right); if (diff * diff < bd) go(diff < 0 ? node.right : node.left); };
    go(root); return [best, bd];
}
function kdMove(ev) { const svg = document.getElementById('kdsvg'); if (!svg) return; const r = svg.getBoundingClientRect(); kdQ = [(ev.clientX - r.left) * 480 / r.width, (ev.clientY - r.top) * 320 / r.height]; kdDraw(); }
function kdInit() { const f = document.getElementById('kdfig'); f.addEventListener('click', kdMove); f.addEventListener('pointermove', ev => { if (ev.pointerType === 'mouse') kdMove(ev); }); kdNew(300); }
'''
demo_html = r'''
<div id="demo">
  <button onClick="kdNew(50)">50 points</button> <button onClick="kdNew(300)">300 points</button> <button onClick="kdNew(3000)">3,000 points</button>
  <div id="kdfig"></div>
  <p id="kdnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/361002.361007">Multidimensional Binary Search Trees Used for Associative Searching</a> - Bentley (1975), Communications of the ACM.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/355744.355745">An Algorithm for Finding Best Matches in Logarithmic Expected Time</a> - Friedman, Bentley and Finkel (1977), ACM Transactions on Mathematical Software.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/3-540-49257-7_15">When Is "Nearest Neighbor" Meaningful?</a> - Beyer, Goldstein, Ramakrishnan and Shaft (1999), ICDT.</li>',
]
page('kd-tree/index.html', 'k-d Trees', body, 'cores/kd-tree.js', demo_js, demo_html, 'kdInit();', further)
