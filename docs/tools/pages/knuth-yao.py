import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You have a coin and want to choose fairly between three restaurants. Two
flips have four outcomes, which is one too many. You could start again
whenever the fourth comes up, but that wastes flips. And what if the coin is
bent?</p>
<p>This post describes how to turn random bits into random choices
exactly and with as few bits as possible: von Neumann's trick for a fair
bit from a biased coin, Lumbroso's Fast Dice Roller for a uniform integer
in $[0, n)$, and Knuth and Yao's tree for any distribution with rational
probabilities. The common shortcut, <code>rand() % n</code>, is biased
unless $n$ divides the generator's range, and floating-point sampling
rounds probabilities. These methods have no bias at all, which matters
for cryptography, for reproducible simulations and for any sampler built
on a hardware or entropy source where bits are expensive. I like them
because the best possible use of a coin flip turns out to be reading the
binary digits of the probabilities.</p>

<h3 id="a-fair-bit-from-a-biased-coin">A Fair Bit from a Biased Coin</h3>
<p>Flip a coin of unknown bias $q$ twice. Heads then tails and tails then
heads both have probability $q(1 - q)$, so output the first flip when
they differ and start again when they agree. The result is exactly fair,
whatever $q$ is, at a cost of $1/(q(1-q))$ flips per bit on average:
$4$ for a fair coin, $11$ for $q = 0.1$. John von Neumann gave it in
1951. Peres (1992) showed how to reuse the discarded pairs to approach
the entropy of the coin.</p>

<h3 id="uniform-integers">Uniform Integers</h3>
<p>To get a uniform integer below $n$, keep a uniform value $c$ in
$[0, v)$, starting with $v = 1$, $c = 0$. Each bit doubles both:
$v \leftarrow 2v$, $c \leftarrow 2c + \text{bit}$, and $c$ stays uniform.
Once $v \ge n$, either $c &lt; n$, which is the answer, or $c - n$ is
uniform in $[0, v - n)$: keep it and carry on, instead of throwing all
those bits away as plain rejection sampling does.</p>
<p>For a number below $5$, three bits give a $c$ below $8$. If it is at
most $4$, that is the answer. Otherwise $c - 5$ is $0$, $1$ or $2$, each
equally likely, and it is worth keeping: one more bit turns it into a number
below $6$, and five of those six are answers.</p>
<p>This is Lumbroso's
Fast Dice Roller (2013); it uses fewer than $\log_2 n + 2$ bits on
average, close to the $\log_2 n$ minimum.</p>

<h3 id="the-knuth-yao-tree">The Knuth-Yao Tree</h3>
<p>For a distribution $p_1, \dots, p_m$, Knuth and Yao (1976) build the
<em>discrete distribution generating</em> (DDG) tree: start at the root,
and each random bit moves one level down. At level $d$, outcome $i$ gets
a leaf exactly when the $d$-th binary digit of $p_i$ is $1$, and every
other node at that level branches on. A leaf at level $d$ is reached with
probability $2^{-d}$, so outcome $i$ is reached with probability
$\sum_d (\text{digit}_d\, p_i)\, 2^{-d} = p_i$:</p>
<img src="img/ddg.svg" alt="the Knuth-Yao tree for a 3/8, b 2/8, c 2/8, d 1/8: no leaves at level 1, leaves a, b, c at level 2 and a, d at level 3; on average 2.25 bits against an entropy of 1.906" style="display: block; width: 90%; margin: 2em auto;"/>
<p>They proved that this tree uses the fewest bits on average of any
method, and that the average lies between the entropy $H$ of the
distribution and $H + 2$. The tree need not be stored: the walk only
needs its position among the branching nodes of the current level, and
the next binary digit of each $p_i = w_i / S$ comes from one step of long
division. So integer weights give exact samples for any rational
distribution, at $O(m)$ work per level. A single Bernoulli($p$) bit is
the two-outcome case: compare random bits with the binary digits of $p$
until they differ, $2$ bits on average.</p>
<p>The demo's code was checked exactly by feeding it every string of
$16$ bits. For the dice roller with $n$ up to $40$, Knuth-Yao on $120$
random integer weightings and Bernoulli for several $p$, every outcome's
probability matched to within the mass of the strings that needed more
than $16$ bits.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fast_dice_roller(n) {
  v <- 1; c <- 0
  loop {
    v <- 2 * v; c <- 2 * c + bit()
    if v >= n {
      if c < n: return c
      v <- v - n; c <- c - n
    }
  }
}

knuth_yao(w) {            # S = sum of w
  r <- w; d <- 0
  loop {
    d <- 2 * d + bit()
    for i = 1 .. m {
      r[i] <- 2 * r[i]       # next digit of w[i]/S
      if r[i] >= S {
        r[i] <- r[i] - S
        if d = 0: return i
        d <- d - 1
      }
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter integer weights and draw samples with Knuth-Yao,
compare the counts with the weights, and see how many random bits each
sample cost against the entropy. The second part makes fair bits from a
biased coin with von Neumann's trick.</p>
'''
demo_js = ESC + r'''

function kyRun() {
    const out = document.getElementById('kyout'), w = document.getElementById('kyw').value.split(/[\s,]+/).filter(Boolean).map(Number), T = Math.floor(+document.getElementById('kyt').value);
    if (!w.length || w.some(x => !Number.isInteger(x) || x < 0) || w.every(x => x === 0) || w.length > 20) { out.textContent = 'Give up to 20 whole-number weights, not all zero.'; return; }
    if (!(T >= 1 && T <= 1000000)) { out.textContent = 'Between 1 and 1,000,000 samples.'; return; }
    let used = 0; const bit = () => { used++; return Math.random() < 0.5 ? 1 : 0; };
    const count = new Array(w.length).fill(0), S = w.reduce((a, b) => a + b, 0);
    for (let k = 0; k < T; k++) count[knuthYao(w, bit)]++;
    const H = -w.reduce((h, x) => h + (x ? x / S * Math.log2(x / S) : 0), 0), top = Math.max(...count, ...w.map(x => x / S * T));
    let svg = '<svg viewBox="0 0 480 170" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    const bw = Math.min(40, 440 / w.length);
    w.forEach((x, i) => {
        const X = 30 + i * bw, h = 120 * count[i] / top, e = 120 * x / S * T / top;
        svg += '<rect x="' + X + '" y="' + (140 - h) + '" width="' + (bw - 6) + '" height="' + h + '" fill="blue" fill-opacity="0.3" stroke="blue"/>' +
            '<line x1="' + (X - 2) + '" y1="' + (140 - e) + '" x2="' + (X + bw - 4) + '" y2="' + (140 - e) + '" stroke="red" stroke-width="2"/>' +
            '<text x="' + (X + bw / 2 - 3) + '" y="156" text-anchor="middle" font-size="11" fill="gray">' + i + '</text>';
    });
    svg += '</svg>';
    out.innerHTML = svg + '<p>' + T.toLocaleString('en-US') + ' samples (blue) against the expected counts (red). ' + (used / T).toFixed(3) + ' random bits per sample; entropy ' + H.toFixed(3) + ' bits, so the bound is ' + (H + 2).toFixed(3) + '.</p>';
}
function vnRun() {
    const out = document.getElementById('vnout'), q = +document.getElementById('vnq').value;
    if (!(q > 0 && q < 1)) { out.textContent = 'The bias must be strictly between 0 and 1.'; return; }
    let flips = 0, ones = 0; const T = 100000, coin = () => { flips++; return Math.random() < q ? 1 : 0; };
    for (let k = 0; k < T; k++) ones += vonNeumann(coin);
    out.textContent = 'Coin with P(1) = ' + q + ': ' + T.toLocaleString('en-US') + ' output bits, ' + (ones / T * 100).toFixed(2) + '% ones, ' + (flips / T).toFixed(2) + ' flips per bit (1/(q(1 − q)) = ' + (1 / (q * (1 - q))).toFixed(2) + ').';
}
'''
demo_html = r'''
<div id="demo">
  <label>weights <input id="kyw" size="24" value="3, 2, 2, 1, 7"/></label>
  <label>samples <input id="kyt" size="8" value="100000"/></label>
  <button onClick="kyRun()">Sample</button>
  <div id="kyout"></div>
  <label>biased coin, P(1) = <input id="vnq" size="5" value="0.1"/></label>
  <button onClick="vnRun()">Make fair bits</button>
  <p id="vnout"></p>
</div>'''
further = [
 '<li>Various Techniques Used in Connection with Random Digits - von Neumann (1951), National Bureau of Standards Applied Mathematics Series 12.</li>',
 '<li>The Complexity of Nonuniform Random Number Generation - Knuth and Yao (1976), in Algorithms and Complexity: New Directions and Recent Results, Academic Press.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/aos/1176348543">Iterating von Neumann\'s Procedure for Extracting Random Bits</a> - Peres (1992).</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1304.1916">Optimal Discrete Uniform Generation from Coin Flips, and Applications</a> - Lumbroso (2013), the Fast Dice Roller.</li>',
]
page('knuth-yao/index.html', 'Exact Sampling from Random Bits (Knuth-Yao)', body, 'cores/knuth-yao.js', demo_js, demo_html, 'kyRun(); vnRun();', further)
