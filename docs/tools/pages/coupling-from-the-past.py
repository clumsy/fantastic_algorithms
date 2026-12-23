import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>How long must you shuffle a deck until it is truly mixed? Stop too
early, and traces of the old order are left, though you won't notice them.
It would be good to have a shuffle that tells you when it is done.</p>
<p>Coupling from the past is a method of that kind: Propp and Wilson's 1996
way of drawing an <em>exact</em> sample from the stationary
distribution of a Markov chain. Ordinary Markov chain Monte Carlo, such
as <a href="../metropolis-hastings/index.html">Metropolis-Hastings</a>,
runs a chain for a while and hopes it has forgotten where it started;
how long is enough is a guess, and a wrong guess biases everything
computed from the samples. Coupling from the past decides for itself
when to stop, and its output has exactly the target distribution. It is
used to sample the Ising and Potts models, random tilings and
colourings, and to check MCMC code against exact answers. I like it
because the right way to wait for a chain to forget its start is to have
started it infinitely long ago.</p>

<h3 id="coalescence">Coalescence</h3>
<p>Write the chain as a deterministic update driven by randomness,
$x_{t+1} = f(x_t, u_t)$ with independent uniform $u_t$. Run a copy from
<em>every</em> possible state, all with the same $u_t$. Once two copies
are in the same state they stay together; once all of them are, the
chains have <em>coalesced</em>, and the starting state no longer
matters.</p>
<p>The obvious idea, running forward from time $0$ until coalescence and
taking that state, is biased. Take two states: from $0$ the chain always
moves to $1$; from $1$ it moves to $0$ or stays, half and half. Its
stationary distribution is $(1/3, 2/3)$. Coalescence can only happen in
state $1$, because a copy in state $0$ always leaves, so the forward
method outputs $1$ every time. The moment of coalescence is not a fixed
time, and stopping there selects for particular states.</p>

<h3 id="from-the-past">From the Past</h3>
<p>Propp and Wilson run the chains from time $-T$ up to time $0$ instead,
with random numbers $u_{-T}, \dots, u_{-1}$. If all copies have coalesced
by time $0$, output the common state. Otherwise double $T$ and try again,
<em>reusing</em> $u_{-T}, \dots, u_{-1}$ for the times already drawn and
drawing new ones only for the earlier times. The state at time $0$ is then
the state a chain started at time $-\infty$ would have at time $0$,
since every start, however early, has reached it, and a chain started
infinitely long ago is in its stationary distribution. Reusing the
random numbers is essential; drawing them afresh is biased again.</p>
<p>Try it on the two states. Call each coin flip "stay" or "go", for what a
copy in state $1$ does. If the last flip was "stay", both copies are in $1$
now. If it was "go" and the one before it "stay", both were in $1$ and have
moved to $0$. In general, an even number of "go"s since the latest "stay"
gives $1$, and an odd number gives $0$. So $1$ comes out with probability
$\frac12 + \frac18 + \frac1{32} + \cdots = \frac23$, as it should.</p>
<img src="img/doubling.svg" alt="four attempts at coupling from the past for a random walk on 0 to 6, starting the top chain at 6 and the bottom chain at 0 at times -2, -4, -8 and -16 with the same random numbers at each time; they have not met by time 0 for the first three, and for T = 16 they meet and stay together, giving the sample 5" style="display: block; width: 92%; margin: 2em auto;"/>
<p>Running every state is hopeless for big state spaces, but many chains
are <em>monotone</em>: the states have an order with a top and a bottom,
and the update keeps the order, $x \le y \Rightarrow f(x, u) \le f(y, u)$.
Then every chain is sandwiched between the one from the top and the one
from the bottom, and only those two need to be run. In the figure, a
random walk on $0, \dots, 6$, the walks from $6$ and $0$ have not met by
time $0$ when started at $-2$, $-4$ or $-8$, and meet when started at
$-16$. Doubling keeps the total work within a small factor of the time
needed to coalesce.</p>

<h3 id="the-ising-model">The Ising Model</h3>
<p>In the Ising model, each site of a grid has a spin $\pm 1$, and a
configuration $s$ has probability proportional to
$\exp(\beta \sum_{i \sim j} s_i s_j)$, the sum over neighbouring pairs:
at large $\beta$ (low temperature) neighbours tend to agree. The
heat-bath update picks a random site and sets it to $+1$ with probability
$1/(1 + e^{-2\beta m})$, where $m$ is the sum of its neighbours. More $+$
neighbours never make $+$ less likely, so the update is monotone, with
all $+1$ on top and all $-1$ at the bottom. On the square grid the
critical point is $\beta_c = \ln(1 + \sqrt 2)/2 \approx 0.4407$. Below
it the two chains meet quickly. Near it coalescence slows down, and far
above it the all-$+$ and all-$-$ chains each stay in their own phase for
an exponentially long time. Propp and Wilson handled that case with a
different chain, on the random-cluster representation.</p>
<p>The demo's code draws its $u_t$ from a hash of the time index, so
reusing them costs no memory. Its samples matched the exact distribution
of the two-state chain above, of random $5$-state chains, and of the
magnetisation of the Ising model on a $3 \times 3$ torus, enumerated over
all $512$ states. A $48 \times 48$ torus coalesced in $64$ sweeps at
$\beta = 0.3$ and $1{,}024$ at $\beta = 0.4$, the latter in about
$0.2$ seconds in Node.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cftp_monotone(f, top, bottom) {
  T <- 1
  loop {
    hi <- top; lo <- bottom
    for t = -T .. -1 {
      hi <- f(hi, u[t]); lo <- f(lo, u[t])
    }                      # u[t] fixed once drawn
    if hi = lo: return hi
    T <- 2 * T
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can draw exact samples from the Ising model on a
$48 \times 48$ torus. The demo reports how many sweeps (one sweep is
$48^2$ site updates) the chains from all $+$ and all $-$ needed to meet.
Try values of $\beta$ approaching $0.44$: coalescence takes longer and
longer, and from about $0.43$ the demo often gives up after $4{,}096$
sweeps.</p>
'''
demo_js = ESC + r'''

let cfSeed = 1;
function cfRun(newSeed) {
    if (newSeed) cfSeed = 1 + Math.floor(Math.random() * 1e9);
    const beta = +document.getElementById('cfb').value, L = 48, out = document.getElementById('cfnote');
    document.getElementById('cfbv').textContent = beta.toFixed(3);
    const t0 = performance.now(), r = isingCFTP(L, beta, cfSeed, 4096), ms = performance.now() - t0;
    const cv = document.getElementById('cfcv'), ctx = cv.getContext('2d'), img = ctx.createImageData(L, L);
    const plus = [37, 99, 235], minus = [235, 235, 235];
    for (let i = 0; i < L * L; i++) {
        const c = !r ? [150, 150, 150] : r.spins[i] > 0 ? plus : minus;
        img.data.set([c[0], c[1], c[2], 255], 4 * i);
    }
    ctx.putImageData(img, 0, 0);
    if (!r) { out.textContent = 'No coalescence within 4,096 sweeps at beta ' + beta.toFixed(3) + ': ' + (beta > 0.4407 ? 'above the critical point 0.4407 the all-+ and all-− chains stay in their own phases.' : 'near the critical point 0.4407 the chains take very long to meet.') + ' Lower beta.'; return; }
    const M = r.spins.reduce((a, b) => a + b, 0) / (L * L);
    out.textContent = 'Exact sample at beta ' + beta.toFixed(3) + ': the chains met when started ' + r.sweeps.toLocaleString('en-US') + ' sweeps before time 0 (' + ms.toFixed(0) + ' ms). Magnetisation ' + M.toFixed(3) + '; blue +1, white −1.';
}
'''
demo_html = r'''
<div id="demo">
  <label>beta <input type="range" id="cfb" min="0.05" max="0.48" step="0.005" value="0.38" oninput="document.getElementById('cfbv').textContent = (+this.value).toFixed(3)" onchange="cfRun(false)"/> <span id="cfbv">0.380</span></label>
  <button onClick="cfRun(true)">New sample</button>
  <div><canvas id="cfcv" width="48" height="48" style="width: 288px; height: 288px; image-rendering: pixelated; border: 1px solid gray;"></canvas></div>
  <p id="cfnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1002/(SICI)1098-2418(199608/09)9:1/2%3C223::AID-RSA14%3E3.0.CO;2-O">Exact Sampling with Coupled Markov Chains and Applications to Statistical Mechanics</a> - Propp and Wilson (1996).</li>',
 '<li>Finite Markov Chains and Algorithmic Applications - Häggström (2002), with chapters on the Propp-Wilson algorithm.</li>',
]
page('coupling-from-the-past/index.html', 'Coupling from the Past', body, 'cores/coupling-from-the-past.js', demo_js, demo_html, 'cfRun(false);', further)
