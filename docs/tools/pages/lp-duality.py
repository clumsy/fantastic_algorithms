import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You ask a program for the best plan, and it says that you can earn $11$. Is that really the best? You could trust it. Or it gives you a proof that you can
check in your head, however long it has been computing.</p>
<p>For a large class of problems such a proof always exists. Whoever plans a factory, a timetable or the routes of trucks can have it. The same numbers also tell
you what one more hour or one more plank is worth.</p>
<p>John von Neumann saw this in 1947, while George Dantzig was telling him about his new <a href="../simplex/index.html">Simplex Method</a>.</p>
<p>I like it because "there is nothing better" becomes something that you can write down.</p>

<h3 id="bounds-from-the-constraints">Chairs and Tables</h3>
<p>A workshop makes $x$ chairs and $y$ tables. A chair earns $3$ and a table $2$. There are three limits:</p>
<table class="steps">
<thead><tr><th>limit</th><th></th></tr></thead>
<tbody>
<tr><td>days</td><td>x + y ≤ 4</td></tr>
<tr><td>planks</td><td>x + 3y ≤ 7</td></tr>
<tr><td>seats</td><td>x ≤ 3</td></tr>
</tbody>
</table>
<p>Three chairs and one table earn $3 \cdot 3 + 2 \cdot 1 = 11$. Can you do better?</p>
<p><b>First try.</b> Take the limit for the days three times: $3x + 3y \le 12$. What you earn is $3x + 2y$, which is even less. So more than $12$ is impossible. That is close,
but it isn't $11$.</p>
<p><b>Second try.</b> Take the days twice and add the seats once:</p>
<table class="steps">
<tbody>
<tr><td>2 × days</td><td>2x + 2y ≤ 8</td></tr>
<tr><td>1 × seats</td><td>x ≤ 3</td></tr>
<tr><td>together</td><td class="result">3x + 2y ≤ 11</td></tr>
</tbody>
</table>
<p>On the left is exactly what you earn. So nobody can earn more than $11$, and your plan is the best. You have proved it with one addition:</p>
<img src="img/certificate.svg" alt="the feasible polygon of maximise 3x + 2y subject to x + y at most 4, x + 3y at most 7, x at most 3, with the optimal corner (3, 1) of value 11 and the level line 3x + 2y = 11 touching it; beside it, 2 times the first constraint plus 0 times the second plus 1 times the third adds up to 3x + 2y at most 11" style="display: block; width: 90%; margin: 2em auto;"/>

<h3 id="prices">What Is One More Day Worth?</h3>
<p>The numbers $2$, $0$ and $1$ from the proof have a second meaning. They are prices.</p>
<p><b>A bit more time is worth $2$ a day.</b> With $4.1$ days you can make $1.1$ tables and earn $11.2$. If somebody offers you overtime for less than $2$ a day,
take it.</p>
<p><b>One more seat is worth $1$.</b> With four seats you make four chairs and no table, and earn $12$.</p>
<p><b>One more plank is worth nothing.</b> You use only $6$ of the $7$. A limit that you don't reach always has the price $0$.</p>
<p><b>These prices hold only for small changes.</b> With a whole extra day you don't earn $13$ but $11.67$, because now the planks run out.</p>

<h3 id="the-twin">The Twin</h3>
<p>How do you find the right numbers for the proof? That is a problem of the same kind. Give each limit a number that isn't negative. Together they must
cover what a chair and a table earn. And the bound should be as small as possible.</p>
<p><b>In general</b> the problem is to make $c^\top x$ as large as possible with $A x \le b$ and $x \ge 0$. Its twin, the dual, is to make $b^\top y$ as small as
possible with $A^\top y \ge c$ and $y \ge 0$. It has one number for each limit and one limit for each product.</p>
<p>You don't even have to solve it. The simplex method finds both at once. When it stops, the prices are in its last row.</p>

<h3 id="weak-and-strong-duality">They Always Meet</h3>
<p><b>No plan is ever above a bound.</b> You have seen why: a bound is made of limits, and every plan keeps to them. So as soon as you have a plan and a bound with the same
value, both are the best. This is called weak duality.</p>
<p><b>And there is never a gap.</b> If there is a best plan at all, there is a bound with exactly the same value. This is strong duality, and it is the surprising part. For problems with
whole numbers it isn't true. If you can't make a third of a table, the best plan may be below the best bound.</p>
<p><b>What if there is no bound?</b> Then there is no limit to what you can earn, or no plan keeps to all the limits. In both cases you have probably forgotten something in
your model.</p>

<h3 id="prices-games-and-matchings">Where You Meet It</h3>
<p><b>In a game.</b> Two people play rock, paper, scissors. If you play each of them a third of the time, you lose nothing on average, whatever the other one does. The other one can say the
same. The best that you can be sure of and the best that the other one can be sure of are a plan and a bound, and they meet. Von Neumann had proved that in 1928.</p>
<p><b>In matching.</b> Who does which job? The <a href="../hungarian/index.html">Hungarian Algorithm</a> gives every worker and every job a price and changes the prices until a plan
fits. <a href="../auction-algorithm/index.html">Bertsekas' Auction Algorithm</a> lets the workers bid. The prices are the proof at the end.</p>
<p><b>In a program that you don't trust.</b> Check the answer and not the program. For that you need only multiply and add, once for each number in the
table.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>problem:  as much as possible of c.x
          with A * x &lt;= b and x >= 0
twin:     as little as possible of b.y
          with A^T * y >= c and y >= 0

# do the plan x and the prices y prove each other?
proof(x, y) {
  check A * x &lt;= b and x >= 0
  check A^T * y >= c and y >= 0
  return c.x = b.y
}

# what must be true of the best ones
limit i is not used up       =>  y_i = 0
product j is in the plan     =>  its limit in the
                                 twin is used up
</code></pre>

<h3 id="demo">Demo</h3>
<p>This is the workshop. The first line says what a chair and a table earn, and then comes one limit in each line. Change a limit by a
little, and compare with the price. Under it you can solve a game.</p>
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
    if (!P) { out.textContent = 'First write max and what each thing earns. Then one limit in each line, such as 1 3 <= 7.'; return; }
    const { A, b, c } = P, p = simplex(A, b, c), d = solveDual(A, b, c), f = v => +v.toFixed(4);
    if (p.status !== 'optimal') { out.textContent = (p.status === 'unbounded' ? 'There is no limit to what you can earn, so there is no bound either.' : 'No plan keeps to all the limits.'); return; }
    const rows = A.map((r, i) => { const used = dot(r, p.x), slack = b[i] - used; return 'Limit ' + (i + 1) + ': ' + f(used) + ' of ' + b[i] + (Math.abs(slack) < 1e-7 ? ' used up' : ' used') + ', price ' + f(d.y[i]); });
    out.innerHTML = 'The best plan is (' + p.x.map(f).join(', ') + ') and earns <b>' + f(p.value) + '</b>. The prices (' + d.y.map(f).join(', ') + ') give the bound ' + f(d.value) + '. ' +
        (certifies(A, b, c, p.x, d.y) ? 'They are equal, so nothing is better' : 'They are not equal') + '.<br/>' + rows.join('<br/>') + '.';
}
function lpGame() {
    const out = document.getElementById('lpgout'), rows = document.getElementById('lpgm').value.split(/[\n;]/).map(r => r.trim().split(/[\s,]+/).filter(Boolean).map(Number)).filter(r => r.length);
    if (!rows.length || rows.some(r => r.length !== rows[0].length || r.some(v => !isFinite(v)))) { out.textContent = 'Rows of numbers separated by semicolons, all the same length.'; return; }
    const g = solveGame(rows), f = v => +v.toFixed(4);
    out.textContent = 'The first player can be sure of ' + f(g.valueFromRow) + ' by playing (' + g.p.map(f).join(', ') + '), and the second can hold him to ' + f(g.value) + ' with (' + g.q.map(f).join(', ') + ').';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="lpin" rows="4" cols="40">max 3 2
1 1 <= 4
1 3 <= 7
1 0 <= 3</textarea><br/>
  <button onClick="lpRun()">Best plan and proof</button>
  <p id="lpout"></p>
  <label>game, what the first player gets <input id="lpgm" size="28" value="0 -1 1; 1 0 -1; -1 1 0"/></label>
  <button onClick="lpGame()">Solve the game</button>
  <p id="lpgout"></p>
</div>'''
further = [
 '<li>Linear Programming and the Theory of Games - Gale, Kuhn and Tucker (1951), in Activity Analysis of Production and Allocation, ed. Koopmans, Cowles Commission Monograph 13, the duality theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01448847">Zur Theorie der Gesellschaftsspiele</a> - von Neumann (1928), the minimax theorem.</li>',
 '<li>Combinatorial Optimization: Algorithms and Complexity - Papadimitriou and Steiglitz (1982), chapters 3 and 5, duality and primal-dual algorithms.</li>',
]
page('lp-duality/index.html', 'Linear Programming Duality', body, 'cores/lp-duality.js', demo_js, demo_html, 'lpRun(); lpGame();', further)
