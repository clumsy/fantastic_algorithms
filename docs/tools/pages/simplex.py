import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A workshop makes doors and windows. A door earns $3$ and a window $5$,
and both need time on machines that are only free for so many hours. What
should it make? With two products you can draw the answer. With two
thousand you need a method.</p>
<p>The simplex method solves such linear programs:
maximise a linear function $c^\top x$ of $n$ variables subject to $m$
linear inequalities $Ax \le b$ and $x \ge 0$. Diets, production plans,
flows, schedules, the relaxations behind integer programming solvers
and much of operations research come down to this. Dantzig invented it
in 1947 to plan for the US Air Force. Its worst case is exponential, and
yet in practice it takes a number of steps roughly linear in $m$, so it
is still the method most solvers use first, alongside the polynomial
interior point methods. I like it because a geometric idea, walk along
the edges of a polytope uphill, becomes a few lines of row operations on
a table.</p>

<h3 id="vertices-and-edges">Vertices and Edges</h3>
<p>The feasible region, the points satisfying all the constraints, is a
convex polytope, and a linear function over it is maximised at a vertex
(or along a whole face that contains one). A vertex is where $n$ of the
$m + n$ constraints hold with equality. The simplex method starts at a
vertex and moves along an edge to a neighbouring vertex with a higher
objective value, until no edge goes uphill. Because the region is convex
and the objective linear, a vertex with no improving edge is a global
optimum. For maximising $3x + 5y$ subject to $x \le 4$, $2y \le 12$,
$3x + 2y \le 18$, the walk starts at the origin. Which edge it takes
first depends on the pivoting rule:</p>
<img src="img/polygon.svg" alt="a five-sided feasible region with corners (0,0), (4,0), (4,3), (2,6) and (0,6); Bland's rule walks (0,0) to (4,0) to (4,3) to (2,6), the largest coefficient rule walks (0,0) to (0,6) to (2,6)" style="display: block; width: 60%; margin: 2em auto;"/>

<p>The five corners are worth $0$, $12$, $27$, $36$ and $30$, going round
from the origin. The short walk climbs from $0$ to $30$ to $36$. At
$(2, 6)$ both neighbours are worth less, so it stops, and $36$ is the
best there is.</p>

<h3 id="the-tableau">The Tableau</h3>
<p>Add a slack variable $s_i \ge 0$ to each inequality to make it an
equation, $a_i^\top x + s_i = b_i$. When $b \ge 0$, setting $x = 0$
and $s = b$ is a vertex. The variables are split into $m$ <em>basic</em>
ones, which the equations determine, and $n$ <em>nonbasic</em> ones, held
at zero. The tableau stores the equations solved for the basic variables,
and a row of <em>reduced costs</em>: how much the objective gains per
unit of each nonbasic variable raised from zero.</p>
<p>A <em>pivot</em> picks an entering variable with a positive reduced
cost and raises it until the first basic variable hits zero. That one
leaves the basis: the ratio test takes the row with the smallest
$b_i / a_{ie}$ over rows with $a_{ie} > 0$. If no row limits it, the
objective grows without bound. Then Gauss-Jordan elimination on the
pivot column rewrites every row, including the reduced costs, in terms of
the new basis. This is one step along one edge, $O(mn)$ arithmetic.
When no reduced cost is positive, the vertex is optimal.</p>

<p>In the example, raise $y$ from zero and keep $x = 0$. The constraint
$2y \le 12$ lets it go up to $6$, and $3x + 2y \le 18$ up to $9$. The $6$
comes first. So $y$ enters with the value $6$, and the slack of
$2y \le 12$, now zero, leaves. The walk has gone from $(0, 0)$ to
$(0, 6)$.</p>

<h3 id="cycling-and-blands-rule">Cycling and Bland's Rule</h3>
<p>Dantzig's rule enters the variable with the largest reduced cost. It
usually does well, but at a <em>degenerate</em> vertex, where more than
$n$ constraints are tight, a pivot can move zero distance: the basis
changes, the point doesn't. A sequence of such pivots can come back to
a basis it has seen, and then it loops forever. Beale's example of 1955,
with four variables and three constraints, cycles after six pivots.
Bland's rule (1977) prevents this: among the improving variables enter
the one with the lowest index, and break ties in the ratio test by the
lowest index as well. The proof looks at the largest-index variable that
enters and leaves during a supposed cycle and derives a contradiction
from the reduced costs at those two moments.</p>
<p>Neither rule is polynomial. On the Klee-Minty cube of 1972, a squashed
$d$-dimensional cube, Dantzig's rule visits all $2^d$ vertices. Bland's
rule does little better there, 177 pivots for $d = 10$, and similar
constructions defeat every known deterministic rule. Spielman
and Teng showed in 2001 that a slightly perturbed input takes polynomial
time on average, which explains why the worst case doesn't show up in
practice. Linear programs can be solved in polynomial time, by the
ellipsoid method of 1979 and by Karmarkar's interior point method of
1984, but not, as far as anyone knows, by a simplex method.</p>

<h3 id="finding-a-first-vertex">Finding a First Vertex</h3>
<p>If some $b_i$ is negative, the origin isn't feasible and there is no
vertex to start from. Phase 1 solves an auxiliary problem that has one:
subtract a new variable $x_0 \ge 0$ from every constraint,
$a_i^\top x - x_0 \le b_i$, and maximise $-x_0$. One pivot, entering
$x_0$ in the row of the most negative $b_i$, makes every right-hand
side non-negative. If the optimum is $x_0 = 0$, its vertex is a feasible
vertex of the original problem, and phase 2 continues from there with the
real objective. If it is below zero, the problem is infeasible.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>simplex(A, b, c) {
  tableau <- [A | I | b], basis <- the slacks
  if min(b) < 0 {                        # phase 1
    add the column x0 = -1 in every row; pivot x0 in at the row of min(b)
    run(maximise -x0)
    if x0 > 0: return infeasible
  }
  return run(maximise c.x)               # phase 2
}

run(objective) {
  loop {
    e <- the lowest-index column with a positive reduced cost      # Bland
    if none: return optimal
    r <- the row with the smallest b[r] / T[r][e] over T[r][e] > 0,
         ties to the lowest-index basic variable
    if none: return unbounded
    pivot on (r, e): divide row r by T[r][e], eliminate column e elsewhere
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Step through the pivots. For two variables the figure shows the
feasible region and the current point; in phase 1 that point can lie
outside it. The tableau below has a row per basic variable and the
reduced costs at the bottom, with the pivot in red. Beale's example
cycles under the largest coefficient rule. On the Klee-Minty cube the
largest coefficient rule visits every one of the $2^d$ vertices.</p>
'''
demo_js = ESC + r'''

const SX_CODE = ['start at x = 0, the slacks basic', 'phase 1: x0 enters at the most negative b', 'enter: a column with a positive reduced cost', 'leave: the smallest ratio b_i / a_ie; pivot', 'no positive reduced cost: optimal', 'no row limits it: unbounded', 'a basis repeats: cycling', 'phase 1 ends above zero: infeasible'];
let sxPlayer = null, sxLP = null;
const sxNum = v => { const r = Math.round(v * 1000) / 1000; return Math.abs(r) < 1e-9 ? '0' : String(r); };
function sxName(j) { const n = sxLP.c.length, m = sxLP.b.length; return j < n ? 'x' + (j + 1) : j < n + m ? 's' + (j - n + 1) : 'x0'; }
function sxRegion() {                       // the feasible polygon of a 2-variable LP, clipped to the view
    const { A, b } = sxLP, B = sxLP.box;
    let P = [[0, 0], [B, 0], [B, B], [0, B]];
    A.forEach((row, i) => {
        const val = p => row[0] * p[0] + row[1] * p[1] - b[i], Q = [];
        P.forEach((p, k) => { const q = P[(k + 1) % P.length], vp = val(p), vq = val(q);
            if (vp <= 1e-12) Q.push(p);
            if ((vp < -1e-12 && vq > 1e-12) || (vp > 1e-12 && vq < -1e-12)) { const t = vp / (vp - vq); Q.push([p[0] + t * (q[0] - p[0]), p[1] + t * (q[1] - p[1])]); } });
        P = Q;
    });
    return P;
}
function sxDraw(f) {
    let html = '';
    if (sxLP.c.length === 2) {
        const B = sxLP.box, S = 280 / B, X = v => 40 + v * S, Y = v => 300 - v * S;
        let svg = '<svg viewBox="0 0 360 330" width="360" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the feasible region and the current point">';
        svg += '<line x1="40" y1="300" x2="' + X(B) + '" y2="300" stroke="#999999"/><line x1="40" y1="300" x2="40" y2="' + Y(B) + '" stroke="#999999"/>';
        svg += '<text x="' + X(B) + '" y="318" text-anchor="end" font-size="11" fill="gray">' + B + '</text><text x="34" y="' + (Y(B) + 10) + '" text-anchor="end" font-size="11" fill="gray">' + B + '</text>';
        const R = sxRegion();
        if (R.length > 2) svg += '<polygon points="' + R.map(p => X(p[0]) + ',' + Y(p[1])).join(' ') + '" fill="#dde6ff" stroke="blue" stroke-width="1.2"/>';
        if (f.path.length > 1) svg += '<polyline points="' + f.path.map(p => X(p[0]) + ',' + Y(p[1])).join(' ') + '" fill="none" stroke="red" stroke-width="1.8"/>';
        const p = f.path[f.path.length - 1];
        svg += '<circle cx="' + X(p[0]) + '" cy="' + Y(p[1]) + '" r="5" fill="red"/>';
        html += svg + '</svg>';
    }
    if (f.T) {
        const n = sxLP.c.length, m = sxLP.b.length, cols = [...Array(n + m).keys()];
        if (f.phase === 1) cols.push(n + m);
        let t = '<table class="sxtab"><tr><th></th>' + cols.map(j => '<th>' + sxName(j) + '</th>').join('') + '<th>b</th></tr>';
        f.T.forEach((row, i) => t += '<tr><th>' + sxName(f.basis[i]) + '</th>' + cols.map(j => '<td' + (i === f.pr && j === f.pc ? ' style="color: red; font-weight: bold;"' : '') + '>' + sxNum(row[j]) + '</td>').join('') + '<td>' + sxNum(row[row.length - 1]) + '</td></tr>');
        t += '<tr><th>' + (f.phase === 1 ? '-x0' : 'c') + '</th>' + cols.map(j => '<td>' + sxNum(f.Z[j]) + '</td>').join('') + '<td>' + sxNum(f.Z[f.Z.length - 1]) + '</td></tr></table>';
        html += t;
    }
    return html;
}
function sxLoad(lp) {
    sxLP = lp;
    const { A, b, c } = lp, n = c.length, m = b.length, N = n + m + 1;
    const T0 = A.map((row, i) => { const t = new Array(N + 1).fill(0); row.forEach((v, j) => t[j] = v); t[n + i] = 1; t[n + m] = -1; t[N] = b[i]; return t; });
    const Z0 = new Array(N + 1).fill(0); c.forEach((v, j) => Z0[j] = v);
    const rule = document.getElementById('sxrule').value, path = [new Array(n).fill(0)];
    const frames = [{ line: 0, path: path.slice(), T: T0, Z: Z0, basis: A.map((_, i) => n + i), phase: Math.min(...b) < 0 ? 1 : 2, note: 'start at the origin' + (Math.min(...b) < 0 ? ', which is not feasible: some b is negative' : ', a vertex because b >= 0') }];
    let k = 0;
    const res = simplex(A, b, c, { rule, maxSteps: 2000, onStep: st => {
        k++; path.push(st.x);
        const pc = st.enter, pr = st.basis.indexOf(st.enter);
        frames.push({ line: st.enter === n + m && st.phase === 1 && k === 1 ? 1 : 3, path: path.slice(), T: st.T, Z: st.Z, basis: st.basis, phase: st.phase, pr, pc,
            note: 'pivot ' + k + ' (phase ' + st.phase + '): ' + sxName(st.enter) + ' enters, ' + sxName(st.leave) + ' leaves; x = (' + st.x.map(sxNum).join(', ') + '), ' + (st.phase === 1 ? '-x0' : 'objective') + ' = ' + sxNum(st.value) }); } });
    const last = frames[frames.length - 1], end = { ...last, pr: -1, pc: -1 };
    if (res.status === 'optimal') Object.assign(end, { line: 4, note: 'optimal after ' + res.steps + ' pivots: x = (' + res.x.map(sxNum).join(', ') + '), objective ' + sxNum(res.value) });
    else if (res.status === 'unbounded') Object.assign(end, { line: 5, note: 'unbounded: the objective grows without limit along an edge (' + res.steps + ' pivots)' });
    else if (res.status === 'cycled') Object.assign(end, { line: 6, note: 'cycling: pivot ' + res.steps + ' returns to a basis seen before, and this rule would loop forever' });
    else Object.assign(end, { line: 7, note: 'infeasible: no point satisfies every constraint (' + res.steps + ' pivots)' });
    frames.push(end);
    if (!sxPlayer) sxPlayer = new Player(document.getElementById('sxplayer'), { code: SX_CODE, frames: [], draw: sxDraw });
    sxPlayer.load(frames);
    sxPlayer.go(1e9);
}
function sxTextbook() { sxLoad({ A: [[1, 0], [0, 2], [3, 2]], b: [4, 12, 18], c: [3, 5], box: 8 }); }
function sxRandom() {
    // a few random constraints, one of them x + y >= k so that phase 1 has work to do
    for (;;) {
        const A = [], b = [], k = 2 + Math.floor(Math.random() * 4);
        A.push([-1, -1]); b.push(-k);
        for (let i = 0; i < 3; i++) { const p = 1 + Math.floor(Math.random() * 4), q = 1 + Math.floor(Math.random() * 4); A.push([p, q]); b.push(p * q * (3 + Math.floor(Math.random() * 5))); }
        const c = [1 + Math.floor(Math.random() * 5), 1 + Math.floor(Math.random() * 5)];
        const bx = Math.min(...A.slice(1).map((r, i) => b[i + 1] / r[0])), by = Math.min(...A.slice(1).map((r, i) => b[i + 1] / r[1]));
        if (simplex(A, b, c).status === 'optimal') return sxLoad({ A, b, c, box: Math.ceil(Math.max(bx, by, k)) + 1 });
    }
}
function sxBeale() { sxLoad({ A: [[0.25, -8, -1, 9], [0.5, -12, -0.5, 3], [0, 0, 1, 0]], b: [0, 0, 1], c: [0.75, -20, 0.5, -6] }); }
function sxKleeMinty() {
    const d = +document.getElementById('sxd').value;
    sxLoad({ A: Array.from({ length: d }, (_, i) => Array.from({ length: d }, (_, j) => j < i ? 2 ** (i - j + 1) : j === i ? 1 : 0)),
             b: Array.from({ length: d }, (_, i) => 5 ** (i + 1)), c: Array.from({ length: d }, (_, j) => 2 ** (d - 1 - j)), ...(d === 2 ? { box: 26 } : {}) });
}
function sxReload() { if (sxLP) sxLoad(sxLP); }
'''
demo_html = r'''
<script src="../player.js"></script>
<style>.sxtab { border-collapse: collapse; margin: 0.5em 0; font-size: 0.85em; } .sxtab td, .sxtab th { padding: 0.15em 0.5em; text-align: right; } .sxtab tr:last-child td, .sxtab tr:last-child th { border-top: 1px solid currentColor; }</style>
<div id="demo">
  <label>rule <select id="sxrule" onchange="sxReload()"><option value="bland" selected>Bland's</option><option value="largest">largest coefficient</option></select></label>
  <button onClick="sxTextbook()">Textbook example</button>
  <button onClick="sxRandom()">Random, with phase 1</button>
  <button onClick="sxBeale()">Beale's example</button>
  <button onClick="sxKleeMinty()">Klee-Minty cube</button>
  <label>d <select id="sxd"><option>2</option><option selected>3</option><option>4</option><option>6</option></select></label>
  <div id="sxplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1287/moor.2.2.103">New Finite Pivoting Rules for the Simplex Method</a> - Bland (1977), the rule that cannot cycle.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/990308.990310">Smoothed Analysis of Algorithms: Why the Simplex Algorithm Usually Takes Polynomial Time</a> - Spielman and Teng (2004).</li>',
 '<li><a href="../gauss-jordan/index.html">Gauss-Jordan Elimination</a> - the row operations every pivot performs.</li>',
 '<li><a href="../min-cost-flow/index.html">Minimum-Cost Flow</a> - a linear program with a faster special-purpose method.</li>',
]
page('simplex/index.html', 'Simplex Method', body, 'cores/simplex.js', demo_js, demo_html, 'sxTextbook();', further)
