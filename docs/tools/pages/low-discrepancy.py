import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to know the average depth of a lake and may drop a plumb line
a few hundred times. Drop it at random, and some spots are measured twice
while whole bays are missed. Is there an order in which every new drop
goes where the largest gap is?</p>
<p>Low-discrepancy sequences are such orders. They are deterministic points
that fill a square or cube more evenly than random ones: the van der
Corput sequence, its multidimensional form the Halton sequence, and
Roberts' R2 sequence. Averaging a function over random points estimates
its integral with an error that falls like $1 / \sqrt{n}$, so each extra
digit of accuracy costs a hundred times more points. Over a
low-discrepancy sequence the error falls almost like $1 / n$, which is
called quasi-Monte Carlo. Option pricing, rendering (where the samples
are pixel and light positions), uncertainty quantification and
sensitivity analysis use these points, and they also make good
"random-looking" layouts that never clump. Van der Corput described his
sequence in 1935 and Halton his in 1960. I like the van der Corput
sequence because it comes from writing a counter in binary and reading
the digits backwards.</p>

<h3 id="mirrored-digits">Mirrored Digits</h3>
<p>Write $i$ in base $b$, $i = \sum_k d_k b^k$, and reflect the digits
about the point: $\phi_b(i) = \sum_k d_k b^{-k-1}$. In base $2$ the
integers $1, 2, 3, 4, 5, 6, 7$ are $1, 10, 11, 100, 101, 110, 111$ and
become $0.1, 0.01, 0.11, 0.001, 0.101, 0.011, 0.111$ in binary:
$$\tfrac12, \tfrac14, \tfrac34, \tfrac18, \tfrac58, \tfrac38, \tfrac78, \dots$$
$6$, for example, is $110$ in binary. Read backwards that is $011$, and
$0.011$ stands for $\frac14 + \frac18 = \frac38$.
Each new point lands in the largest gap left so far, and the first $b^k$
points hit each interval $[j/b^k, (j+1)/b^k)$ exactly once: the lowest
digit of $i$, which changes fastest, becomes the most significant digit
of the point. For more dimensions, the Halton sequence uses a different
prime base for each coordinate: $(\phi_2(i), \phi_3(i), \phi_5(i), \dots)$.
Coprime bases keep the coordinates from lining up.</p>
<p>The R2 sequence instead adds a fixed step to each coordinate and keeps
the fractional part: $x_i = (0.5 + i \alpha_1, 0.5 + i \alpha_2) \bmod 1$
with $\alpha_1 = 1/\rho$, $\alpha_2 = 1/\rho^2$ and $\rho \approx 1.3247$
the plastic number, the real root of $x^3 = x + 1$. In one dimension the
golden ratio gives the most even additive sequence, and Roberts
proposed the plastic number as its two-dimensional analogue in
2018.</p>
<img src="img/points.svg" alt="three unit squares with 256 points each: random points with clumps and gaps, Halton points spread evenly, and R2 points in an even, slightly lattice-like pattern" style="display: block; width: 75%; margin: 2em auto;"/>

<h3 id="discrepancy-and-error">Discrepancy and Error</h3>
<p>The <em>star discrepancy</em> $D^*_n$ of $n$ points measures how
unevenly they fill the square: the largest difference, over all boxes
$[0, x) \times [0, y)$, between the box's area and the share of points
inside it. Random points have $D^*_n \approx 1/\sqrt{n}$; for Halton points
in $d$ dimensions it is $O((\log n)^d / n)$. The Koksma-Hlawka
inequality bounds the integration error by $D^*_n$ times the variation
of the function, so lower discrepancy means a smaller error for every
function of bounded variation, with no randomness involved. For $256$
points the star discrepancy is $0.019$ for Halton, $0.023$ for R2 and
$0.075$ for one random set.</p>
<p>Integrating $e^{x+y}$ over the unit square with $4096$ points,
random points err by $2.1 \cdot 10^{-2}$ (root mean square over $30$
runs), Halton by $2.0 \cdot 10^{-3}$ and R2 by $1.1 \cdot 10^{-3}$. Going
from $1024$ to $16{,}384$ Halton points divides the error by $11$, close
to the factor $16$ of a $1/n$ rate; random points would divide it by
about $4$. The $(\log n)^d$ factor grows with the dimension, and plain
Halton points develop visible correlations in high dimensions, which is
why practice uses scrambled Halton or Sobol sequences there, and
randomised QMC to get error bars back.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>radical_inverse(i, b) {
  x <- 0; f <- 1 / b
  while i > 0 { x <- x + (i mod b) * f; i <- floor(i / b); f <- f / b }
  return x
}
halton(i, d) = (radical_inverse(i, 2), radical_inverse(i, 3), ..., radical_inverse(i, p_d))
r2(i) = ((0.5 + i / rho) mod 1, (0.5 + i / rho^2) mod 1)
</code></pre>

<h3 id="demo">Demo</h3>
<p>Choose a point set and a number of points; the square shows them, and
the chart below plots the error of each method integrating the chosen
function as $n$ doubles from $16$ to $16{,}384$, on log-log axes (random
points: one run, so its line wobbles).</p>
'''
demo_js = ESC + r'''

const LD_F = [
    { name: 'e^(x + y)', f: (x, y) => Math.exp(x + y), I: (Math.E - 1) ** 2 },
    { name: 'a smooth bump', f: (x, y) => Math.exp(-((x - 0.5) ** 2 + (y - 0.5) ** 2) * 8), I: (() => { const e = t => { let s = 0; for (let k = 0; k < 20000; k++) { const x = (k + 0.5) / 20000; s += Math.exp(-((x - 0.5) ** 2) * 8); } return s / 20000; }; const v = e(); return v * v; })() },
    { name: 'the disc x^2 + y^2 < 1 (pi / 4)', f: (x, y) => x * x + y * y < 1 ? 1 : 0, I: Math.PI / 4 },
];
function ldPoints(kind, n) { return Array.from({ length: n }, (_, i) => kind === 'random' ? [Math.random(), Math.random()] : kind === 'r2' ? r2(i) : halton(i + 1, 2)); }
function ldDraw() {
    const kind = document.getElementById('ldk').value, n = +document.getElementById('ldn').value, F = LD_F[+document.getElementById('ldf').value];
    const S = 260, P = ldPoints(kind, n);
    let svg = '<svg viewBox="0 0 ' + (S + 20) + ' ' + (S + 20) + '" width="' + (S + 20) + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" aria-label="the points">';
    svg += '<rect x="10" y="10" width="' + S + '" height="' + S + '" fill="none" stroke="#999999"/>';
    const r = n > 1000 ? 1 : n > 300 ? 1.6 : 2.4;
    P.forEach(([x, y]) => svg += '<circle cx="' + (10 + x * S).toFixed(1) + '" cy="' + (10 + (1 - y) * S).toFixed(1) + '" r="' + r + '" fill="black"/>');
    document.getElementById('ldfig').innerHTML = svg + '</svg>';
    // the error chart
    const ns = [], E = { random: [], halton: [], r2: [] };
    for (let m = 16; m <= 16384; m *= 2) { ns.push(m); for (const k in E) E[k].push(Math.max(Math.abs(estimate(F.f, m, k) - F.I), 1e-9)); }
    const W = 480, L = 50, R = 460, T = 10, B = 200, lx = v => L + Math.log2(v / 16) / 10 * (R - L);
    const lo = -8, hi = 0, ly = e => T + (hi - Math.max(lo, Math.log10(e))) / (hi - lo) * (B - T);
    let g = '<svg viewBox="0 0 ' + W + ' 240" width="' + W + '" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="integration error against the number of points">';
    g += '<line x1="' + L + '" y1="' + B + '" x2="' + R + '" y2="' + B + '" stroke="#999999"/><line x1="' + L + '" y1="' + T + '" x2="' + L + '" y2="' + B + '" stroke="#999999"/>';
    [[0, /*math 10 gray end 1*/''], [-2, /*math 10 gray end 10^{-2}*/''], [-4, /*math 10 gray end 10^{-4}*/''], [-6, /*math 10 gray end 10^{-6}*/''], [-8, /*math 10 gray end 10^{-8}*/'']].forEach(([p, power]) => g += '<g transform="translate(' + (L - 5) + ',' + (ly(10 ** p) + 4) + ')">' + power + '</g>');
    [16, 128, 1024, 16384].forEach(m => g += '<text x="' + lx(m) + '" y="' + (B + 14) + '" text-anchor="middle" font-size="10" fill="gray">' + m + '</text>');
    g += '<text x="' + ((L + R) / 2) + '" y="' + (B + 30) + '" text-anchor="middle" font-size="11" fill="gray">points</text>';
    [['random', 'black', 'random'], ['halton', 'blue', 'Halton'], ['r2', 'red', 'R2']].forEach(([k, c, name], i) => {
        g += '<path d="M' + ns.map((m, j) => lx(m).toFixed(1) + ',' + ly(E[k][j]).toFixed(1)).join(' L') + '" fill="none" stroke="' + c + '" stroke-width="1.5"/>';
        g += '<text x="' + (R - 4) + '" y="' + (T + 14 + 16 * i) + '" text-anchor="end" font-size="12" fill="' + c + '">' + name + '</text>';
    });
    document.getElementById('lderr').innerHTML = g + '</svg>';
    const est = estimate(F.f, n, kind);
    document.getElementById('ldnote').textContent = n + ' ' + (kind === 'random' ? 'random' : kind === 'r2' ? 'R2' : 'Halton') + ' points: the integral of ' + F.name + ' is ' + F.I.toFixed(6) + ', the estimate ' + est.toFixed(6) + ', error ' + Math.abs(est - F.I).toExponential(1) + '; star discrepancy ' + (n <= 512 ? starDiscrepancy(ldPoints(kind, n)).toFixed(4) : 'not computed above 512 points (it is slow)');
}
'''
demo_html = r'''
<div id="demo">
  <label>points <select id="ldk" onchange="ldDraw()"><option value="random">random</option><option value="halton" selected>Halton</option><option value="r2">R2</option></select></label>
  <label>n <select id="ldn" onchange="ldDraw()"><option>64</option><option selected>256</option><option>1024</option><option>4096</option></select></label>
  <label>function <select id="ldf" onchange="ldDraw()"><option value="0" selected>e^(x + y)</option><option value="1">a smooth bump</option><option value="2">the quarter disc</option></select></label>
  <button onClick="ldDraw()">Redraw</button>
  <div id="ldfig"></div>
  <p id="ldnote"></p>
  <div id="lderr"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01386213">On the Efficiency of Certain Quasi-Random Sequences of Points in Evaluating Multi-Dimensional Integrals</a> - Halton (1960).</li>',
 '<li>The Unreasonable Effectiveness of Quasirandom Sequences - Martin Roberts (2018), the blog post that introduced the R2 sequence.</li>',
 '<li>Random Number Generation and Quasi-Monte Carlo Methods - Harald Niederreiter (SIAM, 1992), the standard reference.</li>',
]
page('low-discrepancy/index.html', 'Low-Discrepancy Sequences', body, 'cores/low-discrepancy.js', demo_js, demo_html, 'ldDraw();', further)
