import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three friends share a taxi. The first gets out after $6$ euros, the
second at $12$, the third at $42$. Who pays what? All three needed the first
$6$ euros, so each pays $2$. Two needed the next $6$, so each adds $3$. Only
the last needed the remaining $30$. That makes $2$, $5$ and $35$, and it feels
fair.</p>
<p>It is the Shapley value, Lloyd Shapley's 1953 answer to
how a group should split what it achieves together: give each member
its marginal contribution, averaged over every order in which the
members could have joined. It is the only split with four natural
fairness properties, and it turns up far from its origin in cooperative
game theory. As the Shapley-Shubik power index it measures voting power
in councils and parliaments; in cost sharing it splits the cost of a
shared facility; and in machine learning, as SHAP (Lundberg and Lee,
2017), it attributes a model's prediction to its input features. The
exact value sums over $2^n$ coalitions, so in programming the questions
are how to compute it exactly when the game has structure, and how to
estimate it by sampling when it has none.</p>
<p>I like it because a
definition built only from fairness rules turns out to have one formula.</p>

<h3 id="the-definition">The Definition</h3>
<p>A cooperative game gives each coalition $S$ of the $n$ players a
worth $v(S)$, with $v(\emptyset) = 0$. Imagine the players arriving one
at a time in a uniformly random order, each receiving what they add to
those already there. Player $i$'s expected receipt is
$$\phi_i = \sum_{S \subseteq N \setminus \{i\}} \frac{|S|!\,(n - |S| - 1)!}{n!}\,\big(v(S \cup \{i\}) - v(S)\big),$$
since $|S|!\,(n - |S| - 1)!$ of the $n!$ orders have exactly $S$ before
$i$.</p>
<p>Shapley proved it is the only rule that is <em>efficient</em> (the
shares add up to $v(N)$), <em>symmetric</em> (players who add the same to
every coalition get the same), gives $0$ to a <em>null player</em> who
never adds anything, and is <em>additive</em> over sums of games.</p>

<h3 id="voting-power">Voting Power</h3>
<p>In a weighted voting game, a coalition wins ($v = 1$) when its total
weight reaches a quota, and loses otherwise ($v = 0$). A player's Shapley
value is then the fraction of orders in which it is <em>pivotal</em>: the
coalition before it loses and with it wins. Take three members with
$2$, $1$ and $1$ votes and a quota of $3$. The big one is pivotal whenever it
comes second or third, which is $4$ of the $6$ orders. It has half of the
votes, but two thirds of the power.</p>
<p>Shapley and Shubik proposed
this as a measure of power in 1954. Votes and power can differ sharply.
In the Council of the European Economic Community of 1958, France, Germany
and Italy had $4$ votes, Belgium and the Netherlands $2$, Luxembourg $1$,
and $12$ of the $17$ votes passed a measure:</p>
<img src="img/eec.svg" alt="bars for the six members of the 1958 EEC Council: France, Germany and Italy have 24% of the votes and 23% of the power each, Belgium and the Netherlands 12% of the votes and 15% of the power, and Luxembourg 6% of the votes and no power at all" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Every total the others can reach is even, so Luxembourg's single
vote can never take a coalition from $11$ to $12$: its power is exactly
$0$. In the UN Security Council, where a measure needs $9$ of $15$
votes including all $5$ permanent members, each permanent member has
power $421/2145 \approx 0.196$ and each other member $4/2145 \approx 0.0019$.</p>
<p>For integer weights, counting needs no enumeration. For player $i$,
a dynamic program over the other players, like the knapsack count,
finds how many coalitions have $k$ members and total weight $w$; those
with $q - w_i \le w &lt; q$ are the ones $i$ is pivotal for, and each
counts with weight $k!\,(n - k - 1)!/n!$. That is $O(n^2 W)$ per player
for total weight $W$, polynomial in the number of players. Other
structures have closed forms. In the airport game, a coalition pays for
the longest runway any member needs, and the Shapley value splits each
stretch of runway equally among the planes that need it (Littlechild and
Owen, 1973).</p>

<h3 id="sampling">Sampling</h3>
<p>When nothing is known about $v$, sample: draw random orders, add each
player's marginal contribution, and average. Each order gives one
unbiased sample for every player at a cost of $n$ evaluations of $v$,
and the error shrinks like $1/\sqrt{M}$ for $M$ orders (Castro, Gómez
and Tejada, 2009). SHAP and its relatives refine this with weighted
regression and model structure, since evaluating a model on "coalitions
of features" means deciding what to put for the missing features.</p>
<p>The demo's code checked the axioms on random games, the voting DP
against enumeration of all subsets, both councils above exactly,
sampling against the exact values, and the airport formula.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>shapley_shubik(w, q) {         # for each player i
  cnt[0][0] <- 1               # others: size k, weight s
  for each player j != i:
    for k down to 1, s down to w[j]:
      cnt[k][s] += cnt[k-1][s - w[j]]
  phi[i] <- sum over k, q - w[i] <= s < q
            of cnt[k][s] * k! * (n-k-1)! / n!
}

shapley_sample(v, M):
  repeat M times: random order; add each
    player's v(before + i) - v(before)
  divide by M
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can enter the weights of a voting body and its quota. The
demo computes each member's exact Shapley-Shubik power by the dynamic
program and an estimate from random orders, next to its share of the
votes.</p>
'''
demo_js = ESC + r'''

function shRun() {
    const out = document.getElementById('shout'), w = document.getElementById('shw').value.split(/[\s,]+/).filter(Boolean).map(Number), q = +document.getElementById('shq').value, M = +document.getElementById('shm').value;
    const W = w.reduce((a, b) => a + b, 0);
    if (!w.length || w.length > 60 || w.some(x => !Number.isInteger(x) || x < 0) || W > 20000) { out.textContent = 'Up to 60 whole-number weights, totalling at most 20,000.'; return; }
    if (!(q > 0 && q <= W)) { out.textContent = 'The quota must be between 1 and the total weight, ' + W + '.'; return; }
    const t0 = performance.now(), exact = shapleyShubik(w, q), ms = performance.now() - t0;
    const v = S => { let s = 0; for (let i = 0; i < w.length; i++) if (S & 2 ** i) s += w[i]; return s >= q ? 1 : 0; };
    let est = null;
    if (w.length <= 30) est = shapleySample(w.length, S => v(S), M);
    const top = Math.max(...exact, ...w.map(x => x / W)), bw = Math.min(60, 440 / w.length);
    let svg = '<svg viewBox="0 0 480 170" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif">';
    w.forEach((x, i) => {
        const X = 30 + i * bw, hv = 130 * x / W / top, hp = 130 * exact[i] / top;
        svg += '<rect x="' + X + '" y="' + (140 - hv) + '" width="' + (bw / 2 - 2) + '" height="' + hv + '" fill="gray" fill-opacity="0.6"/>' +
            '<rect x="' + (X + bw / 2 - 1) + '" y="' + (140 - hp) + '" width="' + (bw / 2 - 2) + '" height="' + hp + '" fill="blue" fill-opacity="0.75"/>';
        if (est) { const he = 140 - 130 * est[i] / top; svg += '<line x1="' + (X + bw / 2 - 3) + '" y1="' + he + '" x2="' + (X + bw - 1) + '" y2="' + he + '" stroke="red" stroke-width="2"/>'; }
        if (w.length <= 20) svg += '<text x="' + (X + bw / 2 - 1) + '" y="156" text-anchor="middle" font-size="10" fill="gray">' + x + '</text>';
    });
    out.innerHTML = svg + '</svg><p>Gray: share of the votes; blue: exact power (' + ms.toFixed(0) + ' ms)' + (est ? '; red: estimate from ' + M.toLocaleString('en-US') + ' random orders' : '; sampling is off above 30 members') + '. Power: ' + exact.map(p => (100 * p).toFixed(1) + '%').join(', ') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>weights <input id="shw" size="30" value="4, 4, 4, 2, 2, 1"/></label>
  <label>quota <input id="shq" size="5" value="12"/></label>
  <label>orders <select id="shm"><option>100</option><option selected>2000</option><option>20000</option></select></label>
  <button onClick="shRun()">Compute</button>
  <button onClick="document.getElementById('shw').value = '7, 7, 7, 7, 7, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1'; document.getElementById('shq').value = 39; shRun()">UN Security Council</button>
  <div id="shout"></div>
</div>'''
further = [
 '<li>A Value for n-Person Games - Shapley (1953), in Contributions to the Theory of Games II.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/1951053">A Method for Evaluating the Distribution of Power in a Committee System</a> - Shapley and Shubik (1954).</li>',
 '<li><a rel="external" href="https://doi.org/10.1016/j.cor.2008.04.004">Polynomial Calculation of the Shapley Value Based on Sampling</a> - Castro, Gómez and Tejada (2009).</li>',
 '<li><a rel="external" href="https://arxiv.org/abs/1705.07874">A Unified Approach to Interpreting Model Predictions</a> - Lundberg and Lee (2017), SHAP.</li>',
]
page('shapley-value/index.html', 'Shapley Value', body, 'cores/shapley-value.js', demo_js, demo_html, 'shRun();', further)
