import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You explore a mountain range at night and want to know where the high
ground is. Your altimeter has a fault: every height it shows is
multiplied by the same unknown factor. You can still tell that this spot
is twice as high as the last one. That turns out to be enough.</p>
<p>The Metropolis-Hastings algorithm draws
samples from a probability distribution that you can only evaluate up to
a constant factor. That is the usual situation in Bayesian statistics: the
posterior is proportional to the prior times the likelihood, but the
normalising constant is an integral over every possible parameter,
which nobody can compute. Metropolis-Hastings needs only ratios
$p(y) / p(x)$, in which the constant cancels. It builds a random walk
whose long-run distribution is the target, so averages along the walk
estimate expectations under it. Metropolis and his colleagues published
it in 1953 to simulate the atoms of a liquid on Los Alamos' MANIAC
computer; Hastings generalised it in 1970. It and its descendants run
inside Stan, PyMC and most of computational statistics and physics. I
like it because a one-line rule for when to accept a move is enough to
make any distribution the destination of a random walk.</p>

<h3 id="propose-and-accept">Propose and Accept</h3>
<p>From the current state $x$, propose a new state $y$ from a proposal
distribution $q(y \mid x)$, for example $x$ plus a normal step. Accept it
with probability
$$\alpha(x, y) = \min\left(1, \frac{p(y)\, q(x \mid y)}{p(x)\, q(y \mid x)}\right),$$
and otherwise stay at $x$ (and count $x$ again). For a symmetric
proposal the $q$ terms cancel: moves uphill are always accepted, moves
downhill with probability $p(y) / p(x)$.</p>
<p>Take just two places, A of height $1$ and B of height $3$, and always
propose the other one. From A the move is always accepted, from B one
time in three. Suppose the walk is at B three times as often as at A. Then
for every move from A to B there is one from B to A, since
$3 \cdot \frac13 = 1$. So the shares stay as they are, and they are the
ones we want: $\frac14$ and $\frac34$.</p>
<p>Why the target comes out: in the long run the walk should be at $x$
with probability $p(x)$, and then the probability flow from $x$ to $y$ is
$p(x)\, q(y \mid x)\, \alpha(x, y)$. With the rule above it equals
$\min\big(p(x) q(y \mid x),\; p(y) q(x \mid y)\big)$, which is symmetric
in $x$ and $y$: as much flows from $x$ to $y$ as back. This <em>detailed
balance</em> means $p$ is a stationary distribution of the walk. If the
walk can reach every state and does not cycle with a fixed period, it
converges to $p$ from any start. The tests here check detailed balance
exactly on random finite state spaces.</p>

<h3 id="step-size-and-mixing">Step Size and Mixing</h3>
<p>Successive states are correlated, so $n$ steps are worth fewer than
$n$ independent draws. The <em>effective sample size</em>
$n / (1 + 2 \sum_k \rho_k)$, with $\rho_k$ the autocorrelation at lag
$k$, says how many. Tiny steps are nearly always accepted but crawl;
huge steps are nearly always rejected and stand still. For a normal
target a random walk mixes best when it accepts about a quarter to a half
of its proposals: on $N(3, 2^2)$ with step $4$, half of the moves are
accepted and $198{,}000$ states are worth about $41{,}000$ independent
draws.</p>
<p>The hard case is a target with separated modes. With two unit-width
peaks $8$ apart, a chain with step $0.3$ never crosses the valley in
$50{,}000$ steps, and its samples describe only one mode, with no sign
that anything is wrong. Step $5$ crosses often. Real samplers fight
this with several chains from different starts, tempering, or
gradient-based proposals (Hamiltonian Monte Carlo), but the problem
never fully goes away.</p>
<img src="img/traces.svg" alt="a two-peaked target density drawn sideways, and two traces started at -4: with step 0.3 the chain stays near -4, accepting 92 percent of moves; with step 5 it jumps between -4 and 4, accepting 31 percent" style="display: block; width: 70%; margin: 2em auto;"/>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>metropolis_hastings(p, q, x0, n) {
  x <- x0
  for t in 1 .. n {
    y <- a draw from q(. | x)
    if uniform(0, 1) < p(y) * q(x | y) / (p(x) * q(y | x)): x <- y
    output x                       # also when the proposal was rejected
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Pick a target and a step size and run the chain. The histogram of the
states (after the first $1000$, discarded as burn-in) is drawn against the
target density, below it the trace of the last $2000$ states, and the
note gives the acceptance rate and effective sample size.</p>
'''
demo_js = ESC + r'''

const MH_TARGETS = [
    { name: 'two modes, 8 apart', logp: x => Math.log(Math.exp(-((x + 4) ** 2) / 2) + Math.exp(-((x - 4) ** 2) / 2)), lo: -9, hi: 9, x0: -4 },
    { name: 'normal N(3, 4)', logp: x => -((x - 3) ** 2) / 8, lo: -5, hi: 11, x0: -4 },
    { name: 'gamma(3, 1)', logp: x => x > 0 ? 2 * Math.log(x) - x : -Infinity, lo: 0, hi: 14, x0: 1 },
    { name: 'Cauchy', logp: x => -Math.log(1 + x * x), lo: -12, hi: 12, x0: 0 },
];
function mhRun() {
    const T = MH_TARGETS[+document.getElementById('mht').value], step = +document.getElementById('mhs').value, n = +document.getElementById('mhn').value;
    document.getElementById('mhsv').textContent = step;
    const { chain, acceptance } = metropolis(T.logp, T.x0, n + 1000, step);
    const kept = chain.slice(1000), W = 480, L = 20, R = 460, H = 150;
    const bins = 60, cnt = new Array(bins).fill(0), X = v => L + (v - T.lo) / (T.hi - T.lo) * (R - L);
    kept.forEach(v => { const b = Math.floor((v - T.lo) / (T.hi - T.lo) * bins); if (b >= 0 && b < bins) cnt[b]++; });
    // the target, normalised numerically over the plotted range for comparison
    const xs = Array.from({ length: 241 }, (_, k) => T.lo + (T.hi - T.lo) * k / 240), ps = xs.map(x => Math.exp(T.logp(x)));
    const Z = ps.reduce((a, b) => a + b, 0) * (T.hi - T.lo) / 240, bw = (T.hi - T.lo) / bins;
    const dens = cnt.map(c => c / (kept.length * bw)), top = Math.max(...dens, ...ps.map(p => p / Z)) * 1.1, Y = d => H - d / top * (H - 10);
    let svg = '<svg viewBox="0 0 ' + W + ' 306" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="histogram of the chain against the target, and its trace">';
    dens.forEach((d, b) => svg += '<rect x="' + (L + b * (R - L) / bins).toFixed(1) + '" y="' + Y(d).toFixed(1) + '" width="' + ((R - L) / bins - 0.5).toFixed(1) + '" height="' + (H - Y(d)).toFixed(1) + '" fill="#dde6ff" stroke="blue" stroke-width="0.5"/>');
    svg += '<path d="M' + xs.map((x, k) => X(x).toFixed(1) + ',' + Y(ps[k] / Z).toFixed(1)).join(' L') + '" fill="none" stroke="black" stroke-width="1.5"/>';
    svg += '<line x1="' + L + '" y1="' + H + '" x2="' + R + '" y2="' + H + '" stroke="#999999"/>';
    [T.lo, (T.lo + T.hi) / 2, T.hi].forEach(v => svg += '<text x="' + X(v) + '" y="' + (H + 14) + '" text-anchor="middle" font-size="10" fill="gray">' + v + '</text>');
    const last = kept.slice(-2000), t0 = 192, t1 = 300, TY = v => t1 - (Math.min(Math.max(v, T.lo), T.hi) - T.lo) / (T.hi - T.lo) * (t1 - t0);
    svg += '<path d="M' + Array.from(last, (v, k) => (L + k * (R - L) / last.length).toFixed(1) + ',' + TY(v).toFixed(1)).join(' L') + '" fill="none" stroke="red" stroke-width="0.6"/>';
    svg += '<g transform="translate(' + L + ',' + (t0 - 6) + ')">' + /*text 10 gray start the last 2000 states, time running right*/'' + '</g>';
    document.getElementById('mhfig').innerHTML = svg + '</svg>';
    let m = 0; for (const v of kept) m += v; m /= kept.length;
    document.getElementById('mhnote').textContent = T.name + ', step ' + step + ': accepted ' + (100 * acceptance).toFixed(0) + '% of proposals; mean of the states ' + m.toFixed(2) + '; ' + kept.length + ' states are worth about ' + Math.round(effectiveSize(kept)) + ' independent draws.';
}
'''
demo_html = r'''
<div id="demo">
  <label>target <select id="mht" onchange="mhRun()"><option value="0" selected>two modes, 8 apart</option><option value="1">normal N(3, 4)</option><option value="2">gamma(3, 1)</option><option value="3">Cauchy</option></select></label>
  <label>step <input type="range" id="mhs" min="0.1" max="10" step="0.1" value="1" style="width: 30%;" oninput="mhRun()" /> <span id="mhsv">1</span></label>
  <label>states <select id="mhn" onchange="mhRun()"><option>5000</option><option selected>20000</option><option>100000</option></select></label>
  <button onClick="mhRun()">Run again</button>
  <div id="mhfig"></div>
  <p id="mhnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1063/1.1699114">Equation of State Calculations by Fast Computing Machines</a> - Metropolis, Rosenbluth, Rosenbluth, Teller and Teller (1953).</li>',
 '<li><a rel="external" href="https://doi.org/10.1093/biomet/57.1.97">Monte Carlo Sampling Methods Using Markov Chains and Their Applications</a> - Hastings (1970), proposals that are not symmetric.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aoap/1034625254">Weak Convergence and Optimal Scaling of Random Walk Metropolis Algorithms</a> - Roberts, Gelman and Gilks (1997), the 0.234 acceptance rate.</li>',
 '<li><a href="../ziggurat/index.html">Ziggurat Algorithm</a> - exact, independent draws when the density is simple enough.</li>',
]
page('metropolis-hastings/index.html', 'Metropolis-Hastings', body, 'cores/metropolis-hastings.js', demo_js, demo_html, 'mhRun();', further)
