import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A robot drives through a restaurant. It mustn't bump into any table. That is hard to work out, because the robot itself has a shape. Sometimes its corner is in the way, sometimes its side.</p>
<p>A dot would be so much easier. A dot either lies on the table or it doesn't. So we play a trick. <b>We shrink the robot to a dot and make every table larger instead.</b> Then only the dot has to stay off the large tables, and the result is the same.</p>
<p>How large does the table have to be, and what shape does it get? That is easier than you would think. You only have to sort the sides of both.</p>
<p>In computer games it is used to see whether two things touch, and in factories to plan the way of a robot arm.</p>
<p>I like it because two shapes can be added like two numbers.</p>

<h3 id="two-boxes">A Table and a Box</h3>
<p>Let the table be $3$ wide and $1$ deep. The robot is a box, $1$ wide and $2$ deep. As its dot we take its upper right corner.</p>
<p>Where mustn't the dot be? If it is above the table, the box hangs down from it. So it must be at least $2$ above the table. To the right it must be at least $1$ away. On the other two sides it may come right up to the edge. So the table grows by $1$ to the right and by $2$ upwards. It is now $4$ wide and $3$ deep.</p>
<p>That is simply $3 + 1$ and $1 + 2$. <b>The sides have been added up.</b> And that isn't only so for boxes.</p>

<h3 id="merging-edges">A Table with Three Corners</h3>
<p>Now the table is a triangle, and the robot a square with sides of length $2$. Go once around each of them, always to the left, and write down each side as an arrow. How far does it go to the right, and how far up?</p>
<ul>
<li><b>Table:</b> (4, 1), then (−3, 2), then (−1, −3)</li>
<li><b>Robot:</b> (2, 0), then (0, 2), then (−2, 0), then (0, −2)</li>
</ul>
<p>Put all seven arrows in order of their direction. Begin with the one that points straight to the right, and turn to the left. Then put one behind the other:</p>
<table class="steps words">
<thead><tr><th>arrow</th><th>from</th><th>you are at</th></tr></thead>
<tbody>
<tr><td></td><td></td><td>(0, 0)</td></tr>
<tr><td>(2, 0)</td><td>robot</td><td>(2, 0)</td></tr>
<tr><td>(4, 1)</td><td>table</td><td>(6, 1)</td></tr>
<tr><td>(0, 2)</td><td>robot</td><td>(6, 3)</td></tr>
<tr><td>(−3, 2)</td><td>table</td><td>(3, 5)</td></tr>
<tr><td>(−2, 0)</td><td>robot</td><td>(1, 5)</td></tr>
<tr><td>(−1, −3)</td><td>table</td><td>(0, 2)</td></tr>
<tr><td>(0, −2)</td><td>robot</td><td class="result">(0, 0)</td></tr>
</tbody>
</table>
<p>You are back where you began, and you have walked around the large table. It has seven corners:</p>
<img src="img/sum.svg" alt="on the left the blue triangle and the orange square; on the right the large shape with seven sides, three of them blue and four orange, with the triangle inside and the square drawn dashed at its corners"/>
<p>Both lists are in order already, because if you walk around a shape without dents, you always turn to the same side. So you only have to push the two lists together, as with two sorted piles of cards. With a hundred corners each that is two hundred steps.</p>

<h3 id="why-it-works">Why Is That Right?</h3>
<p>Push the square along the outside of the triangle, so that it always just touches. Along a side of the triangle the square slides, and its dot draws a line that is just as long. At a corner of the triangle the square turns around it, and the dot draws one or more sides of the square. So each side turns up exactly once, and always when its direction has its turn.</p>

<h3 id="collisions">Do Two Things Touch?</h3>
<p>In a game you often want to know just that. The two shapes share a point if you can get from one to the other without going anywhere, so if the difference is $0$. Turn the one shape by half a turn, add the two as above, and look whether the zero point lies inside the result. If it does, they touch.</p>
<p>And if not? Then the distance from the zero point to the edge tells you how far they are apart. It also tells you in which direction to push them if they overlap.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what the shapes look like:</p>
<ul>
<li><b>Two shapes without dents.</b> Take this.</li>
<li><b>Two circles.</b> Then just add the radii.</li>
<li><b>Shapes with dents.</b> Cut them into pieces without dents first, and add each with each. That can get a lot.</li>
<li><b>Only the question whether two large shapes touch.</b> Then you needn't build the whole sum. Games feel their way to the zero point with only a few corners. The method is called GJK.</li>
<li><b>You need the shape that is left when two overlap.</b> See <a href="../polygon-operations/index.html">cutting shapes</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Begin in the right place.</b> Take the lowest corner of each shape, and if there are two, the one further to the left. Otherwise the order of the directions begins somewhere in the middle.</p>
<p><b>Go around both in the same direction.</b> If one goes to the left and the other to the right, nonsense comes out.</p>
<p><b>Two sides in the same direction</b> become a single long one. Take both at once, or there will be a corner that isn't one.</p>
<p><b>The robot mustn't turn.</b> If it can, the large table looks different for each position.</p>
<p>In books this is called the Minkowski sum, after Hermann Minkowski, who studied such shapes around 1900.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>add(P, Q) {            # no dents, both to the left
  begin with the lowest corner of each
  i <- 0
  j <- 0
  while there are sides left in P or Q {
    put down the corner P[i] + Q[j]
    u <- the next side of P
    v <- the next side of Q
    t <- u.right * v.up - u.up * v.right
    if t >= 0: i <- i + 1     # u comes first
    if t &lt;= 0: j <- j + 1     # v comes first
  }
}

touch(P, Q) {
  R <- add(P, Q turned by half a turn)
  return is the zero point inside R
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>On the left are a blue table and an orange robot. Drag their corners. On the right the robot has become the black dot, and the table has grown. Push the robot onto the table. What does the dot do?</p>
'''
demo_js = ESC + r'''

let mkPts = [];
function mkDraw() {
    const P = convexHull(mkPts.slice(0, 4)), Q = convexHull(mkPts.slice(4)), poly = (A, col, fill, f = p => p) => '<polygon points="' + A.map(p => f(p).map(v => v.toFixed(1)).join(',')).join(' ') + '" fill="' + fill + '" fill-opacity="0.25" stroke="' + col + '" stroke-width="2"/>';
    const hit = P.length > 2 && Q.length > 2 && collide(P, Q);
    let svg = '<svg viewBox="0 0 480 280" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="a table and a robot, and the large table with a dot; drag the corners">';
    svg += '<rect x="0" y="0" width="260" height="280" fill="none" stroke="#999999" stroke-opacity="0.3"/>';
    if (P.length > 2) svg += poly(P, 'blue', 'blue');
    if (Q.length > 2) svg += poly(Q, 'darkorange', 'darkorange');
    // the difference, scaled by a half around the right panel's centre (screen y is down, so negate both axes the same way)
    if (P.length > 2 && Q.length > 2) {
        const D = minkowski(P, negate(Q)), f = ([x, y]) => [370 + x / 2, 140 + y / 2];
        svg += poly(D, hit ? 'darkorange' : 'blue', hit ? 'darkorange' : 'blue', f);
    }
    svg += '<circle cx="370" cy="140" r="4" fill="black"/><text x="376" y="136" font-size="13" fill="gray">robot</text>';
    svg += '<text x="370" y="270" text-anchor="middle" font-size="13" fill="gray">drawn half as large</text>';
    mkPts.forEach(([x, y], i) => svg += '<circle data-i="' + i + '" cx="' + x + '" cy="' + y + '" r="6" fill="white" stroke="' + (i < 4 ? 'blue' : 'darkorange') + '" stroke-width="1.5" style="cursor: grab;"/>');
    document.getElementById('mkfig').innerHTML = svg + '</svg>';
    document.getElementById('mknote').textContent = 'The table has ' + P.length + ' corners and the robot ' + Q.length + '. The large table has ' + (P.length > 2 && Q.length > 2 ? minkowski(P, negate(Q)).length : 0) + '. ' + (hit ? 'The dot is on it, so the robot has bumped into the table.' : 'The dot isn’t on it, so they don’t touch.');
}
function mkInit() {
    mkPts.push([40, 60], [150, 50], [120, 150], [60, 140], [150, 160], [230, 170], [220, 250], [140, 240]);
    editable(document.getElementById('mkfig'), { points: mkPts, onChange: mkDraw });
    mkDraw();
}
'''
demo_html = r'''
<script src="../livefig.js"></script>
<div id="demo">
  <div id="mkfig"></div>
  <p id="mknote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1109/56.2083">A Fast Procedure for Computing the Distance Between Complex Objects in Three-Dimensional Space</a> - Gilbert, Johnson and Keerthi (1988), GJK, which searches the Minkowski difference.</li>',
 '<li><a href="../convex-hull/index.html">Convex Hull by Monotone Chain</a> - the hull of the sum of all pairs, which the merge computes directly.</li>',
]
page('minkowski-sum/index.html', 'Minkowski Sums of Convex Polygons', body, 'cores/minkowski-sum.js', demo_js, demo_html, 'mkInit();', further)
