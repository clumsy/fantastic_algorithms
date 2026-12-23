import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Something grows at a rate equal to its own size, starting from $1$. How large is
it after one unit of time? The truth is $2.71828$. If you assume that it keeps
growing as fast as at the start, you get $2$. If you use its speed at half-time,
you get $2.5$. With four well-chosen looks you get $2.708$, all in a single
step.</p>
<p>This post describes Runge-Kutta methods, the standard way to solve an ordinary differential equation $y' = f(t, y)$ numerically: the
motion of a pendulum or a planet, a chemical reaction, a population, the state of a circuit.</p>
<p>Euler's method follows the slope at the start of
each step and drifts off; Carl Runge (1895) and Wilhelm Kutta (1901) sampled the slope at a few points inside the step and combined them so
that the errors cancel to high order. The classical fourth-order method, RK4, is a few lines and is accurate enough for most problems, and
the embedded pairs of Dormand and Prince, behind MATLAB's ode45 and SciPy's default solver, choose their own step sizes.</p>
<p>I like these
methods because a weighted average of four slopes is as accurate as a fourth-order Taylor expansion, without computing a single
derivative of $f$.</p>

<h3 id="sampling-the-slope">Sampling the Slope</h3>
<p>Euler's step is $y_{n+1} = y_n + h f(t_n, y_n)$, which follows the tangent line. Its error per step is $O(h^2)$, so over a fixed interval of
$1/h$ steps it is $O(h)$: a method of order $1$. The midpoint method takes a half step with Euler, measures the slope there, and uses that
slope for the whole step, which cancels the $h^2$ term: order $2$.</p>
<p>RK4 measures four slopes,
$$k_1 = f(t, y),\quad k_2 = f(t + \tfrac h2, y + \tfrac h2 k_1),\quad k_3 = f(t + \tfrac h2, y + \tfrac h2 k_2),\quad k_4 = f(t + h, y + h k_3),$$
and steps by $\tfrac h6 (k_1 + 2k_2 + 2k_3 + k_4)$, which matches the Taylor series of the solution through $h^4$: order $4$. For $f$ that
does not depend on $y$ this is exactly Simpson's rule. Halving the step divides the error by $2$, $4$ and $16$:</p>
<img src="img/orders.svg" alt="the error at t = 3 of y' = y cos t against the number of steps from 10 to 1,280 on log scales: Euler's line has slope minus 1, the midpoint method's minus 2 and RK4's minus 4, reaching about 1e-14" style="display: block; width: 80%; margin: 2em auto;"/>
<p>Each RK4 step costs four evaluations of $f$, but for a given accuracy it needs so many fewer steps that it wins by orders of magnitude.
The demo's tests measured the ratios $2^{1.00}$, $2^{2.05}$ and $2^{4.02}$.</p>

<h3 id="choosing-the-step">Choosing the Step</h3>
<p>A fixed step is wasteful when the solution is calm most of the time and fast now and then. An <em>embedded pair</em> computes two answers
of different orders from the same slopes; their difference estimates the error of the step. If it is above the tolerance, the step is
rejected and retried with a smaller $h$; either way the next $h$ is scaled by $(\text{tol}/\text{err})^{1/5}$, the factor that would make the
error just right for a method whose error grows like $h^5$. Dormand and Prince's pair of 1980 uses seven slopes, the last of which is the first
of the next step, for a fifth-order answer and a fourth-order check. In the tests it met tolerances of $10^{-4}$, $10^{-7}$ and $10^{-10}$ with
$49$, $147$ and $441$ evaluations of $f$.</p>
<p>Two kinds of problem need other methods. <em>Stiff</em> equations, with some components decaying much faster than the solution changes,
force any explicit method to take tiny steps for stability, and implicit methods such as backward differentiation formulas are used instead.</p>
<p>And long orbits drift: RK4 does not conserve energy, and its error in the energy grows steadily, by a factor of five over five times as many
steps in the tests. The velocity Verlet method, only of order $2$, is <em>symplectic</em>: it exactly conserves a slightly perturbed energy,
so its energy error stays bounded forever, which is why molecular dynamics and orbit simulations use it.</p>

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
    y5, y4 <- the two answers of an embedded pair for step h
    err <- |y5 - y4| / tol
    if err <= 1: t <- t + h; y <- y5               # accept
    h <- h * clamp(0.9 * err^(-1/5), 0.2, 5)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>A planet on an elliptic orbit, integrated with a fixed step by each method. Pick a step size and a number of orbits: Euler spirals outwards,
RK4 stays close for a long time, and Verlet keeps its energy over any number of orbits.</p>
'''
demo_js = ESC + r'''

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
page('runge-kutta/index.html', 'Runge-Kutta Methods', body, 'cores/runge-kutta.js', demo_js, demo_html, 'rkRun();', further)
