import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Frost on a window, lightning, and the dark ferns you sometimes find
between two layers of stone all branch in the same way. No plan tells them
where to branch. Take one fixed grain, let others stumble in at random, and
freeze each where it first touches. The branches come by themselves.</p>
<p>This is diffusion-limited aggregation (DLA): release
particles one at a time, let each wander at random until it touches a
growing cluster, and fix it there. Witten and Sander introduced the
model in 1981, and its branching, fern-like clusters turned out to match
a remarkable range of real growth: mineral dendrites on rock, zinc
deposited by electrolysis, the fingers that form when water is pushed
into oil between glass plates (viscous fingering), lightning and
electrical breakdown, and bacterial colonies on poor nutrient. All are processes in which growth is fed by something
that diffuses, and the shape follows from that alone.</p>
<p>I like it because
it needs no rule about branching at all: the branches are made by
nothing but chance, and by the shadow that the tips cast.</p>

<h3 id="why-it-branches">Why It Branches</h3>
<p>A random walker coming in from far away is far more likely to touch
a protruding tip than to find its way into the gap between two arms: on
its way in, it almost always brushes against an arm first. So tips grow
faster than the fjords between them, and any small bump becomes a new
tip.</p>
<p>This is the same instability that makes a lightning bolt fork, and
it is why DLA clusters stay open however large they grow. Their mass
inside radius $r$ grows like $r^D$ with $D \approx 1.71$ in the plane,
less than the $2$ of a filled disc. Double the radius, and a disc holds
four times as much, but the cluster only $3.3$ times:</p>
<img src="img/cluster.svg" alt="a diffusion-limited aggregation cluster of 4,000 particles, with long branching arms radiating from the seed, coloured from dark blue for the earliest particles at the centre to light blue for the latest at the tips" style="display: block; width: 55%; margin: 2em auto;"/>
<p>Early particles (dark) built the core; the latest (light) are almost
all at the tips. The fjords stop growing early, screened by the arms
around them.</p>

<h3 id="making-it-fast">Making It Fast</h3>
<p>A plain walker released far away can take a very long time to arrive,
and may never. Three standard tricks fix this without changing what
grows:</p>
<ul>
<li><strong>Start close.</strong> Release each walker on a circle a few
cells outside the cluster's current radius, since a walker coming from
infinity would cross that circle at a uniformly random point first.</li>
<li><strong>Give up on strays.</strong> Restart walkers that wander too
far away.</li>
<li><strong>Jump.</strong> While a walker is far from the cluster, let
it jump to a random point on the largest circle around it that stays
clear of the cluster, which is where a walk started at its centre would
first leave that circle, up to the lattice's rounding.</li>
</ul>
<p>The demo's code
grew $6{,}000$ particles in under $0.2$ seconds this way.</p>
<p>Its tests checked that every particle stuck next to an earlier one,
and fitted the mass-radius dimension of three clusters at $1.69$, $1.68$
and $1.67$, close to the accepted $1.71$. As a control, Eden growth,
which adds each new particle at a random empty site on the cluster's
edge with no walk at all, gave a compact blob of dimension $1.99$: the
diffusion is what makes the fractal. Lowering the probability that a
walker sticks on first contact lets walkers penetrate further before
attaching, and gives thicker, denser clusters.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>dla(N) {
  cluster <- { origin }; r_max <- 0
  while |cluster| < N {
    p <- random point on the circle of radius r_max + 5
    loop {
      if |p| > kill radius: start a new walker
      if |p| > r_max + 4: jump p by |p| - r_max - 2
                          in a random direction
      else if p touches the cluster {
        add p; r_max <- max(r_max, |p|); break
      }
      else: step p to a random neighbour
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can grow a cluster and watch it, coloured by arrival time,
and change the probability that a walker sticks when it first touches
the cluster.</p>
'''
demo_js = ESC + r'''

let dlTimer = null;
function dlRun() {
    if (dlTimer) clearTimeout(dlTimer);
    const N = +document.getElementById('dln').value, p = +document.getElementById('dlp').value, S = 401;
    const cv = document.getElementById('dlcv'), ctx = cv.getContext('2d'), img = ctx.createImageData(S, S);
    ctx.clearRect(0, 0, S, S);
    // grow the whole cluster first, recording arrivals; then reveal them over a second or so
    const arrivals = [], rnd = Math.random;
    const t0 = performance.now();
    const r = p >= 1 ? dla(N, S, rnd, (x, y, k) => arrivals.push(x, y)) : dlaSticky(N, S, p, (x, y) => arrivals.push(x, y));
    const ms = performance.now() - t0;
    const total = arrivals.length / 2;
    let shown = 0;
    const frame = () => {
        const upto = Math.min(total, shown + Math.ceil(total / 60));
        for (let k = shown; k < upto; k++) {
            const x = arrivals[2 * k], y = arrivals[2 * k + 1], t = k / Math.max(1, total);
            img.data.set([70 + 185 * t, 130 + 110 * t, 255, 255], 4 * (y * S + x));      // blue at the core to near white at the tips
        }
        img.data.set([255, 80, 40, 255], 4 * (200 * S + 200));
        shown = upto; ctx.putImageData(img, 0, 0);
        if (shown < total) dlTimer = setTimeout(frame, 16);
    };
    frame();
    const pts = r.pts, D = massRadiusDimension(pts, 5, r.rmax / 2);
    document.getElementById('dlnote').textContent = r.n.toLocaleString('en-US') + ' particles, radius ' + r.rmax.toFixed(0) + ', grown in ' + ms.toFixed(0) + ' ms; mass-radius dimension ' + D.toFixed(2) + (p < 1 ? ' with sticking probability ' + p : '') + '.' + (r.n < N ? ' The cluster reached the edge of the grid before ' + N.toLocaleString('en-US') + ' particles.' : '');
}
// the same growth, but a walker that touches the cluster only sticks with probability p, and otherwise keeps walking
function dlaSticky(N, S, p, onStick) {
    const grid = new Uint8Array(S * S), c = S >> 1, idx = (x, y) => y * S + x, near = (x, y) => grid[idx(x + 1, y)] | grid[idx(x - 1, y)] | grid[idx(x, y + 1)] | grid[idx(x, y - 1)];
    grid[idx(c, c)] = 1; let rmax = 1, n = 1; const pts = [[0, 0]];
    while (n < N) {
        const launch = rmax + 5, kill = Math.min(c - 3, 3 * rmax + 20); if (launch >= c - 3) break;
        const a = 2 * Math.PI * Math.random(); let x = Math.round(c + launch * Math.cos(a)), y = Math.round(c + launch * Math.sin(a));
        for (;;) {
            const dx = x - c, dy = y - c, r = Math.hypot(dx, dy);
            if (r > kill) break;
            if (r > rmax + 4) { const j = Math.floor(r - rmax - 2), b = 2 * Math.PI * Math.random(); x = Math.round(x + j * Math.cos(b)); y = Math.round(y + j * Math.sin(b)); continue; }
            if (near(x, y) && Math.random() < p) { grid[idx(x, y)] = 1; n++; pts.push([dx, dy]); if (r > rmax) rmax = r; onStick(x, y); break; }
            let nx = x, ny = y; const k = Math.floor(4 * Math.random()); if (k === 0) nx++; else if (k === 1) nx--; else if (k === 2) ny++; else ny--;
            if (!grid[idx(nx, ny)]) { x = nx; y = ny; }
        }
    }
    return { n, rmax, pts };
}
'''
demo_html = r'''
<div id="demo">
  <label>particles <select id="dln"><option>2000</option><option selected>8000</option><option>20000</option></select></label>
  <label>sticking probability <select id="dlp"><option selected>1</option><option>0.3</option><option>0.05</option></select></label>
  <button onClick="dlRun()">Grow</button>
  <div><canvas id="dlcv" width="401" height="401" style="width: 401px; max-width: 100%; border: 1px solid gray; background: #111;"></canvas></div>
  <p id="dlnote"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1103/PhysRevLett.47.1400">Diffusion-Limited Aggregation, a Kinetic Critical Phenomenon</a> - Witten and Sander (1981).</li>',
 '<li><a rel="external" href="https://doi.org/10.1103/PhysRevB.27.5686">Diffusion-Limited Aggregation</a> - Witten and Sander (1983), the longer treatment.</li>',
]
page('diffusion-limited-aggregation/index.html', 'Diffusion-Limited Aggregation', body, 'cores/diffusion-limited-aggregation.js', demo_js, demo_html, 'dlRun();', further)
