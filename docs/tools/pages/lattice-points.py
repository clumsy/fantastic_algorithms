import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Your pocket money grows. On day $x$ you get $\frac{11}{8} x$ euros, but only whole euros, always rounded down. How much is it together after five days? You can add that up. And after a billion days?</p>
<p>A computer would need a billion additions. But there is a way that takes about ten steps, whatever the number of days.</p>
<p>You can also see it as a picture. Draw the line $y = \frac{11}{8} x$ on squared paper, and count the points of the grid below it. In the same way you can count the points in any shape with straight sides, even if the shape is as large as the solar system.</p>
<p>The method is more than two thousand years old. It is Euclid's, for the greatest common divisor, only that nobody told Euclid.</p>
<p>I like it because you turn the paper by a quarter, and half of the work is gone.</p>

<h3 id="five-days">Five Days</h3>
<p>First by hand, day by day:</p>
<table class="steps">
<thead><tr><th>day x</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead>
<tbody>
<tr><td>11x / 8</td><td>0</td><td>1.375</td><td>2.75</td><td>4.125</td><td>5.5</td></tr>
<tr><td>you get</td><td>0</td><td>1</td><td>2</td><td>4</td><td>5</td></tr>
</tbody>
</table>
<p>Together that is $12$. The rounding is the difficult part. Without it, one formula would do.</p>

<h3 id="the-floor-sum">Two Steps, Again and Again</h3>
<p><b>First take out the whole part.</b> $\frac{11}{8}$ is $1 + \frac38$. So on day $x$ you get $x$ euros for certain, and that makes $0 + 1 + 2 + 3 + 4 = 10$. For this sum there is a formula, so it costs one step, even for a billion days. What is left is $\frac38 x$, rounded down:</p>
<table class="steps">
<thead><tr><th>day x</th><th>0</th><th>1</th><th>2</th><th>3</th><th>4</th></tr></thead>
<tbody>
<tr><td>for certain</td><td>0</td><td>1</td><td>2</td><td>3</td><td>4</td></tr>
<tr><td>from 3x / 8</td><td>0</td><td>0</td><td>0</td><td class="result">1</td><td class="result">1</td></tr>
</tbody>
</table>
<p>$10 + 2 = 12$. Good.</p>
<p><b>Then turn the paper.</b> The line $\frac38 x$ is shallow. There are many days, but only a few rows of points. So count by rows and not by columns. Here is a larger example, with $\frac{5x + 3}{8}$ and eleven days:</p>
<img src="img/floor.svg" alt="points of a grid under a rising line; the numbers of points in the 11 columns are in red and add up to 34, and the numbers in the 6 rows are in green and also add up to 34"/>
<p>There are eleven red numbers, but only six green ones. Both add up to $34$, because they count the same points.</p>
<p><b>Seen from the side, the line is steep.</b> $\frac38$ has become $\frac83$. And from $\frac83 = 2 + \frac23$ you can take out a whole part again. Then turn the paper, and so on. The numbers go from $11, 8$ to $8, 3$ to $3, 2$ to $2, 1$. These are the steps of <a href="../extended-euclid/index.html">Euclid's algorithm</a>, and it is very quick. For a billion days and numbers with nine digits it takes fewer than $50$.</p>

<h3 id="pick-and-ehrhart">Points in a Triangle</h3>
<p>Now take a shape whose corners lie on the grid, such as the triangle $(0,0)$, $(4,0)$, $(4,3)$. How many points are inside?</p>
<p>Its area is $6$. On the border there are $4 + 3 + 1 = 8$ points. Georg Pick found in 1899 that this is enough to know:
$$\text{inside} = \text{area} - \frac{\text{border}}{2} + 1 = 6 - 4 + 1 = 3.$$</p>
<p>Check it. They are $(2,1)$, $(3,1)$ and $(3,2)$.</p>
<p><b>How do you count the border without walking along it?</b> From $(0,0)$ to $(4,3)$ you go $4$ to the right and $3$ up. The greatest common divisor of $4$ and $3$ is $1$, so there is no point in between. From $(0,0)$ to $(400, 300)$ it would be $100$ pieces.</p>
<p><b>Make the shape larger.</b> Twice as large, the triangle has $6 \cdot 4 + 4 \cdot 2 + 1 = 33$ points with its border. In general, $t$ times as large, it has $6t^2 + 4t + 1$. The first number is the area and the second is half of the border. Eugène Ehrhart showed in 1962 that this works for every such shape, and in three dimensions there is a similar formula.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Whenever something is counted or rounded in even steps:</p>
<ul>
<li><b>Very long sums with rounding.</b> Interest, fees or points that are rounded every day.</li>
<li><b>How many pairs?</b> Take $x$ apples for $3$ and $y$ pears for $5$ euros. How many ways are there to spend at most a million? These are the points in a triangle.</li>
<li><b>Mistakes in a drawing.</b> If you count the points in a shape and Pick's formula doesn't agree, a corner is wrong.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The numbers get huge.</b> The sum for a billion days has nineteen digits. Use a type for large whole numbers.</p>
<p><b>Pick needs corners on the grid.</b> If a corner lies between the points, the formula is wrong. Then count under each side with the method above, and add and subtract.</p>
<p><b>Is the line itself counted?</b> Here a point on the line counts, because $\frac{8}{8}$ rounded down is $1$. If you don't want it, subtract $1$ from the top of the fraction first.</p>
<p><b>Negative numbers.</b> Many programming languages round $-1.5$ to $-1$. Here it must be $-2$.</p>
<p>In books this is called a floor sum, and the points with whole coordinates are lattice points.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># sum of (a * x + b) / m, rounded down, for x &lt; n
pocket_money(n, m, a, b) {
  total <- 0
  repeat {
    # take out the whole parts
    total <- total + (a / m, down) * n * (n - 1) / 2
    total <- total + (b / m, down) * n
    a <- a mod m
    b <- b mod m
    top <- a * n + b
    if top &lt; m: return total
    # turn the paper
    n <- top / m, down
    b <- top mod m
    (a, m) <- (m, a)
  }
}

inside(shape) {
  border <- for each side gcd(across, up), added
  return area - border / 2 + 1
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Above, a sum with numbers as large as you like. For small ones the page also adds up day by day and compares. Below, enter the corners of a shape, and you get its area and its points.</p>
'''
demo_js = ESC + r'''

function lpFloor() {
    const out = document.getElementById('lpfout');
    try {
        const [n, m, a, b] = ['lpn', 'lpm', 'lpa', 'lpb'].map(id => BigInt(document.getElementById(id).value.trim()));
        if (n < 0n || m < 1n || a < 0n || b < 0n) throw new Error('n >= 0, m >= 1, a, b >= 0');
        let steps = 0, [N, M, A, Bb] = [n, m, a, b];
        for (;;) { steps++; if (A >= M) A %= M; if (Bb >= M) Bb %= M; const y = A * N + Bb; if (y < M) break; [N, Bb, M, A] = [y / M, y % M, A, M]; }
        const r = floorSum(n, m, a, b);
        out.textContent = 'Together ' + r + ', after turning the paper ' + steps + ' times.' + (n <= 200000n ? (floorSumNaive(n, m, a, b) === r ? ' Added up day by day it is the same.' : ' Added up day by day it is NOT the same.') : '');
    } catch (e) { out.textContent = String(e.message || e); }
}
function lpPick() {
    const out = document.getElementById('lppout');
    try {
        const P = document.getElementById('lpp').value.split(/[;\n]+/).map(s => s.trim()).filter(Boolean).map(s => s.split(/[\s,]+/).map(v => BigInt(v)));
        if (P.length < 3 || P.some(p => p.length !== 2)) throw new Error('at least three corners, written x, y; x, y; ...');
        const k = pick(P);
        out.innerHTML = 'Area ' + (k.area2 % 2n ? k.area2 / 2n + '.5' : k.area2 / 2n) + ', ' + k.boundary + ' points on the border, ' + k.interior + ' inside. Made t times as large it has ' + (k.area2 % 2n ? k.area2 + '/2' : k.area2 / 2n) + ' t<sup>2</sup> + ' + (k.boundary % 2n ? k.boundary + '/2' : k.boundary / 2n) + ' t + 1 points: ' + [1, 2, 3, 10].map(t => 't = ' + t + ': ' + ehrhart(P, t)).join(', ') + '.';
    } catch (e) { out.textContent = String(e.message || e); }
}
'''
demo_html = r'''
<div id="demo">
  <p><label>days <input id="lpn" value="1000000000000000000" size="20" /></label> <label>divide by <input id="lpm" value="999999937" size="11" /></label> <label>times <input id="lpa" value="123456789" size="11" /></label> <label>plus <input id="lpb" value="42" size="6" /></label> <button onClick="lpFloor()">Add up</button></p>
  <p id="lpfout"></p>
  <p><label>corners <input id="lpp" value="0, 0; 4, 0; 4, 3" size="36" /></label> <button onClick="lpPick()">Count</button></p>
  <p id="lppout"></p>
</div>'''
further = [
 '<li>Geometrisches zur Zahlenlehre - Georg Pick (1899), the theorem.</li>',
 '<li>Sur les polyèdres rationnels homothétiques à n dimensions - Eugène Ehrhart, Comptes rendus 254 (1962).</li>',
 '<li><a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a> - the same recursion on a pair of numbers.</li>',
]
page('lattice-points/index.html', 'Counting Lattice Points: Floor Sums, Pick and Ehrhart', body, 'cores/lattice-points.js', demo_js, demo_html, 'lpFloor(); lpPick();', further)
