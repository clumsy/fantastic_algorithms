import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A lump of yeast weighs $1$ gram. At every moment it grows by its own weight per hour. At $1$ gram
its speed is $1$ gram per hour, and at $2$ grams it is $2$. How much does it weigh after one hour?</p>
<p>If it kept its first speed, it would weigh $2$ grams. But it gets faster all the time, and the
truth is $2.718$. Look at the speed four times on the way, and you get $2.708$ in a single step.</p>
<p>Many things are known only in this way. You can say how fast they change right now, but not where
they will be later: a pendulum, a planet, an epidemic, the current in a circuit. A rule for the speed
is called a differential equation, and most of them have no solution that you could write down.</p>
<p>Carl Runge published the idea in 1895, and Wilhelm Kutta the method with four looks in 1901.</p>
<p>I like it because you walk ahead, look, and go back, and four such looks are worth more than a
hundred small steps.</p>

<h3 id="one-hour-in-one-step">One Hour in One Step</h3>
<p><b>The first speed.</b> At the start the yeast weighs $1$ gram and grows by $1$ gram per hour. Keep
this speed for the whole hour, and you get $1 + 1 = 2$. This is Euler's method. It gives too little,
because the yeast gets faster on the way.</p>
<p><b>The speed at half-time.</b> A speed from the middle of the hour would be better. You don't know it,
but you can try to find it. Walk half an hour with the first speed. Now you are at $1.5$ grams, and
there the speed is $1.5$. Go back to the start, and use this speed for the whole hour:
$1 + 1.5 = 2.5$. This is the midpoint method.</p>
<p><b>Four looks.</b> Do the same a few more times. Every look begins at the start again, and walks with
the speed that the look before has found:</p>
<table class="steps">
<thead><tr><th>look</th><th>walk</th><th>weight</th><th>speed</th></tr></thead>
<tbody>
<tr><td>1</td><td>none</td><td>1</td><td class="result">1</td></tr>
<tr><td>2</td><td>30 min at 1</td><td>1.5</td><td class="result">1.5</td></tr>
<tr><td>3</td><td>30 min at 1.5</td><td>1.75</td><td class="result">1.75</td></tr>
<tr><td>4</td><td>60 min at 1.75</td><td>2.75</td><td class="result">2.75</td></tr>
</tbody>
</table>
<p>The speed at the start is too low for the whole hour, and the one at the end is too high. So take the
average, and let the two from the middle count double:
$$\frac{1 + 3 + 3.5 + 2.75}{6} = 1.708$$
The yeast weighs $1 + 1.708 = 2.708$ grams. This method is called RK4.</p>

<h3 id="why-these-weights">Why These Weights</h3>
<p>Suppose you knew the speed at every moment. Then you could draw it as a curve, and the growth would be
the area below. There is an old rule for such an area, named after Thomas Simpson: add the start, four
times the middle, and the end, and divide by $6$. RK4 does the same. It has looked at the middle twice,
so each of these looks counts $2$ and not $4$.</p>
<p><b>You can see it in the numbers.</b> The true weight is a sum that never ends:
$$1 + 1 + \frac{1}{2} + \frac{1}{6} + \frac{1}{24} + \frac{1}{120} + \dots = 2.71828\dots$$
The first two terms make $2$, and that is Euler's answer. The first three make $2.5$, the answer from
half-time. The first five make $2.7083$, and that is RK4. Each method gets the beginning of the sum
right, and a better one gets more of it.</p>

<h3 id="smaller-steps">Smaller Steps</h3>
<p>You don't have to do the hour in one step. Take two steps of half an hour, or four of a quarter. Then
you are this far from the truth:</p>
<table class="steps">
<thead><tr><th>steps</th><th>Euler</th><th>midpoint</th><th>RK4</th></tr></thead>
<tbody>
<tr><td>1</td><td>0.72</td><td>0.22</td><td>0.01</td></tr>
<tr><td>2</td><td>0.47</td><td>0.08</td><td>0.0009</td></tr>
<tr><td>4</td><td>0.28</td><td>0.02</td><td>0.00007</td></tr>
<tr><td>8</td><td>0.15</td><td>0.006</td><td>0.000005</td></tr>
</tbody>
</table>
<p>In every row there are twice as many steps. Further down, Euler's error is divided by about $2$ each time,
the one of the midpoint method by $4$, and the one of RK4 by $16$. These are $2^1$, $2^2$ and $2^4$, so you
say that the methods have order $1$, $2$ and $4$. In a drawing the order is how steeply the line falls:</p>
<img src="img/orders.svg" alt="the error in the yeast's weight after one hour against the number of steps from 1 to 256, both on log scales: Euler's line falls slowly, the midpoint method's twice as steeply and RK4's four times as steeply, to below 1e-11" style="display: block; width: 80%; margin: 2em auto;"/>
<p><b>What it costs.</b> You want the weight to be right to $0.0001$. RK4 needs $4$ steps with four looks each,
so $16$ looks. The midpoint method needs $134$ looks, and Euler's more than $13{,}000$.</p>

<h3 id="the-general-rule">The General Rule</h3>
<p>Write $f(t, y)$ for the speed at the time $t$ when you are at $y$. For the yeast it is just $y$. A step
of length $h$ has these four looks:
$$\begin{aligned}
k_1 &amp;= f(t, y) \\
k_2 &amp;= f(t + \tfrac h2, y + \tfrac h2 k_1) \\
k_3 &amp;= f(t + \tfrac h2, y + \tfrac h2 k_2) \\
k_4 &amp;= f(t + h, y + h k_3)
\end{aligned}$$
and it ends at
$$y + \tfrac h6 (k_1 + 2k_2 + 2k_3 + k_4).$$</p>
<p>Here $y$ may also be a list of numbers. For a planet these are its position and its velocity. Then $f$
gives the velocity and the pull of the sun.</p>

<h3 id="choosing-the-step">Choosing the Step</h3>
<p>How long should a step be? You don't know the truth, so you can't see your error. But you can take two
methods and compare them. For one step of an hour, Euler says $2$ and the midpoint method says $2.5$. They
are $0.5$ apart, so the step was too long.</p>
<p><b>How much too long?</b> Say that a gap of $0.01$ is allowed. Then $0.5$ is $50$ times too much. For half
an hour the two methods say $1.5$ and $1.625$. That gap is $0.125$, so half the step makes it four times
smaller. A step $7$ times shorter makes it $49$ times smaller, and that is nearly enough. So forget this
step, and try again with $8$ minutes.</p>
<p>Real solvers do the same with better methods. John Dormand and Peter Prince found a pair in 1980 that
takes seven looks and makes two answers from them, of order $5$ and $4$. The last look is also the
first one of the next step. MATLAB's ode45 and SciPy use this pair. The gap now grows with $h^5$, so the new
step is $h \cdot (\text{allowed} / \text{gap})^{1/5}$. Steps get long where little happens, and short where
the curve bends.</p>
<p>In the tests of this page it needed $49$ looks when $10^{-4}$ was allowed, $147$ for $10^{-7}$ and
$441$ for $10^{-10}$.</p>

<h3 id="when-it-goes-wrong">When It Goes Wrong</h3>
<p><b>Something dies out quickly.</b> Now let it shrink, by $50$ times its own size per hour. Start at $1$
again. After a tenth of an hour almost nothing is left. But take one step of that length with Euler's
method. The speed is $-50$, so you get $1 - 5 = -4$. The next step gives $16$, and the one after it
$-64$. The truth is close to $0$, and your numbers explode.</p>
<p>RK4 explodes too. Each step of this length makes the number about $14$ times larger. Such equations are
called stiff. You need tiny steps for them, or an implicit method, which uses the speed at the end of the
step instead of the one at the start.</p>
<p><b>Something goes on for ever.</b> A planet should keep its energy. With RK4 there is a small error on every
orbit, and these errors add up. In the tests, five times as many steps made it five times larger. The
velocity Verlet method has only order $2$, but its error in the energy goes up and down and doesn't grow.
Methods like this are called symplectic, and simulations of planets and molecules use them.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>clamp(v, lo, hi) = min(max(v, lo), hi)

rk4_step(f, t, y, h) {
  k1 <- f(t, y)
  k2 <- f(t + h/2, y + h/2 * k1)
  k3 <- f(t + h/2, y + h/2 * k2)
  k4 <- f(t + h, y + h * k3)
  return y + h/6 * (k1 + 2 * k2 + 2 * k3 + k4)
}

adaptive(f, t0, y0, t1, tol) {
  while t < t1 {
    y5, y4 <- a step of h with both methods
    err <- |y5 - y4| / tol
    # good enough: take the step
    if err <= 1: t <- t + h; y <- y5
    h <- h * clamp(0.9 * err^(-1/5), 0.2, 5)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>First the yeast. Choose into how many steps you cut the hour, and compare the three methods. The bold
digits are right.</p>
<p>Below it, a planet goes round its sun. Euler's method spirals outwards. RK4 stays on the orbit for a
long time, and Verlet keeps the energy however long you wait.</p>
'''
demo_js = ESC + r'''
function rkYeast() {
    const n = Number(document.getElementById('rky').value), f = (t, y) => [y[0]];
    const truth = Math.E.toFixed(9), mark = s => { let k = 0; while (k < s.length && s[k] === truth[k]) k++; return '<b>' + s.slice(0, k) + '</b>' + s.slice(k); };
    let html = '<table class="steps"><thead><tr><th>method</th><th>looks</th><th>weight</th></tr></thead><tbody>';
    for (const [name, step, looks] of [['Euler', eulerStep, 1], ['midpoint', midpointStep, 2], ['RK4', rk4Step, 4]]) {
        const r = integrate(step, looks, f, 0, [1], 1, n);
        html += '<tr><td>' + name + '</td><td>' + r.evals + '</td><td>' + mark(r.y[0].toFixed(9)) + '</td></tr>';
    }
    document.getElementById('rkyout').innerHTML = html + '<tr><td>the truth</td><td></td><td>' + truth + '</td></tr></tbody></table>';
}

function rkRun() {
    const h = Number(document.getElementById('rkh').value), orbits = Number(document.getElementById('rkn').value), out = document.getElementById('rkout');
    const acc = x => { const r3 = Math.pow(x[0] * x[0] + x[1] * x[1], 1.5); return [-x[0] / r3, -x[1] / r3]; }, energy = s => (s[2] * s[2] + s[3] * s[3]) / 2 - 1 / Math.hypot(s[0], s[1]);
    const rkf = (t, s) => { const a = acc([s[0], s[1]]); return [s[2], s[3], a[0], a[1]]; };
    const s0 = [1, 0, 0, 1.2], E0 = energy(s0), a = 1 / (2 / 1 - 1.44), period = 2 * Math.PI * Math.pow(a, 1.5), n = Math.round(orbits * period / h);
    const W = 480, H = 300, sc = 34, X = x => 300 + x * sc, Y = y => 150 - y * sc;
    let svg = '<svg viewBox="0 0 ' + W + ' ' + H + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="orbits"><circle cx="' + X(0) + '" cy="' + Y(0) + '" r="5" fill="darkorange"/>';
    const notes = [];
    for (const [name, col] of [['Euler', '#d63031'], ['RK4', '#2962ff'], ['Verlet', '#2e7d32']]) {
        let s = s0.slice(), pts = [], every = Math.max(1, Math.floor(n / 1500));
        for (let k = 0; k < n; k++) {
            if (name === 'Verlet') { const v = verlet(acc, [s[0], s[1]], [s[2], s[3]], h, 1); s = [...v.x, ...v.v]; }
            else s = (name === 'Euler' ? eulerStep : rk4Step)(rkf, k * h, s, h);
            if (k % every === 0) pts.push(X(s[0]).toFixed(1) + ',' + Y(s[1]).toFixed(1));
            if (!Number.isFinite(s[0]) || Math.hypot(s[0], s[1]) > 20) break;
        }
        svg += '<polyline points="' + pts.join(' ') + '" fill="none" stroke="' + col + '" stroke-width="1" stroke-opacity="0.8"/>';
        notes.push(name + ': energy error ' + (Number.isFinite(energy(s)) ? Math.abs(energy(s) - E0).toExponential(1) : 'unbounded'));
    }
    out.innerHTML = svg + '</svg><p>' + escapeHtml(n.toLocaleString('en-US') + ' steps of ' + h + ' for ' + orbits + (orbits === 1 ? ' orbit' : ' orbits') + '. ' + notes.join('; ') + '.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  steps in the hour <select id="rky" onchange="rkYeast()"><option selected>1</option><option>2</option><option>4</option><option>8</option><option>16</option><option>64</option></select>
  <div id="rkyout"></div>
  step <select id="rkh" onchange="rkRun()"><option>0.01</option><option selected>0.05</option><option>0.2</option></select>
  orbits <select id="rkn" onchange="rkRun()"><option>1</option><option selected>10</option><option>100</option></select>
  <button onClick="rkRun()">Integrate</button>
  <div id="rkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01446807">Über die numerische Auflösung von Differentialgleichungen</a> - Runge (1895), Mathematische Annalen.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/0771-050X(80)90013-3">A Family of Embedded Runge-Kutta Formulae</a> - Dormand and Prince (1980), Journal of Computational and Applied Mathematics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/978-3-540-78862-1">Solving Ordinary Differential Equations I: Nonstiff Problems</a> - Hairer, Nørsett and Wanner (second edition, 1993).</li>',
 '<li><a rel="external" href="https://doi.org/10.1017/S0962492902000144">Geometric Numerical Integration Illustrated by the Störmer-Verlet Method</a> - Hairer, Lubich and Wanner (2003), Acta Numerica.</li>',
]
page('runge-kutta/index.html', 'Runge-Kutta Methods', body, 'cores/runge-kutta.js', demo_js, demo_html, 'rkYeast(); rkRun();', further)
