import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A workshop makes $x$ chairs and $y$ tables and earns $3x + 2y$. The rules are
$x + y \le 4$ and $x \le 3$. Somebody says that more than $11$ is impossible. How can he be so
sure? He takes the first rule twice, adds the second, and there it is:
$3x + 2y \le 8 + 3 = 11$. No solver, no trust, just one addition.</p>
<p>This post describes linear programming duality: every linear program
comes with a twin, its <em>dual</em>, whose solutions are upper bounds on
the original's and whose best value is exactly the original's optimum. A
solution of the dual is a <em>certificate</em>. Anyone can check with one
multiplication per entry that it proves the answer optimal, without
trusting the solver.</p>
<p>John von Neumann saw the idea in 1947 in a
conversation with George Dantzig, who had just invented <a href="../simplex/index.html">Simplex Method</a>, and Gale, Kuhn and
Tucker published the proof in 1951.</p>
<p>Many algorithms on this site are
duality in disguise. The potentials of <a href="../hungarian/index.html">Hungarian Algorithm</a>, the prices of <a href="../auction-algorithm/index.html">Bertsekas' Auction Algorithm</a> and the vertex and blossom prices of
<a href="../weighted-matching/index.html">Maximum Weight Matching (Weighted Blossom)</a> are dual
solutions, and <a href="../multiplicative-weights/index.html">Multiplicative Weights</a> solves zero-sum games, whose minimax theorem is duality.</p>
<p>I like
it because it turns "no better solution exists" into something you can
write down.</p>

<h3 id="bounds-from-the-constraints">Bounds from the Constraints</h3>
<p>Take the program: maximise $3x + 2y$ subject to $x + y \le 4$,
$x + 3y \le 7$, $x \le 3$ and $x, y \ge 0$. The best corner is $(3, 1)$,
with value $11$. To prove that nothing does better, add up the
constraints with non-negative multipliers. Twice the first plus once the
third gives $3x + 2y \le 2 \cdot 4 + 3 = 11$. The left side is the
objective, so every feasible point has value at most $11$, and $(3, 1)$
reaches it:</p>
<img src="img/certificate.svg" alt="the feasible polygon of maximise 3x + 2y subject to x + y at most 4, x + 3y at most 7, x at most 3, with the optimal corner (3, 1) of value 11 and the level line 3x + 2y = 11 touching it; beside it, 2 times the first constraint plus 0 times the second plus 1 times the third adds up to 3x + 2y at most 11" style="display: block; width: 95%; margin: 2em auto;"/>
<p>Finding the best multipliers is itself a linear program. For a primal
$\max c^\top x$ with $Ax \le b$ and $x \ge 0$, give each constraint a
multiplier $y_i \ge 0$. The combination bounds the objective when it
covers every coefficient, $A^\top y \ge c$, and then the bound is
$b^\top y$. So the dual is $\min b^\top y$ subject to $A^\top y \ge c$ and
$y \ge 0$. It has one variable per primal constraint and one constraint
per primal variable, and the dual of the dual is the primal again.</p>

<h3 id="weak-and-strong-duality">Weak and Strong Duality</h3>
<p><em>Weak duality</em> is the one-line argument above. For any feasible
$x$ and $y$,
$c^\top x \le (A^\top y)^\top x = y^\top (Ax) \le y^\top b$. Every dual
solution bounds every primal one. So if a feasible pair has equal values,
both are optimal, and if the primal is unbounded, the dual has no
solution at all.</p>
<p><em>Strong duality</em> says the bound is tight: when
either program has an optimum, so does the other, with the same value.
The simplex method proves it. When it stops, the final objective row
holds a dual solution with the same value, so solving one program solves
both.</p>
<p><em>Complementary slackness</em> says what optimal pairs look like. A
constraint that has slack at the optimum gets multiplier zero, like
$x + 3y \le 7$ above, which has $3 + 3 = 6$. And a variable that is
positive has its dual constraint tight. These conditions, together with
feasibility, are exactly optimality. Primal-dual algorithms such as the
Hungarian method and Edmonds' weighted matching work by keeping a dual
solution feasible and enlarging the set of tight constraints until a
primal solution fits inside it.</p>

<h3 id="prices-games-and-matchings">Prices, Games and Matchings</h3>
<p>Dual variables are prices. In a production plan, $y_i$ is how much
one more unit of resource $i$ would raise the profit, its <em>shadow
price</em>. A resource that is not used up is worth nothing at the
margin, which is complementary slackness again.</p>
<p>For the assignment problem, maximise $\sum w_{ij} x_{ij}$ with every
row and column summing to at most $1$. Its dual gives each worker a price
$u_i$ and each job a price $v_j$ with $u_i + v_j \ge w_{ij}$, and
minimises their total. The Hungarian algorithm keeps exactly these
potentials, and the auction algorithm's bidding raises the job prices
$v_j$.</p>
<p>In a zero-sum game with payoff matrix $M$, the row player picks a
mixed strategy $p$ to maximise its worst case, and the column player a
$q$ to minimise its worst case. Each is a linear program, and they are
each other's duals. So the two guarantees are equal, which is von
Neumann's minimax theorem of 1928, and both players have optimal mixed
strategies.</p>
<p>The demo's code solved $1{,}500$ random programs and their duals. On the
$790$ with an optimum, the values were equal and complementary slackness
held. The unbounded and infeasible ones never had a dual optimum. On
$300$ random games both players got the same value. The assignment
program equalled the best permutation on $150$ random matrices, with
prices $u_i + v_j$ covering every weight.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>primal:  maximise c.x  subject to  A * x <= b,  x >= 0
dual:    minimise b.y  subject to  A^T * y >= c, y >= 0

weak duality:   c.x <= (A^T * y).x = y.(A * x) <= y.b
certificate(x, y) {
  check A * x <= b, x >= 0, A^T * y >= c, y >= 0
  return c.x = b.y                 # then both are optimal
}
complementary slackness at an optimum:
  y_i * (b_i - (A * x)_i) = 0  and  x_j * ((A^T * y)_j - c_j) = 0
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a linear program, one constraint per line, and see
its optimum, the dual solution that certifies it, and which constraints
are tight. You can also solve a zero-sum game.</p>
'''
demo_js = ESC + r'''

function lpParse() {
    const lines = document.getElementById('lpin').value.split('\n').map(s => s.trim()).filter(Boolean);
    const nums = s => s.split(/[\s,]+/).filter(Boolean).map(Number);
    const c = nums(lines[0].replace(/^max(imise)?/i, ''));
    const A = [], b = [];
    for (const l of lines.slice(1)) { const [lhs, rhs] = l.split('<='); if (rhs === undefined) return null; A.push(nums(lhs)); b.push(+rhs); }
    if (!c.length || A.some(r => r.length !== c.length) || [...c, ...b, ...A.flat()].some(v => !isFinite(v))) return null;
    return { A, b, c };
}
function lpRun() {
    const out = document.getElementById('lpout'), P = lpParse();
    if (!P) { out.textContent = 'First line: max c1 c2 …; then one constraint per line: a1 a2 … <= b, with as many coefficients as c.'; return; }
    const { A, b, c } = P, p = simplex(A, b, c), d = solveDual(A, b, c), f = v => +v.toFixed(4);
    if (p.status !== 'optimal') { out.textContent = 'The program is ' + p.status + (p.status === 'unbounded' ? ', so by weak duality the dual has no feasible solution.' : ', so the dual has no optimum: it is unbounded or infeasible.'); return; }
    const rows = A.map((r, i) => { const used = dot(r, p.x), slack = b[i] - used; return 'constraint ' + (i + 1) + ': ' + f(used) + ' ≤ ' + b[i] + (Math.abs(slack) < 1e-7 ? ', tight' : ', slack ' + f(slack)) + ', price y' + (i + 1) + ' = ' + f(d.y[i]); });
    out.innerHTML = 'Optimum <b>' + f(p.value) + '</b> at x = (' + p.x.map(f).join(', ') + '). Dual value ' + f(d.value) + ' with y = (' + d.y.map(f).join(', ') + '): ' +
        (certifies(A, b, c, p.x, d.y) ? 'equal, so this pair proves both optimal' : 'not equal') + '.<br/>' + rows.join('<br/>') + '<br/>Complementary slackness ' + (complementarySlackness(A, b, c, p.x, d.y) ? 'holds' : 'fails') + ': every constraint with slack has price 0.';
}
function lpGame() {
    const out = document.getElementById('lpgout'), rows = document.getElementById('lpgm').value.split(/[\n;]/).map(r => r.trim().split(/[\s,]+/).filter(Boolean).map(Number)).filter(r => r.length);
    if (!rows.length || rows.some(r => r.length !== rows[0].length || r.some(v => !isFinite(v)))) { out.textContent = 'Rows of numbers separated by semicolons, all the same length.'; return; }
    const g = solveGame(rows), f = v => +v.toFixed(4);
    out.textContent = 'Value ' + f(g.value) + ' (the row player\'s program gives ' + f(g.valueFromRow) + '). Row player: p = (' + g.p.map(f).join(', ') + '); column player: q = (' + g.q.map(f).join(', ') + ').';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="lpin" rows="4" cols="40">max 3 2
1 1 <= 4
1 3 <= 7
1 0 <= 3</textarea><br/>
  <button onClick="lpRun()">Solve and certify</button>
  <p id="lpout"></p>
  <label>zero-sum game, payoffs to the row player <input id="lpgm" size="28" value="0 -1 1; 1 0 -1; -1 1 0"/></label>
  <button onClick="lpGame()">Solve the game</button>
  <p id="lpgout"></p>
</div>'''
further = [
 '<li>Linear Programming and the Theory of Games - Gale, Kuhn and Tucker (1951), in Activity Analysis of Production and Allocation, ed. Koopmans, Cowles Commission Monograph 13, the duality theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01448847">Zur Theorie der Gesellschaftsspiele</a> - von Neumann (1928), the minimax theorem.</li>',
 '<li>Combinatorial Optimization: Algorithms and Complexity - Papadimitriou and Steiglitz (1982), chapters 3 and 5, duality and primal-dual algorithms.</li>',
]
page('lp-duality/index.html', 'Linear Programming Duality', body, 'cores/lp-duality.js', demo_js, demo_html, 'lpRun(); lpGame();', further)
