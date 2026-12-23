import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How many points with whole coordinates lie under a line that runs across
a billion columns? Counting column by column takes a billion steps. The
answer comes after a few dozen, from an algorithm that is more than two
thousand years old.</p>
<p>This post describes how to count lattice points, the points with
integer coordinates, in regions too large to visit: under a line, inside
a polygon, inside a polygon blown up by a factor $t$. The workhorse is the
<em>floor sum</em> $\sum_{x=0}^{n-1} \lfloor (ax + b)/m \rfloor$, which
counts the lattice points under a line and takes $O(\log m)$ steps by a
recursion that is Euclid's algorithm on the slope, however large $n$ is.</p>
<p>Around it sit two theorems: Pick's (1899), which gives the area of a
lattice polygon from its points, $A = I + B/2 - 1$, and Ehrhart's
(1962), which says the number of lattice points in the polygon scaled by
$t$ is the polynomial $A t^2 + (B/2) t + 1$.</p>
<p>Number theory uses floor
sums for Dedekind sums and counting under curves, competitive
programming for problems with $n$ up to $10^{18}$, and <a href="../polygon-area/index.html">Polygon Area and Point in Polygon</a> uses Pick's
theorem for small polygons.</p>
<p>I like it because counting points under a
line turns out to be the same computation as finding a gcd.</p>

<h3 id="the-floor-sum">The Floor Sum</h3>
<p>$\lfloor (ax + b)/m \rfloor$ is the number of lattice points in column
$x$ strictly above the axis and on or below the line $y = (ax + b)/m$, so
the floor sum counts all of them for $0 \le x < n$. Two reductions keep the
numbers small. If $a \ge m$, each column gets $\lfloor a/m \rfloor x$ extra
points, contributing $\lfloor a/m \rfloor \cdot n(n-1)/2$, and $a$ becomes
$a \bmod m$; the same for $b$, contributing $\lfloor b/m \rfloor \cdot n$.
Now $a, b < m$, the line is shallow, and its top is at height
$y_{\max} = \lfloor (an + b)/m \rfloor$.</p>
<p>Take $y = 11x/8$ for $x = 0, \dots, 4$. Since $11 = 8 + 3$, every column
$x$ has $x$ points for certain, $0 + 1 + 2 + 3 + 4 = 10$ in all. What is
left is the line $y = 3x/8$, which adds one point each in columns $3$ and
$4$. That makes $12$.</p>
<p>The trick is to count the same points by rows instead of columns.
Swapping the axes turns the line of slope $a/m$ into one of slope
$m/a$, and the count becomes a floor sum with $n' = y_{\max}$, the
modulus $a$ and the slope $m$: from $(a, m)$ to $(m \bmod a, a)$ after
the next reduction, exactly the step of Euclid's algorithm. So the
recursion has $O(\log m)$ levels.</p>
<img src="img/floor.svg" alt="lattice points under the line y = (5x + 3) / 8 for x from 0 to 10, counted per column in red (0, 1, 1, 2, 2, 3, 4, 4, 5, 6, 6) and per row in green (10, 8, 6, 5, 3, 2), both adding up to 34" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="pick-and-ehrhart">Pick and Ehrhart</h3>
<p>For a polygon with integer corners, twice its area is an integer from
the shoelace formula, and the number $B$ of lattice points on its boundary
is the sum over edges of $\gcd(|\Delta x|, |\Delta y|)$. Pick's theorem
then gives the interior count, $I = A - B/2 + 1$, with no search at all.
Scaling the polygon by an integer $t$ multiplies the area by $t^2$ and the
boundary count by $t$, so $t P$ contains $A t^2 + (B/2) t + 1$ points:
that is the Ehrhart polynomial of the polygon, and in higher dimensions
it remains a polynomial but no longer has such a simple form. Regions
bounded by lines that are not lattice segments, such as a triangle under a
line with rational slope, need the floor sum instead. The tests check
the floor sum against brute force, Pick and Ehrhart against counting the
points of $400$ random lattice polygons, and triangles with $18$-digit
sides against Pick through the floor sum.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>floor_sum(n, m, a, b) {                 # sum over x < n of floor((a * x + b) / m)
  ans <- 0
  loop {
    if a >= m: ans += (n - 1) * n / 2 * (a div m); a <- a mod m
    if b >= m: ans += n * (b div m);         b <- b mod m
    y <- a * n + b
    if y < m: return ans
    (n, b, m, a) <- (y div m, y mod m, a, m)       # count by rows: swap the roles
  }
}
pick(P): A <- |shoelace| / 2; B <- sum of gcd(|dx|, |dy|) over edges; I <- A - B / 2 + 1
</code></pre>

<h3 id="demo">Demo</h3>
<p>Enter the parameters of a floor sum, as large as you like, and compare
with the direct sum where it is small enough; or enter a lattice polygon to
get its area, boundary and interior counts and its Ehrhart polynomial.</p>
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
        out.textContent = 'sum over x < ' + n + ' of floor((' + a + ' x + ' + b + ') / ' + m + ') = ' + r + ', in ' + steps + ' rounds' + (n <= 200000n ? '; the direct sum agrees: ' + (floorSumNaive(n, m, a, b) === r) : '');
    } catch (e) { out.textContent = String(e.message || e); }
}
function lpPick() {
    const out = document.getElementById('lppout');
    try {
        const P = document.getElementById('lpp').value.split(/[;\n]+/).map(s => s.trim()).filter(Boolean).map(s => s.split(/[\s,]+/).map(v => BigInt(v)));
        if (P.length < 3 || P.some(p => p.length !== 2)) throw new Error('at least three corners, written x, y; x, y; ...');
        const k = pick(P);
        out.innerHTML = 'area ' + (k.area2 % 2n ? k.area2 / 2n + '.5' : k.area2 / 2n) + ', ' + k.boundary + ' points on the boundary, ' + k.interior + ' inside. Scaled by t it holds ' + (k.area2 % 2n ? k.area2 + '/2' : k.area2 / 2n) + ' t<sup>2</sup> + ' + (k.boundary % 2n ? k.boundary + '/2' : k.boundary / 2n) + ' t + 1 points: ' + [1, 2, 3, 10].map(t => 't = ' + t + ': ' + ehrhart(P, t)).join(', ') + '.';
    } catch (e) { out.textContent = String(e.message || e); }
}
'''
demo_html = r'''
<div id="demo">
  <p>floor sum: <label>n <input id="lpn" value="1000000000000000000" size="20" /></label> <label>m <input id="lpm" value="999999937" size="11" /></label> <label>a <input id="lpa" value="123456789" size="11" /></label> <label>b <input id="lpb" value="42" size="6" /></label> <button onClick="lpFloor()">Sum</button></p>
  <p id="lpfout"></p>
  <p><label>lattice polygon <input id="lpp" value="0, 0; 1000000007, 3; 5, 999999999" size="36" /></label> <button onClick="lpPick()">Count</button></p>
  <p id="lppout"></p>
</div>'''
further = [
 '<li>Geometrisches zur Zahlenlehre - Georg Pick (1899), the theorem.</li>',
 '<li>Sur les polyèdres rationnels homothétiques à n dimensions - Eugène Ehrhart, Comptes rendus 254 (1962).</li>',
 '<li><a href="../extended-euclid/index.html">Extended Euclidean Algorithm</a> - the same recursion on a pair of numbers.</li>',
]
page('lattice-points/index.html', 'Counting Lattice Points: Floor Sums, Pick and Ehrhart', body, 'cores/lattice-points.js', demo_js, demo_html, 'lpFloor(); lpPick();', further)
