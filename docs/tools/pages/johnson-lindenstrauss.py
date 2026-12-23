import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You know a thousand people, each described by a million numbers, and want
to see who is like whom. Is there a shorter description? Make up new numbers,
each a completely random mixture of the million. With $768$ of these per
person, every distance between two people is right to within $30\%$. You didn't
even have to look at the people.</p>
<p>This post describes the Johnson-Lindenstrauss lemma. Any $n$ points, in however many dimensions, can be
mapped into $k = O(\log n / \varepsilon^2)$ dimensions so that every distance between two of them changes
by at most a factor $1 \pm \varepsilon$. The surprise is that $k$ does not depend on the original dimension
at all. A thousand points in a million dimensions and a thousand points in ten thousand need the same $k$.
And the map is simple: multiply by a random matrix.</p>
<p>Johnson and Lindenstrauss proved it in 1984 as a step in
a question about Lipschitz maps. Since then it has become the standard first step for high-dimensional data. It
speeds up nearest-neighbour search, clustering and least-squares regression, compresses embeddings before
indexing them, and underlies compressed sensing and the sketches of numerical linear algebra.</p>
<p>I like it because
a random matrix, which knows nothing about the points, preserves their geometry anyway.</p>

<h3 id="one-length">One Length</h3>
<p>Let $A$ be a $k \times d$ matrix of independent normal entries with variance $1/k$. For any fixed vector
$x$, each coordinate of $Ax$ is a sum of normals, so it is itself normal with variance $|x|^2/k$. Then
$|Ax|^2 / |x|^2$ is the average of $k$ independent squared standard normals. Its mean is $1$ and its
standard deviation $\sqrt{2/k}$. <a href="../tail-bounds/index.html">Tail Bounds and Amplification</a>, applied to
this average, bounds the chance of a relative error beyond $\varepsilon$ by
$$P\big(\,\big|\,|Ax|^2 - |x|^2\big| &gt; \varepsilon |x|^2\big) \le 2 e^{-k(\varepsilon^2/2 - \varepsilon^3/3)/2}. \tag{1}$$
The bound falls exponentially in $k$. The demo's code measured the spread directly. Over all pairs of $100$
random points, the squared distance ratio had standard deviation $0.297$, $0.163$ and $0.083$ for
$k = 20$, $80$ and $320$, against $\sqrt{2/k} = 0.316$, $0.158$ and $0.079$.</p>

<h3 id="all-pairs">All Pairs at Once</h3>
<p>The map is linear, so the distance between $Ax$ and $Ay$ is the length of $A(x - y)$. Each of the
$\binom n2$ difference vectors fails with at most the probability (1). By the union bound, the chance that any
fails is at most $\binom n2$ times (1), and if that is below $1$ some matrix keeps them all. Write
$c = \varepsilon^2/2 - \varepsilon^3/3$. Since $2\binom n2 = n(n - 1) &lt; n^2$, it is enough that
$n^2 e^{-kc/2} \le 1$, and taking logarithms, $k c / 2 \ge 2 \ln n$:
$$k \ge \frac{4 \ln n}{\varepsilon^2/2 - \varepsilon^3/3},$$
which is the bound in Dasgupta and Gupta's proof.
That is $222$ dimensions for $100$ points at $\varepsilon = 0.5$, and $512$ at $\varepsilon = 0.3$. In
practice, the union bound is generous. At those $k$ the worst of the $4{,}950$ pairs moved by $0.18$ and
$0.12$, and $k = 120$ already kept every pair within $0.3$ for $5$ of $5$ random matrices. Larsen and Nelson
(2017) proved that $\log n / \varepsilon^2$ cannot be improved in general, by any map, linear or not.</p>
<img src="img/ratios.svg" alt="three histograms of projected over original distance for 1770 pairs of points in 500 dimensions: red for k = 20, wide, from 0.51 to 1.71 with 159 pairs outside 0.7 to 1.3; orange for k = 80, from 0.74 to 1.19; blue for k = 320, a narrow peak from 0.86 to 1.14" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="cheaper-matrices">Cheaper Matrices</h3>
<p>Computing $Ax$ costs $O(kd)$. The proof only needs the coordinates of $Ax$ to have the right variance and
light tails, so cheaper matrices work too:</p>
<ul>
<li><em>Random signs</em> (Achlioptas, 2003): entries $\pm 1/\sqrt k$ with equal probability. Or entries
$\sqrt{3/k}$ times $+1$, $0$, $-1$ with probabilities $1/6$, $2/3$, $1/6$, which skips two thirds of the work. The
demo's sparse matrices matched the Gaussian ones' spread at every $k$ tested, and at the proof's $k$ the
worst pair moved by $0.18$ and $0.12$.</li>
<li><em>The fast JL transform</em> (Ailon and Chazelle, 2009): flip signs randomly, apply a Hadamard
transform, which spreads every vector's mass over all coordinates in $O(d \log d)$ like <a href="../fft/index.html">Fast Fourier Transform</a>, and then sample a few coordinates.</li>
<li><em>Sparse and streaming</em>: <a href="../count-sketch/index.html">AMS and Count Sketch</a> is a projection
by random signs onto a few coordinates, kept up to date as a stream goes by. Its estimate of the sum of
squared frequencies is the squared length of the projected vector.</li>
</ul>

<h3 id="what-it-keeps">What It Keeps</h3>
<p>Distances within $1 \pm \varepsilon$ also keep inner products to within $\varepsilon$ times the
product of the lengths, angles approximately, and any structure stated through distances: clusters, the
minimum spanning tree's weight, the cost of $k$-means. Nearest neighbours survive if they are clearly nearer
than the rest. In $10$ clusters of $1{,}000$-dimensional points, each point's nearest neighbour after projection was
in its own cluster for $32\%$, $72\%$, $99\%$ and $100\%$ of the points at $k = 2$, $5$, $20$ and $80$. The
lemma does not keep exact nearest neighbours among points that are all about equally far apart, as random
high-dimensional points are. A $1 \pm \varepsilon$ error is then larger than the gaps between them.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>jl_project(points x_1..x_n in R^d, eps) {
  k <- ceil(4 * ln n / (eps^2/2 - eps^3/3))
  A <- k x d matrix of independent N(0, 1/k) entries     # or random signs / sqrt(k)
  return A * x_1, ..., A * x_n                               # O(n k d)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can choose the number of points, their dimension and the target $k$, and see the distribution
of distance ratios over all pairs, for Gaussian or sparse sign matrices.</p>
'''
demo_js = ESC + r'''

let jlX = null, jlKey = '';
function jlRun() {
    const n = Math.floor(Number(document.getElementById('jln').value)), d = Math.floor(Number(document.getElementById('jld').value)), k = Math.floor(Number(document.getElementById('jlk').value)), kind = document.getElementById('jlm').value, out = document.getElementById('jlout');
    if (!(n >= 2 && n <= 300 && d >= 1 && d <= 20000 && k >= 1 && k <= 4000 && n * d <= 2e6 && n * d * k <= 3e8)) { out.textContent = 'Use 2 to 300 points, up to 20,000 dimensions and k up to 4,000, with points × dimensions × k at most 300 million.'; return; }
    if (jlKey !== n + ',' + d) { const rnd = seeded(n * 7919 + d); jlX = Array.from({ length: n }, () => Float64Array.from({ length: d }, () => gaussian(rnd))); jlKey = n + ',' + d; }
    const t0 = performance.now(), A = kind === 'sparse' ? sparseMatrix(k, d, k) : gaussianMatrix(k, d, k), Y = jlX.map(x => project(A, x)), ms = performance.now() - t0;
    const r = distortion(jlX, Y), lo = Math.min(0.4, r.lo), hi = Math.max(1.6, r.hi), B = 60, h = new Array(B).fill(0);
    r.ratios.forEach(v => { const b = Math.min(B - 1, Math.floor((v - lo) / (hi - lo) * B)); h[b]++; });
    const W = 440, H = 180, top = Math.max(...h), X = v => 10 + (v - lo) / (hi - lo) * (W - 20);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 30) + '" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    h.forEach((v, b) => { const x = 10 + b * (W - 20) / B, y = H - v / top * (H - 10); svg += '<rect x="' + x.toFixed(1) + '" y="' + y.toFixed(1) + '" width="' + ((W - 20) / B - 0.5).toFixed(1) + '" height="' + (H - y).toFixed(1) + '" fill="#2962ff" fill-opacity="0.6"/>'; });
    [1 - 0.3, 1, 1 + 0.3].forEach(v => svg += '<line x1="' + X(v) + '" y1="0" x2="' + X(v) + '" y2="' + H + '" stroke="gray" stroke-dasharray="4 3"/><text x="' + X(v) + '" y="' + (H + 16) + '" text-anchor="middle" font-size="11" fill="gray">' + v + '</text>');
    svg += '</svg>';
    const need = [0.5, 0.3, 0.1].map(e => 'ε = ' + e + ': k = ' + jlDimension(n, e).toLocaleString('en-US')).join(', ');
    out.innerHTML = svg + '<p>' + r.ratios.length.toLocaleString('en-US') + (r.ratios.length === 1 ? ' pair' : ' pairs') + ', from ' + d.toLocaleString('en-US') + ' to ' + k.toLocaleString('en-US') + ' dimensions (' + (kind === 'sparse' ? 'sparse signs' : 'Gaussian') + ', ' + ms.toFixed(0) + ' ms). Distance ratios from ' + r.lo.toFixed(3) + ' to ' + r.hi.toFixed(3) + ': every pair within ε = ' + r.eps.toFixed(3) + '. The proof asks for ' + need + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  points <input id="jln" value="100" size="4"/> dimension <input id="jld" value="2000" size="6"/> k <input id="jlk" value="100" size="5"/>
  <select id="jlm" onchange="jlRun()"><option value="gauss">Gaussian</option><option value="sparse">sparse signs</option></select>
  <button onClick="jlRun()">Project</button>
  <div id="jlout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1090/conm/026/737400">Extensions of Lipschitz Mappings into a Hilbert Space</a> - Johnson and Lindenstrauss (1984), Contemporary Mathematics 26.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/rsa.10073">An Elementary Proof of a Theorem of Johnson and Lindenstrauss</a> - Dasgupta and Gupta (2003), Random Structures and Algorithms.</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/S0022-0000(03)00025-4">Database-Friendly Random Projections: Johnson-Lindenstrauss with Binary Coins</a> - Achlioptas (2003).</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/060673096">The Fast Johnson-Lindenstrauss Transform and Approximate Nearest Neighbors</a> - Ailon and Chazelle (2009).</li>',
 '<li><a rel="external" href="https://doi.org/10.1109/FOCS.2017.64">Optimality of the Johnson-Lindenstrauss Lemma</a> - Larsen and Nelson (2017).</li>',
]
page('johnson-lindenstrauss/index.html', 'Johnson-Lindenstrauss Random Projections', body, 'cores/johnson-lindenstrauss.js', demo_js, demo_html, 'jlRun();', further)
