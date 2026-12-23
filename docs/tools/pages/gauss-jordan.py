import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A coffee and a cake cost $7$. Two coffees and a cake cost $10$. Take
the first line away from the second, and you know that a coffee costs
$3$. You have just solved a system of equations by elimination, and
larger ones need nothing more.</p>
<p>Gauss-Jordan elimination solves a system of
linear equations $Ax = b$ by reducing the augmented matrix $[A \mid b]$
until the solution can be read off, in $O(n^3)$ operations. The same
reduction reports when there is no solution or infinitely many, gives
the rank of $A$, and computes inverses. Chinese mathematicians described
the method in <em>The Nine Chapters on the Mathematical Art</em> two
thousand years ago; circuit simulators, least squares and computer
graphics still rely on it. I'm fond of it because the algorithm is
exactly what one does by hand, done in the right order.</p>

<h3 id="eliminating-columns">Eliminating Columns</h3>
<p>Work column by column. Choose a <em>pivot</em> row with a nonzero
entry in the current column, swap it into place, and divide it so the
pivot becomes $1$. Then subtract multiples of it from every other row,
above and below, so the rest of the column becomes $0$. After the last
column, the left part is the identity (when $A$ is invertible) and the
right column is $x$. Here is
$$ 2x + y - z = 8, \quad -3x - y + 2z = -11, \quad -2x + y + 2z = -3: $$</p>
<img src="img/steps.svg" alt="the augmented matrix after each of three pivot columns, ending with x = 2, y = 3, z = -1" style="display: block; width: 95%; margin: 2em auto;"/>
<p>The solution is $x = 2$, $y = 3$, $z = -1$. Gaussian elimination
proper clears only below each pivot and then substitutes backwards,
which needs about half the operations; Gauss-Jordan clears the whole
column, which reads more simply and makes inversion direct.</p>

<h3 id="pivoting-and-rank">Pivoting and Rank</h3>
<p>In floating point, dividing by a tiny pivot magnifies rounding error.
Take $0.0001x + y = 1$ and $x + y = 2$ on a calculator that keeps three
digits. To remove $x$ from the second equation with the first, subtract
it $10{,}000$ times. That leaves $-9999y = -9998$, which three digits turn
into $y = 1$, and the first equation then says $x = 0$. The true values
are both very close to $1$. Start with the second equation instead, and
the same calculator finds $x = 1$ and $y = 1$.</p>
<p><em>Partial pivoting</em> picks, among the remaining rows, the one with
the largest entry in the column; the first column above took row $2$,
whose $|-3|$ is largest. It makes the method stable in practice, though
no pivoting rescues an ill-conditioned matrix. The $10 \times 10$
Hilbert matrix, with entries $1 / (i + j + 1)$, is invertible, yet
its last pivots fall below the demo code's tolerance of $10^{-9}$, so
the code reports infinitely many solutions; with the tolerance lowered
it finds one, off from the exact all-ones answer by $3.6 \times
10^{-4}$.</p>
<p>A column without a usable pivot is a free variable. If any row ends
up as $0 = c$ with $c \neq 0$, there is no solution; otherwise free
variables mean infinitely many, and the code sets them to $0$ to give
one. The number of pivots is the rank. Solving $300 \times 300$ random
dense systems took $19$ milliseconds in Node.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>gauss_jordan(M = [A | b]) {
  row <- 0
  for col in 0 .. n-1 {
    let p = the row >= row with the largest |M[p][col]|
    if M[p][col] is (nearly) 0 then continue       # free variable
    swap rows p and row; divide row by M[row][col]
    for every other row i: row_i <- row_i - M[i][col] * row_row
    where(col) <- row; row <- row + 1
  }
  if some row below 'row' has a nonzero last entry then no solution
  x(col) <- M[where(col)][n] for pivot columns, 0 for free ones
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter the augmented matrix, one equation per line,
with the right-hand side last.</p>
'''
demo_js = ESC + r'''

function gjRun() {
    const rows = document.getElementById('gjin').value.trim().split('\n').map(l => l.trim().split(/[\s,]+/).map(Number)).filter(r => r.length > 1 && r.every(Number.isFinite));
    const out = document.getElementById('gjout');
    if (!rows.length || rows.some(r => r.length !== rows[0].length)) { out.innerHTML = '<p>every line needs the same number of entries</p>'; return; }
    const A = rows.map(r => r.slice(0, -1)), b = rows.map(r => r[r.length - 1]), r = gaussJordan(A, b);
    const fmt = v => Math.abs(v - Math.round(v)) < 1e-9 ? String(Math.round(v)) : v.toPrecision(6);
    out.innerHTML = '<p>' + A.length + ' equations, ' + A[0].length + ' unknowns, rank ' + r.rank + '. ' +
        (r.status === 'none' ? '<b>No solution</b>: some row reduced to 0 = c with c ≠ 0.' : (r.status === 'unique' ? '<b>Unique solution</b>: ' : '<b>Infinitely many solutions</b>; one of them, with free variables set to 0: ') + r.x.map((v, i) => 'x' + (i + 1) + ' = ' + fmt(v)).join(', ')) + '</p>';
}
function gjExample(s) { document.getElementById('gjin').value = s; gjRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="gjin" rows="4" cols="40" oninput="gjRun()">2 1 -1 8
-3 -1 2 -11
-2 1 2 -3</textarea><br/>
  <button onClick="gjExample('1 2 3\n2 4 7')">No solution</button>
  <button onClick="gjExample('1 1 1 6\n0 1 2 8')">Infinitely many</button>
  <div id="gjout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Gaussian_elimination">Gaussian elimination</a> - Wikipedia, with its history and stability analysis.</li>',
 '<li><a href="../kahan-summation/index.html">Kahan Summation</a> - another place where the order of floating-point operations decides the error.</li>',
]
page('gauss-jordan/index.html', 'Gauss-Jordan Elimination', body, 'cores/gauss-jordan.js', demo_js, demo_html, 'gjRun();', further)
