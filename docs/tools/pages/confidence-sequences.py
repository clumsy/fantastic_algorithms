import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You are testing whether a coin is fair. After every ten flips you look at the result and stop as
soon as it looks suspicious. The coin is fair, but in a run of $600$ flips you will accuse it wrongly
about one time in three. It isn't the looking that is wrong. It is that you use a rule made for
looking only once.</p>
<p>This post describes confidence sequences: intervals for a mean that hold at every moment at once, so the data may
be watched as they arrive and the experiment stopped whenever the answer looks clear. The usual $95\%$ interval is
valid only at one sample size fixed in advance. Checking it every day of an A/B test and stopping at the first
interval that excludes zero is a common mistake, and it makes false discoveries far more likely than $5\%$.</p>
<p>Herbert
Robbins and Donald Darling studied such sequences in the 1960s; the version here, by Ian Waudby-Smith and Aaditya
Ramdas in 2023, turns the interval into a betting game, and Jean Ville's inequality of 1939 bounds the chance that a
fair game ever makes a gambler rich. Experimentation platforms use such "always valid" intervals so that analysts can
look at results at any time.</p>
<p>I like it because the proof that peeking is safe is the statement that nobody gets rich
betting against a fair coin.</p>

<h3 id="peeking-breaks-fixed-intervals">Peeking Breaks Fixed Intervals</h3>
<p>A fixed $95\%$ interval $\bar x_t \pm 1.96\, s / \sqrt t$ misses the true mean with probability $5\%$ at any one
$t$. But the sample mean wanders, and over many $t$ the chance that it strays outside at least once creeps up towards
certainty, slowly, as the law of the iterated logarithm says.</p>
<p>In the demo's code, $150$ streams of $600$ values were
checked every $10$ values: the fixed interval missed the true mean at some point in $54$ of them. Below, a single
stream of $2{,}000$ fair coin flips: the fixed interval (red) first misses the true mean $0.5$ at flip $634$
and misses it after $1{,}206$ of the flips, while the confidence sequence (blue) never does:</p>
<img src="img/stream.svg" alt="the 95% confidence sequence as a light blue band narrowing from 0.3 to 0.78 at 10 flips to about 0.49 to 0.6 at 2,000 flips, always containing the true mean 0.5 (black line); the fixed 95% interval as two red lines that are narrower and, from about 600 flips on, mostly lie entirely above 0.5" style="display: block; width: 95%; margin: 2em auto;"/>

<h3 id="betting-against-each-mean">Betting Against Each Mean</h3>
<p>For every candidate mean $m$, imagine a gambler who starts with $1$ and before each new value $x_i \in [0, 1]$ bets
a fraction $\lambda_i$ of the wealth that it lies above $m$, ending with
$$K_t(m) = \prod_{i=1}^{t} \big(1 + \lambda_i (x_i - m)\big). \tag{1}$$
If $m$ is the true mean, each factor has expectation $1$ whatever $\lambda_i$ was, as long as it was chosen before
seeing $x_i$, so $K_t(m)$ is a fair game. Ville's inequality says that a fair game that starts at $1$ and never goes
negative reaches $1/\alpha$ at any time at all with probability at most $\alpha$:
$$P\big(K_t(m) \ge 1/\alpha \text{ for some } t\big) \le \alpha. \tag{2}$$
So the set of $m$ whose gamblers are still below $1/\alpha$ is a confidence sequence: by (2) it excludes the true
mean, at any time, with probability at most $\alpha$. A wrong $m$ is a game the gambler wins, so its wealth grows
exponentially and $m$ drops out.</p>
<p>Two gamblers per $m$, one betting high and one betting low, each with half the
money, catch errors on both sides. The bet size here is chosen from the past values, smaller when they vary more,
and is capped at half of what the gambler could lose.</p>
<p>In the demo's code the $95\%$ sequence missed the true mean at
some point in $0$ of the $150$ streams, while being about $2.03$ times as wide as the fixed interval at the end: the
price of being allowed to look.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>confidence_sequence(stream, alpha) {               # values in [0, 1]
  for each m in a fine grid of [0, 1]: up[m] <- 1; down[m] <- 1
  for each new value x {
    lambda <- a bet size from the values seen before x
    for each m {
      up[m] <- up[m] * (1 + min(lambda, 0.5 / m) * (x - m))
      down[m] <- down[m] * (1 - min(lambda, 0.5 / (1 - m)) * (x - m))
    }
    report the m with (up[m] + down[m]) / 2 < 1 / alpha          # valid at every time at once
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below, a stream of coin flips with the chosen probability: the confidence sequence and the fixed interval after
each flip, and whether the fixed one has ever missed. "Repeat" runs $100$ streams of $500$ flips.</p>
'''
demo_js = ESC + r'''

function csRun() {
    const p = Number(document.getElementById('csp').value), T = 1000, cs = new BettingCS(0.05, 201), rows = [];
    let sum = 0, sq = 0, miss = -1;
    for (let t = 1; t <= T; t++) {
        const x = Math.random() < p ? 1 : 0; cs.push(x); sum += x; sq += x;
        if (t >= 10) { const [a, b] = cs.interval(), [c, d] = cltInterval(sum, sq, t); rows.push([t, a, b, c, d]); if (t >= 30 && miss < 0 && (p < c || p > d)) miss = t; }
    }
    const X = t => 20 + Math.log10(t / 10) / 2 * 340, Y = v => 100 - (v - p) * 400;
    let svg = '<svg viewBox="0 0 380 220" width="100%" style="max-width: 560px;" xmlns="http://www.w3.org/2000/svg"><defs><clipPath id="csclip"><rect x="0" y="0" width="380" height="200"/></clipPath></defs><g clip-path="url(#csclip)">';
    svg += '<polygon points="' + rows.map(r => X(r[0]).toFixed(1) + ',' + Y(r[2]).toFixed(1)).concat(rows.slice().reverse().map(r => X(r[0]).toFixed(1) + ',' + Y(r[1]).toFixed(1))).join(' ') + '" fill="#dde6ff"/>';
    for (const k of [3, 4]) svg += '<path d="M' + rows.filter(r => r[0] >= 30).map(r => X(r[0]).toFixed(1) + ',' + Y(r[k]).toFixed(1)).join(' L') + '" fill="none" stroke="red" stroke-width="1.2"/>';
    svg += '<line x1="20" y1="' + Y(p) + '" x2="360" y2="' + Y(p) + '" stroke="black" stroke-width="1.5"/></g>';
    for (const dv of [-0.2, 0.2]) if (p + dv > 0 && p + dv < 1) svg += '<line x1="20" y1="' + Y(p + dv) + '" x2="360" y2="' + Y(p + dv) + '" stroke="gray" stroke-dasharray="3,3"/><text x="364" y="' + (Y(p + dv) + 4) + '" font-size="11">' + (p + dv).toFixed(1) + '</text>';
    svg += '<text x="364" y="' + (Y(p) + 4) + '" font-size="11">' + p + '</text><g transform="translate(20,215)">' + /*text 11 black start 10*/'' + '</g><g transform="translate(190,215)">' + /*text 11 black middle blue: sequence, red: fixed interval*/'' + '</g><g transform="translate(360,215)">' + /*text 11 black end 1000 flips*/'' + '</g>';
    document.getElementById('csfig').innerHTML = svg + '</svg>';
    const last = rows[rows.length - 1];
    document.getElementById('csout').textContent = 'After 1,000 flips: confidence sequence [' + last[1].toFixed(3) + ', ' + last[2].toFixed(3) + '], fixed interval [' + last[3].toFixed(3) + ', ' + last[4].toFixed(3) + ']. ' + (miss > 0 ? 'The fixed interval first missed the true mean ' + p + ' after ' + miss + ' flips.' : 'The fixed interval did not miss this time.');
}
function csRepeat() {
    const p = Number(document.getElementById('csp').value); let a = 0, b = 0;
    for (let s = 0; s < 100; s++) {
        const cs = new BettingCS(0.05, 101); let sum = 0, sq = 0, m1 = false, m2 = false;
        for (let t = 1; t <= 500; t++) { const x = Math.random() < p ? 1 : 0; cs.push(x); sum += x; sq += x; if (t % 10 === 0) { const [u, v] = cs.interval(); if (p < u || p > v) m1 = true; if (t >= 30) { const [c, d] = cltInterval(sum, sq, t); if (p < c || p > d) m2 = true; } } }
        if (m1) a++; if (m2) b++;
    }
    document.getElementById('csout').textContent = 'Of 100 streams of 500 flips, checked every 10: the confidence sequence ever missed ' + a + ', the fixed interval ' + b + '.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>Probability <select id="csp" onchange="csRun()"><option>0.1</option><option>0.3</option><option selected>0.5</option></select></label>
  <button onClick="csRun()">New stream</button> <button onClick="csRepeat()">Repeat 100 times</button></p>
  <div id="csfig"></div>
  <p id="csout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1093/jrsssb/qkad009">Estimating Means of Bounded Random Variables by Betting</a> - Waudby-Smith and Ramdas (2023), Journal of the Royal Statistical Society B: the betting construction.</li>',
 '<li><a rel="external" href="https://doi.org/10.1214/20-AOS1991">Time-uniform, Nonparametric, Nonasymptotic Confidence Sequences</a> - Howard, Ramdas, McAuliffe and Sekhon (2021), Annals of Statistics.</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/opre.2021.2135">Always Valid Inference: Continuous Monitoring of A/B Tests</a> - Johari, Koomen, Pekelis and Walsh (2022), Operations Research.</li>',
]
page('confidence-sequences/index.html', 'Confidence Sequences: Intervals You Can Watch', body, 'cores/confidence-sequences.js', demo_js, demo_html, 'csRun();', further)
