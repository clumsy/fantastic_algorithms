import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A ship is lost in fog. Now and then you get a rough distance from it to a
lighthouse, and nothing else. Where is it? Put a thousand toy ships on the
map and let each sail the way the real one might. After every measurement,
take away those that don't fit and copy those that do. Soon the toys crowd
around the real ship.</p>
<p>This is the particle filter. It tracks a hidden state that
changes over time, such as a robot's position, from noisy measurements,
when the model linking them is known but not linear or not Gaussian.
The Kalman filter family is exact for
linear models with Gaussian noise and approximates the rest with one
Gaussian; the particle filter instead carries a cloud of samples, so it
can follow any shape of uncertainty, two separate guesses included.
Gordon, Salmond and Smith introduced the bootstrap filter in 1993, and
the method now runs robot localisation (Monte Carlo localisation),
object tracking in video and inference in nonlinear time series. I like
it because it is
<a href="../metropolis-hastings/index.html">Metropolis-Hastings</a> sampling
that keeps up with time: simulate, compare with what was seen, keep the
plausible simulations.</p>

<h3 id="predict-weight-resample">Predict, Weight, Resample</h3>
<p>The model has two parts: how the state moves, $x_t \sim f(x_t \mid x_{t-1})$,
and how an observation depends on it, $g(y_t \mid x_t)$. The goal at each
step is the distribution of $x_t$ given all the observations so far.
Keep $N$ particles $x^{(1)}, \dots, x^{(N)}$ and repeat:</p>
<ul>
<li><strong>Predict.</strong> Move every particle through the model:
draw $x^{(i)}_t \sim f(\cdot \mid x^{(i)}_{t-1})$.</li>
<li><strong>Weight.</strong> Give each the weight
$w_i \propto g(y_t \mid x^{(i)}_t)$, normalised to sum to $1$. The
weighted particles approximate the distribution given $y_1, \dots, y_t$;
their weighted mean is the estimate.</li>
<li><strong>Resample.</strong> Draw $N$ new particles from the weighted
ones, so heavy particles are copied and light ones vanish. Without this,
after a few steps one particle holds almost all the weight and the rest
are wasted.</li>
</ul>
<p>Only the ability to simulate $f$ and evaluate $g$ is needed. The plot
is one run of the test model from Gordon et al.: the state moves
nonlinearly and the observation is $x^2/20$ plus noise, which cannot tell
$x$ from $-x$. Where the cloud splits, the mean falls between the two
groups or on the wrong side, which a single Gaussian estimate could not
even represent:</p>
<img src="img/run.svg" alt="forty time steps of the growth model: the hidden state as a black line, the particle cloud as gray dots at each step, often split between positive and negative values, and the filter mean as a dashed blue line that follows the state except where the cloud splits" style="display: block; width: 92%; margin: 2em auto;"/>

<h3 id="resampling-and-degeneracy">Resampling and Degeneracy</h3>
<p>The <em>effective sample size</em> $1 / \sum_i w_i^2$ is $N$ when all
weights are equal and $1$ when one particle has them all. Common practice
resamples every step, as here, or only when it drops below $N/2$.
<em>Systematic resampling</em> draws one uniform offset $u$ and takes the
particles at the $N$ evenly spaced points $(u + k)/N$ of the cumulative
weights. Each particle is copied $\lfloor N w_i \rfloor$ or
$\lceil N w_i \rceil$ times, which adds less noise than $N$ independent
draws and costs $O(N)$.</p>
<p>Take four particles with the weights $0.1, 0.2, 0.6$ and $0.1$, and
$u = 0.5$. The points are $0.125, 0.375, 0.625$ and $0.875$, and the
cumulative weights are $0.1, 0.3, 0.9$ and $1$. The first point falls to the
second particle and the other three to the third. So the heavy particle is
copied three times, and the two light ones at the ends are gone.</p>
<p>Resampling cannot restore diversity that was
lost: if the observations are very precise, or the state does not move,
copies pile up on a few values. Adding noise to the moves, or using a
better proposal than the model's own motion, helps.</p>

<h3 id="implementation">Implementation</h3>
<p>On a linear-Gaussian random walk, where the Kalman filter is exact,
the demo's code with $20{,}000$ particles stayed within $0.03$ standard
deviations of the Kalman mean at every step. On the growth model, its
mean squared error was about $21$ with $1{,}000$ particles, against
$92$ for the same particles moved without looking at the observations.
Each step costs $O(N)$ model evaluations; the error of the estimates
shrinks like $1/\sqrt{N}$, as for any Monte Carlo average.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>particle_filter(y_1 .. y_T, N) {
  x[i] ~ initial distribution, i = 1 .. N
  for t = 1 .. T {
    x[i] ~ f(. | x[i])           # predict
    w[i] <- g(y_t | x[i])        # weight
    normalise w; report sum w[i] x[i]
    u ~ U(0, 1/N)                # systematic
    x <- x at the points u + k/N,
         k = 0 .. N-1, of cumsum(w)
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below a target (black) moves around the plane, and three beacons
(squares) measure only its distance, with noise. The particles (gray)
start spread over the whole area; step through time or play, and watch
the cloud collapse onto the target. With one beacon switched off, two
distances leave two mirror-image positions, and the cloud splits.</p>
'''
demo_js = ESC + r'''

let pfS = null, pfTimer = null;
const PF_BEACONS = [[60, 50], [360, 60], [210, 270]], PF_SIGMA = 12;
function pfTruth(t) { return [210 + 120 * Math.cos(t / 9) + 20 * Math.sin(t / 3), 160 + 80 * Math.sin(2 * t / 9)]; }
function pfReset() {
    if (pfTimer) { clearInterval(pfTimer); pfTimer = null; document.getElementById('pfplay').textContent = 'Play'; }
    const N = +document.getElementById('pfn').value;
    pfS = { t: 0, N, xs: Array.from({ length: N }, () => [Math.random() * 420, Math.random() * 320, 0, 0]), ess: N, err: null, beacons: document.getElementById('pf3').checked ? 3 : 2, trail: [] };
    pfDraw();
}
function pfStep() {
    const S = pfS;
    S.t++;
    const truth = pfTruth(S.t), B = PF_BEACONS.slice(0, S.beacons);
    const y = B.map(([bx, by]) => Math.hypot(truth[0] - bx, truth[1] - by) + PF_SIGMA * gauss());
    // predict: constant velocity with random accelerations; weight: Gaussian range errors
    S.xs = S.xs.map(([x, yy, vx, vy]) => { const ax = 2.5 * gauss(), ay = 2.5 * gauss(); return [x + vx + ax, yy + vy + ay, vx + ax, vy + ay]; });
    const lw = S.xs.map(([x, yy]) => B.reduce((l, [bx, by], k) => l - 0.5 * ((Math.hypot(x - bx, yy - by) - y[k]) / PF_SIGMA) ** 2, 0));
    const top = Math.max(...lw); let w = lw.map(l => Math.exp(l - top)); const Z = w.reduce((a, b) => a + b, 0); w = w.map(v => v / Z);
    const mx = S.xs.reduce((m, p, i) => m + w[i] * p[0], 0), my = S.xs.reduce((m, p, i) => m + w[i] * p[1], 0);
    S.ess = 1 / w.reduce((a, b) => a + b * b, 0);
    S.err = Math.hypot(mx - truth[0], my - truth[1]);
    S.est = [mx, my]; S.y = y;
    S.trail.push(truth); if (S.trail.length > 40) S.trail.shift();
    S.shown = S.xs.slice();
    S.xs = systematicResample(w, S.N).map(i => S.xs[i].slice());
    pfDraw();
}
function pfDraw() {
    const S = pfS, truth = pfTruth(S.t), B = PF_BEACONS.slice(0, S.beacons);
    let svg = '<svg viewBox="0 0 420 320" width="420" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    svg += '<rect x="0" y="0" width="420" height="320" fill="none" stroke="gray" stroke-opacity="0.4"/>';
    if (S.y) B.forEach(([bx, by], k) => svg += '<circle cx="' + bx + '" cy="' + by + '" r="' + Math.max(0, S.y[k]).toFixed(1) + '" fill="none" stroke="teal" stroke-opacity="0.35"/>');
    (S.shown || S.xs).forEach(([x, y]) => svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="1.4" fill="gray" fill-opacity="0.55"/>');
    if (S.trail.length > 1) svg += '<path d="' + S.trail.map((p, i) => (i ? 'L' : 'M') + p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' ') + '" fill="none" stroke="currentColor" stroke-opacity="0.3"/>';
    B.forEach(([bx, by]) => svg += '<rect x="' + (bx - 6) + '" y="' + (by - 6) + '" width="12" height="12" fill="teal"/>');
    svg += '<circle cx="' + truth[0].toFixed(1) + '" cy="' + truth[1].toFixed(1) + '" r="6" fill="currentColor"/>';
    if (S.est) svg += '<circle cx="' + S.est[0].toFixed(1) + '" cy="' + S.est[1].toFixed(1) + '" r="7" fill="none" stroke="blue" stroke-width="2.5"/>';
    document.getElementById('pffig').innerHTML = svg + '</svg>';
    document.getElementById('pfnote').textContent = 'Step ' + S.t + ' with ' + S.N.toLocaleString('en-US') + ' particles. ' +
        (S.err === null ? 'No measurements yet: the particles are spread uniformly.' : 'Estimate (blue ring) off by ' + S.err.toFixed(1) + '; effective sample size before resampling ' + S.ess.toFixed(0) + '. Teal circles: the measured distances.');
}
function pfPlay() {
    if (pfTimer) { clearInterval(pfTimer); pfTimer = null; document.getElementById('pfplay').textContent = 'Play'; return; }
    pfTimer = setInterval(pfStep, 120); document.getElementById('pfplay').textContent = 'Pause';
}
'''
demo_html = r'''
<div id="demo">
  <label>particles <select id="pfn" onchange="pfReset()"><option>200</option><option selected>1000</option><option>5000</option></select></label>
  <label><input type="checkbox" id="pf3" checked onchange="pfReset()"/> third beacon</label>
  <button onClick="pfStep()">Step</button>
  <button id="pfplay" onClick="pfPlay()">Play</button>
  <button onClick="pfReset()">Reset</button>
  <div id="pffig"></div>
  <p id="pfnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1049/ip-f-2.1993.0015">Novel Approach to Nonlinear/Non-Gaussian Bayesian State Estimation</a> - Gordon, Salmond and Smith (1993).</li>',
 '<li>Probabilistic Robotics - Thrun, Burgard and Fox (2005), with Monte Carlo localisation.</li>',
]
page('particle-filter/index.html', 'Particle Filter', body, 'cores/particle-filter.js', demo_js, demo_html, 'pfReset();', further)
