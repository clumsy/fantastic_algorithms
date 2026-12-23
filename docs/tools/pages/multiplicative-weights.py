import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Ten friends give you a tip every morning: rain or no rain. You don't know
who is any good. So trust them all equally at first, and whenever one is
wrong, trust that one a little less. After a year you will have done almost as
well as if you had listened to the best of them from the start.</p>
<p>This post describes the multiplicative weights method, also called
Hedge: keep a weight on each of $n$ options, follow them in proportion to
their weights, and after each round shrink every weight by a factor that
depends on how badly its option did. Littlestone and Warmuth's weighted
majority algorithm (1994) and Freund and Schapire's Hedge (1997) proved
that this loses, over any sequence of rounds, at most about
$\sqrt{T \ln n}$ more than the best single option in hindsight. Freund
and Schapire then used it to solve zero-sum games approximately, by
playing it against a best-responding opponent. The same update drives
boosting (AdaBoost), fast approximate solvers for linear programs and
flows, and online portfolio and expert-advice algorithms; Arora, Hazan
and Kale's survey calls it a meta-algorithm.</p>
<p>I like it because a single
line, multiply by $e^{-\eta \cdot \text{loss}}$, carries a guarantee
against an adversary.</p>

<h3 id="hedge">Hedge</h3>
<p>Each round $t$, every option $i$ suffers a loss $\ell_t(i)$ in
$[0, 1]$, possibly chosen by an adversary who knows the algorithm.
Hedge picks option $i$ with probability $w_i / \sum_j w_j$ before the
losses are revealed, then sets $w_i \leftarrow w_i e^{-\eta \ell_t(i)}$.</p>
<p>Suppose each mistake halves a weight. Three friends with $3$, $0$ and $2$
mistakes then have weights $\frac18$, $1$ and $\frac14$, and you follow them
$9\%$, $73\%$ and $18\%$ of the time.</p>
<p>Hedge's expected total loss $L$ satisfies
$$L \le \min_i \sum_t \ell_t(i) + \frac{\ln n}{\eta} + \frac{\eta T}{8},$$
and $\eta = \sqrt{8 \ln n / T}$ gives regret at most
$\sqrt{T \ln(n)/2}$. For $10$ options and $1{,}000$ rounds that is $34$,
and for a million options only $83$.</p>
<p>The proof follows the total weight $W_t$ after $t$ rounds, with $W_0 = n$. It never
falls below the weight of the best option alone:
$$W_T \ge e^{-\eta L^*}, \qquad L^* = \min_i \textstyle\sum_t \ell_t(i). \tag{1}$$
In each round, $W$ shrinks by the average of $e^{-\eta \ell}$ under the algorithm's own probabilities, which
Hoeffding's lemma bounds by $e^{-\eta \bar\ell_t + \eta^2/8}$ for an expected loss $\bar\ell_t$ that round.
Multiplying the $T$ rounds together, with $L = \sum_t \bar\ell_t$:
$$W_T \le n\, e^{-\eta L + \eta^2 T / 8}. \tag{2}$$
Putting (1) and (2) together and taking logarithms gives
$-\eta L^* \le \ln n - \eta L + \eta^2 T/8$, and dividing by $\eta$ is the bound above.</p>
<p>Regret per round goes to
zero, and only logarithmically in the number of options, so millions of
options cost little more than a handful.</p>

<h3 id="zero-sum-games">Zero-Sum Games</h3>
<p>In a zero-sum game with payoff matrix $A$, the row player chooses a
mixed strategy $x$, the column player $y$, and the row player wins
$x^T A y$. Von Neumann's minimax theorem says
$\max_x \min_y x^T A y = \min_y \max_x x^T A y$, the value $v$. Freund and
Schapire let the row player run Hedge on its payoffs (scaled to
$[0, 1]$) while the column player answers each $x_t$ with a best
response $j_t$. After $T$ rounds, the averages $\bar x$ and $\bar y$ (the
frequency of each $j_t$) bracket the value:
$$\min_j (\bar x^T A)_j \le v \le \max_i (A \bar y)_i,$$
and the regret bound says the gap is at most $2\sqrt{\ln(m)/(2T)}$ times
the payoff range. The proof of the minimax theorem drops out too: the
gap tends to zero, so the two sides are equal.</p>
<img src="img/bounds.svg" alt="for runs of T rounds from 10 to 20,000 on a 4 by 4 game, the value guaranteed by the row player's average strategy rises from below zero, and the best reply to the column player's average falls from 0.1, until both are near 0.015" style="display: block; width: 88%; margin: 2em auto;"/>
<p>Each round costs $O(mn)$, so $\epsilon$-accuracy takes
$O(mn \ln m / \epsilon^2)$, with no linear program solved. That is slow
for high accuracy but needs only best responses, which can be computed by
a separate algorithm when the column player's options are too many to
list, such as paths in a network. This is how multiplicative weights
gives fast approximate solutions to packing and covering linear
programs and to multicommodity flow.</p>
<p>The demo's code stayed within $56\%$ of the regret bound on random,
drifting and adversarial loss sequences, and on $20$ random games its
gap was within the bound and shrank about $4$ times as $T$ grew $16$
times, as $1/\sqrt{T}$ predicts. Compared with
<a href="../regret-matching/index.html">Regret Matching and CFR</a>, Hedge has a
learning rate to choose but a better dependence on the number of
options, $\sqrt{\ln n}$ instead of $\sqrt{n}$.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>zero_sum(A, T) {          # payoffs scaled to [0, 1]
  w[i] <- 1; eta <- sqrt(8 * ln m / T)
  repeat T times {
    x <- w / sum(w)
    j <- argmin_j (x^T * A)_j   # best response
    xbar += x / T; ybar[j] += 1 / T
    for each row i:
      w[i] <- w[i] * exp(eta * A[i][j])
  }
  return xbar, ybar     # bracket the value
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter a payoff matrix for the row player, one row per
line, and solve the game approximately. The plot shows the lower and
upper bounds on the value after each part of the run; the strategies are
the averages. The default is rock-paper-scissors where rock beats scissors by $2$; its value is $0$, with the row strategy $(1/4, 1/2, 1/4)$.</p>
'''
demo_js = ESC + r'''

function mwRun() {
    const out = document.getElementById('mwout'), T = Math.floor(+document.getElementById('mwt').value);
    const A = document.getElementById('mwa').value.trim().split('\n').map(l => l.trim().split(/[\s,]+/).filter(Boolean).map(Number)).filter(r => r.length);
    if (!A.length || A.some(r => r.length !== A[0].length || r.some(x => !isFinite(x))) || A.length * A[0].length > 400) { out.textContent = 'Enter a rectangular matrix of numbers, up to 400 entries.'; return; }
    if (!(T >= 10 && T <= 200000)) { out.textContent = 'Rounds between 10 and 200,000.'; return; }
    const t0 = performance.now(), r = mwZeroSum(A, T), ms = performance.now() - t0;
    const B = r.bounds, lo = Math.min(...B.map(b => b.lower)), hi = Math.max(...B.map(b => b.upper)), Y = v => 130 - 110 * (v - lo) / Math.max(1e-9, hi - lo), X = t => 40 + 420 * Math.log(t) / Math.log(T);
    let svg = '<svg viewBox="0 0 480 160" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    [['lower', 'blue'], ['upper', 'red']].forEach(([k, c]) => svg += '<path d="' + B.map((b, i) => (i ? 'L' : 'M') + X(b.t).toFixed(1) + ',' + Y(b[k]).toFixed(1)).join(' ') + '" fill="none" stroke="' + c + '" stroke-width="2"/>');
    svg += '<text x="36" y="' + (Y(hi) + 4) + '" text-anchor="end" font-size="10" fill="gray">' + hi.toFixed(2) + '</text><text x="36" y="' + (Y(lo) + 4) + '" text-anchor="end" font-size="10" fill="gray">' + lo.toFixed(2) + '</text>' +
        '<text x="250" y="152" text-anchor="middle" font-size="11" fill="gray">rounds, log scale, to ' + T.toLocaleString('en-US') + '</text></svg>';
    const fmt = v => v.map(p => p.toFixed(3)).join(', ');
    out.innerHTML = svg + '<p>Value between ' + r.lower.toFixed(4) + ' (blue) and ' + r.upper.toFixed(4) + ' (red) after ' + T.toLocaleString('en-US') + ' rounds, ' + ms.toFixed(0) + ' ms. Row strategy ' + fmt(r.x) + '; column strategy ' + fmt(r.y) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mwa" rows="4" cols="30">0 -1 2
1 0 -1
-2 1 0</textarea><br/>
  <label>rounds <input id="mwt" size="7" value="20000"/></label>
  <button onClick="mwRun()">Solve</button>
  <div id="mwout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1006/jcss.1997.1504">A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting</a> - Freund and Schapire (1997), Hedge.</li>',
 '<li><a rel="external" href="https://doi.org/10.1006/game.1999.0738">Adaptive Game Playing Using Multiplicative Weights</a> - Freund and Schapire (1999).</li>',
 '<li><a rel="external" href="https://doi.org/10.4086/toc.2012.v008a006">The Multiplicative Weights Update Method: a Meta-Algorithm and Applications</a> - Arora, Hazan and Kale (2012).</li>',
]
page('multiplicative-weights/index.html', 'Multiplicative Weights', body, 'cores/multiplicative-weights.js', demo_js, demo_html, 'mwRun();', further)
