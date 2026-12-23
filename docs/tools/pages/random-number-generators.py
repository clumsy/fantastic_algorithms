import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Start with $0$, and again and again multiply by $5$, add $3$ and keep the
remainder modulo $16$. You get $3, 2, 13, 4, 7, 6, 1, 8, 11, 10, 5, 12$ and so
on. It looks random. Now look at which ones are odd: odd, even, odd, even, all
the way. The numbers a computer calls random are made just like this, only
better hidden.</p>
<p>This post describes how programs make random numbers without any randomness. A
pseudorandom number generator keeps a small state, a few words of memory. It updates the state with a
fixed step and turns each new state into an output. Everything is fixed by the seed, the starting
state. Simulations, games, shuffles and the sampling posts on this site all need these numbers, and the
results are only as good as the generator.</p>
<p>The post goes from the linear congruential generator of the 1950s
to xorshift, xoshiro and PCG, which are used today. It also covers how to test a generator,
how to turn its bits into integers and floats without bias, and why none of them may be used for
secrets.</p>
<p>I like the topic because each generator's weakness is visible in a single picture or in four
outputs, once you know where to look.</p>

<h3 id="linear-congruential">Linear Congruential Generators</h3>
<p>The oldest design that is still common is $x \leftarrow (a x + c) \bmod m$. With $m = 2^{32}$ the
modulus is free on any 32-bit processor. Hull and Dobell (1962) showed when the period is the full $m$:
$c$ must be odd and $a \equiv 1 \pmod 4$. Two problems remain:</p>
<ul>
<li><em>Low bits.</em> Bit $k$ of the state depends only on bits $0..k$, so it repeats every
$2^{k+1}$ steps. The lowest bit alternates $0, 1, 0, 1$. Pairs of consecutive low 4-bit values take only
$16$ of the $256$ possible combinations. Code that uses <code>rand() % 2</code> or <code>rand() % 16</code> on such a
generator gets these patterns. Real LCGs use $m = 2^{64}$ and output only the high bits.</li>
<li><em>Planes.</em> Marsaglia (1968) showed that consecutive $d$-tuples of any LCG lie on a few
parallel hyperplanes. For IBM's RANDU, $x \leftarrow 65539\,x \bmod 2^{31}$, it is extreme. Since
$65539 = 2^{16} + 3$, every output obeys $x_{k+2} = 6 x_{k+1} - 9 x_k$, and all triples lie on
$15$ planes:</li>
</ul>
<img src="img/planes.svg" alt="left, 4000 triples of RANDU outputs viewed edge-on to the planes 9x - 6y + z = constant, forming 15 horizontal lines; middle, the same view of xoshiro128** triples, an even cloud; right, a 16 by 16 grid of pairs of low 4-bit LCG outputs with only 16 cells filled, in a lattice" style="display: block; width: 95%; margin: 2em auto;"/>
<p>An LCG can also <em>jump</em>. Applying $x \mapsto a x + c$ twice gives
$x \mapsto a^2 x + (a c + c)$, which is again affine. So
<a href="../binary-exponentiation/index.html">Binary Exponentiation</a> on these pairs jumps $n$ steps ahead
in $O(\log n)$. Parallel simulations use this to give each worker its own stretch of one sequence.
Jumping $2^{32}$ steps of the 32-bit generator gives the identity map, as full period demands.</p>

<h3 id="xorshift-and-xoshiro">Xorshift and Xoshiro</h3>
<p>Marsaglia's xorshift (2003) uses shifts and XORs only:
<code>x ^= x &lt;&lt; 13; x ^= x &gt;&gt; 17; x ^= x &lt;&lt; 5</code>.
Each step is a linear map on the state bits over GF(2), arithmetic where $1 + 1 = 0$. For the right
shift amounts the map cycles through all $2^{32} - 1$ nonzero states, and it is very fast. But
linearity is easy to spot. Every output bit, taken over time, satisfies a recurrence of order $32$, and
<a href="../berlekamp-massey/index.html">Berlekamp-Massey</a> finds it from $64$ bits. A random sequence
of $600$ bits needs a recurrence of order about $300$.</p>
<p>That is the linear complexity test, and pure xorshift
generators fail it.</p>
<p>Blackman and Vigna's xoshiro family keeps a larger linear state, $128$ or $256$ bits with period
$2^{128} - 1$ or $2^{256} - 1$, and passes it through a <em>scrambler</em>. For xoshiro128** the
output is $\text{rotl}(5 s_1, 7) \cdot 9$. The multiplications mix bits nonlinearly, so the output's
linear complexity looks random, and xoshiro passes the big test suites, TestU01 and PractRand. It is the
default in several languages' standard libraries. O'Neill's PCG goes the other way. A 64-bit LCG
moves the state, and the output function xorshifts the high bits and rotates them by an amount read from the
top $5$ bits, which hides both the planes and the weak low bits.</p>

<h3 id="testing">Testing a Generator</h3>
<p>No finite test proves a generator good. A test can only find a pattern that a given use would
trip over. The serial test is a simple one. Take $d$ consecutive outputs, keep a few bits of each, and
count how often each of the $2^{d \cdot \text{bits}}$ patterns occurs. For a good generator the chi-square
statistic is close to the number of cells, within a few standard deviations. On $600{,}000$ triples of the top $4$ bits
and $300{,}000$ pairs of the low $4$ bits, measured as standard deviations from that:</p>
<ul>
<li>RANDU: $2{,}496$ on the triples, $3.4$ million on the low-bit pairs.</li>
<li>The 32-bit LCG: $0$ on the high-bit triples, which look fine, and $411{,}800$ on the low-bit pairs.</li>
<li>xorshift32, xoshiro128** and PCG32: between $-1$ and $2$ on all three tests.</li>
</ul>
<p>Xorshift32 passes these, yet fails linear complexity. TestU01's BigCrush (L'Ecuyer and Simard, 2007) runs
$106$ tests of this kind, and a generator for serious simulation should pass all of them.</p>

<h3 id="from-bits-to-numbers">From Bits to Numbers</h3>
<ul>
<li><em>Floats in $[0, 1)$</em>: take $53$ random bits and multiply by $2^{-53}$. Every result is then a
multiple of $2^{-53}$, equally likely, and $1$ never appears. Dividing a 32-bit output by $2^{32}$ leaves
the low $21$ bits of the double empty.</li>
<li><em>Integers in $[0, n)$</em>: <code>x % n</code> is biased whenever $n$ does not divide $2^{32}$. The
first $2^{32} \bmod n$ values get one extra chance. For $n = 3 \times 10^9$ the low $1.29$ billion values
are twice as likely as the rest, and $60.4\%$ of draws landed in that bottom $43\%$ of the range. Lemire's
method takes the high $32$ bits of the 64-bit product $x \cdot n$ instead. It rejects only the few $x$
whose low half falls below $2^{32} \bmod n$, so it is exactly uniform and almost never divides. Its draws
put $43.2\%$ in the bottom $43\%$. <a href="../knuth-yao/index.html">Exact Sampling from Random Bits (Knuth-Yao)</a> and the Fast Dice
Roller go further and spend the fewest possible bits.</li>
<li><em>Seeding</em>: fill a large state from one number with a separate mixer, such as splitmix, so
that seeds $1$ and $2$ give unrelated states. Never seed with all zeros: a linear generator stays at
zero for ever.</li>
</ul>

<h3 id="not-for-secrets">Not for Secrets</h3>
<p>Every generator above is predictable from its output. The NR LCG's output is its whole state, so one
output gives all the following ones.</p>
<p>Xoshiro takes slightly more effort. Undo the scrambler by multiplying by the inverses of
$9$ and $5$ modulo $2^{32}$ and rotating back, and each output gives $32$ linear equations over GF(2) in the
$128$ state bits. Four outputs give $128$ equations, and Gaussian elimination solves them. In $40$ of $40$
runs the demo's code recovered the state from four outputs and predicted the next $1{,}000$. Keys, tokens, nonces and
shuffles that someone could profit from predicting need a cryptographic generator, such as the operating
system's, or a stream cipher like <a href="../chacha20/index.html">ChaCha20</a>.</p>
<p>The tests also checked the reference outputs published for each generator, the low-bit periods,
Hull-Dobell's conditions against brute force for all moduli up to $2^{12}$, jumps against
stepping, and RANDU's plane equation on $30{,}000$ consecutive triples.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>xoshiro128ss(s[0..3]) {               # 32-bit words, not all zero
  result <- rotl(s[1] * 5, 7) * 9      # the scrambler
  t <- s[1] << 9
  s[2] ^= s[0]; s[3] ^= s[1]; s[1] ^= s[2]; s[0] ^= s[3]
  s[2] ^= t; s[3] <- rotl(s[3], 11)    # the linear step
  return result
}
bounded(n) {                          # uniform in [0, n), Lemire
  x <- next(); m <- x * n             # 64-bit product
  if low32(m) < n {
    t <- (2^32 - n) mod n
    while low32(m) < t { x <- next(); m <- x * n }
  }
  return high32(m)
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can pick a generator and a seed and see its pairs or triples as points, with serial test
scores. Beneath that, four outputs of xoshiro128** are enough to predict the rest.</p>
'''
demo_js = ESC + r'''

const RG_GENS = { randu: ['RANDU', s => randu(s)], lcg: ['LCG mod 2^32', s => lcg32(s)], xorshift: ['xorshift32', s => xorshift32(s)], xoshiro: ['xoshiro128**', s => xoshiro128ss(s)], pcg: ['PCG32', s => pcg32(s)] };
function rgSeed() { const v = Math.floor(Number(document.getElementById('rgseed').value)); return isFinite(v) ? v >>> 0 : 1; }
function rgRun() {
    const key = document.getElementById('rggen').value, view = document.getElementById('rgview').value, [name, mk] = RG_GENS[key], seed = rgSeed();
    const cv = document.getElementById('rgcv'), g = cv.getContext('2d'), W = cv.width, H = cv.height, gen = mk(seed);
    g.fillStyle = getComputedStyle(document.body).backgroundColor || 'white'; g.fillRect(0, 0, W, H);
    g.fillStyle = key === 'randu' || key === 'lcg' ? '#d63031' : '#2962ff';
    if (view === 'planes') {                 // triples viewed along the RANDU plane normal (9, -6, 1)
        const n = [9, -6, 1], nn = Math.hypot(...n), u1 = n.map(c => c / nn), v = [2, 3, 0], u2r = [n[1] * v[2] - n[2] * v[1], n[2] * v[0] - n[0] * v[2], n[0] * v[1] - n[1] * v[0]], l2 = Math.hypot(...u2r), u2 = u2r.map(c => c / l2);
        const pts = []; for (let i = 0; i < 6000; i++) { const p = [gen() / 4294967296, gen() / 4294967296, gen() / 4294967296]; pts.push([p[0] * u2[0] + p[1] * u2[1] + p[2] * u2[2], p[0] * u1[0] + p[1] * u1[1] + p[2] * u1[2]]); }
        const xs = pts.map(p => p[0]), ys = pts.map(p => p[1]), x0 = Math.min(...xs), x1 = Math.max(...xs), y0 = Math.min(...ys), y1 = Math.max(...ys);
        pts.forEach(([a, b]) => g.fillRect(5 + (a - x0) / (x1 - x0) * (W - 10), H - 5 - (b - y0) / (y1 - y0) * (H - 10), 1.5, 1.5));
    } else if (view === 'low') {             // pairs of the low 4 bits
        const seen = new Set(); let prev = gen() & 15; for (let i = 0; i < 20000; i++) { const x = gen() & 15; seen.add(prev * 16 + x); prev = x; }
        const c = W / 16; seen.forEach(k => g.fillRect((k >> 4) * c + 1, H - ((k & 15) + 1) * c + 1, c - 2, c - 2));
    } else {                                 // pairs of whole outputs
        for (let i = 0; i < 8000; i++) { const a = gen() / 4294967296, b = gen() / 4294967296; g.fillRect(a * W, H - b * H, 1.5, 1.5); }
    }
    const z = [serialChiSquare(mk(seed), 300000, 3, 4, 28).z, serialChiSquare(mk(seed), 150000, 2, 4, 0).z, serialChiSquare(mk(seed), 150000, 1, 8, 0).z];
    const L = linearComplexity(bitStream(mk(seed), 0, 400)), verdict = z.every(v => Math.abs(v) < 5) ? 'passes' : 'fails';
    document.getElementById('rgout').innerHTML = '<p>' + name + ', seed ' + seed + '. Serial test, in standard deviations from a good generator: high-bit triples ' + z[0].toFixed(1) + ', low-bit pairs ' + z[1].toFixed(1) + ', low byte ' + z[2].toFixed(1) + ' (' + verdict + '). Linear complexity of the lowest bit over 400 outputs: ' + L + (L === 0 ? ', because that bit is always 0' : '') + ' (about 200 if random).</p>';
}
function rgPredict() {
    const seed = rgSeed(), g = xoshiro128ss(seed), seen = Array.from({ length: 4 }, () => g()), st = xoshiroRecover(seen), out = document.getElementById('rgpred');
    if (!st) { out.textContent = 'Not enough independent equations; try another seed.'; return; }
    const h = xoshiroFromState(st); for (let i = 0; i < 4; i++) h();
    const next = Array.from({ length: 6 }, () => g()), pred = Array.from({ length: 6 }, () => h());
    out.innerHTML = '<p>Seen: ' + seen.join(', ') + '. Recovered state: ' + [...st].map(w => '0x' + w.toString(16).padStart(8, '0')).join(' ') + '.</p><p>Predicted next: ' + pred.join(', ') + '<br/>Actual next: ' + next.join(', ') + (pred.join() === next.join() ? ' (all correct)' : '') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <select id="rggen" onchange="rgRun()">
    <option value="randu">RANDU</option>
    <option value="lcg">LCG mod 2^32</option>
    <option value="xorshift">xorshift32</option>
    <option value="xoshiro">xoshiro128**</option>
    <option value="pcg">PCG32</option>
  </select>
  <select id="rgview" onchange="rgRun()">
    <option value="planes">triples, edge-on to RANDU's planes</option>
    <option value="low">pairs of the low 4 bits</option>
    <option value="pairs">pairs of outputs</option>
  </select>
  seed <input id="rgseed" value="1" size="10"/>
  <button onClick="rgRun()">Draw</button>
  <div><canvas id="rgcv" width="320" height="320" style="width: 320px; max-width: 100%; border: 1px solid gray;"></canvas></div>
  <div id="rgout"></div>
  <button onClick="rgPredict()">Predict xoshiro128** from four outputs</button>
  <div id="rgpred"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1073/pnas.61.1.25">Random Numbers Fall Mainly in the Planes</a> - Marsaglia (1968), PNAS.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/1004061">Random Number Generators</a> - Hull and Dobell (1962), SIAM Review, the full-period conditions.</li>',
 '<li><a rel="external" href="https://doi.org/10.18637/jss.v008.i14">Xorshift RNGs</a> - Marsaglia (2003), Journal of Statistical Software.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3460772">Scrambled Linear Pseudorandom Number Generators</a> - Blackman and Vigna (2021), the xoshiro family.</li>',
 '<li><a rel="external" href="https://www.pcg-random.org/paper.html">PCG: A Family of Simple Fast Space-Efficient Statistically Good Algorithms for Random Number Generation</a> - O\'Neill (2014).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/3230636">Fast Random Integer Generation in an Interval</a> - Lemire (2019).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/1268776.1268777">TestU01: A C Library for Empirical Testing of Random Number Generators</a> - L\'Ecuyer and Simard (2007).</li>',
]
page('random-number-generators/index.html', 'Pseudorandom Number Generators', body, 'cores/random-number-generators.js', demo_js, demo_html, 'rgRun();', further)
