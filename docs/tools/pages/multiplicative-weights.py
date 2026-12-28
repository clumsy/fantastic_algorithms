import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Three friends tell you every morning whether it will rain. You don't know who is any good. So you
trust all of them equally at first, and whenever one is wrong, you trust that one half as much as
before.</p>
<p>After a while you listen almost only to the best of the three. You never had to know who it was,
and it even works if somebody is trying to fool you.</p>
<p>The same rule helps with many choices that come back again and again: which shares to buy, which
road to take, what to play against an opponent. It is also inside AdaBoost, which makes one good
classifier out of many weak ones.</p>
<p>Nick Littlestone and Manfred Warmuth published it in 1994. Yoav Freund and Robert Schapire extended
it in 1997 and called it Hedge.</p>
<p>I like it because one multiplication per friend is all you do, and you can still prove that you will
never be far behind the best of them.</p>

<h3 id="three-friends-four-days">Three Friends, Four Days</h3>
<p>Give each friend $8$ points of trust. Every morning, draw one of them at random and do what that
friend says. Somebody with twice the points is drawn twice as often. In the evening you know who was
wrong, and they lose half of their points:</p>
<table class="steps">
<thead><tr><th>day</th><th>wrong</th><th>Ann</th><th>Bob</th><th>Carol</th></tr></thead>
<tbody>
<tr><td>start</td><td></td><td>8</td><td>8</td><td>8</td></tr>
<tr><td>1</td><td>Ann, Carol</td><td>4</td><td>8</td><td>4</td></tr>
<tr><td>2</td><td>Ann</td><td>2</td><td>8</td><td>4</td></tr>
<tr><td>3</td><td>Carol</td><td>2</td><td>8</td><td>2</td></tr>
<tr><td>4</td><td>Ann</td><td class="result">1</td><td class="result">8</td><td class="result">2</td></tr>
</tbody>
</table>
<p>On the fifth morning there are $11$ points, and Bob has $8$ of them. So you follow him $73\%$ of the time,
Carol $18\%$ and Ann $9\%$.</p>
<p><b>How often were you wrong?</b> On the first day two of three friends were wrong, so your risk was $67\%$. On
the second day only Ann was, and she had $4$ of $16$ points. That is a risk of $25\%$. Then it was $29\%$, and then
$17\%$. Add them up, and you expect $1.4$ mistakes in four days. Bob made none. If you had always picked a
friend blindly, it would be $1.7$.</p>
<p><b>Why not just follow the best one so far?</b> Because you can be trapped. Suppose that the one you follow is
always the one who is wrong. Then after $30$ days you have made $30$ mistakes, and each friend only $10$. If
you draw as above, the same $30$ days cost you about $12$ mistakes.</p>

<h3 id="why-it-works">Why It Works</h3>
<p>Watch the points of all three together. They start at $24$ and go down to $16$, $14$, $12$ and $11$.</p>
<p><b>A risky day costs many points.</b> On the first day your risk was $\frac23$. So two thirds of the points belonged
to friends who were wrong, and half of those are gone. That is one third of $24$. On the last day the risk was
$\frac16$, and only one twelfth was lost.</p>
<p><b>But the points can't all go.</b> Bob still has his $8$, so together they never have less. Every day with a high
risk eats up points, and there are only so many to eat. So there can't be many such days.</p>
<p>That is the whole proof. It doesn't matter who was wrong on which day, or why. Even someone who knows all
the points may decide it. Only your draw must stay secret until the evening.</p>

<h3 id="how-hard-to-punish">How Hard to Punish</h3>
<p>Must it be one half? You could also take away only a tenth for each mistake. Count your mistakes in two parts.
Some you make while you get to know your friends. And for every mistake of the best friend, you make a little
more than one. With three friends these are at most:</p>
<table class="steps">
<thead><tr><th>take away</th><th>at first</th><th>for each</th><th>in all</th></tr></thead>
<tbody>
<tr><td>1/2</td><td>2.2</td><td>1.39</td><td>72</td></tr>
<tr><td>1/10</td><td>11</td><td>1.05</td><td class="result">64</td></tr>
<tr><td>1/100</td><td>110</td><td>1.005</td><td>160</td></tr>
</tbody>
</table>
<p>The last column is for a best friend who is wrong $50$ times. If you punish hard, you learn fast, but one unlucky
day ruins a good friend. If you punish softly, you listen to the bad ones for too long. The more days there are, the
softer you should be.</p>
<p><b>Many friends cost little.</b> With the best choice for $1{,}000$ days, $10$ friends cost you at most $34$ mistakes more
than the best of them makes. With a million friends it is $83$.</p>

<h3 id="the-general-rule">The General Rule</h3>
<p>There are $n$ friends, and each mistake takes away the part $c$. Call your risk on one day $r$. Then the points
together are multiplied by $1 - cr$ on that day, and that is at most $e^{-cr}$.</p>
<p>Start with one point each, so with $n$. After all days, your risks add up to $L$, and at most $n e^{-cL}$ points
are left. The best friend was wrong $L^*$ times and still has $(1 - c)^{L^*}$. So
$$(1 - c)^{L^*} \le n e^{-cL}.$$
Take the logarithm and solve for $L$:
$$L \le \frac{\ln n}{c} + \frac{L^*}{c} \ln \frac{1}{1 - c}$$
These are the two parts from the table.</p>
<p><b>More or less wrong.</b> Often a mistake isn't just yes or no. A share can fall by a little or by a lot. Then the loss
$\ell$ is a number between $0$ and $1$, and you multiply the points by $e^{-\eta \ell}$. The number $\eta$ says how hard you
punish. After $T$ rounds
$$L \le L^* + \frac{\ln n}{\eta} + \frac{\eta T}{8}.$$
The best choice is $\eta = \sqrt{8 \ln n / T}$. Then you lose at most $\sqrt{T \ln(n) / 2}$ more than the best one, and
that is where the $34$ and the $83$ come from.</p>

<h3 id="playing-a-game">Playing a Game</h3>
<p>Play rock, paper, scissors, but rock against scissors counts double. How often should you show each? Too much
rock, and the other one shows paper all the time.</p>
<p>Use the rule from above. Rock, paper and scissors are now your three friends. In every round, the other player
knows your points and gives the best answer to them. Then you see how each of the three would have done, and
change the points.</p>
<p>In the end, look at how often you have shown each of them on average:</p>
<table class="steps">
<thead><tr><th>rounds</th><th>rock</th><th>paper</th><th>scissors</th></tr></thead>
<tbody>
<tr><td>10</td><td>29%</td><td>48%</td><td>23%</td></tr>
<tr><td>1,000</td><td>26%</td><td>49%</td><td>25%</td></tr>
<tr><td>20,000</td><td class="result">25%</td><td class="result">50%</td><td class="result">25%</td></tr>
</tbody>
</table>
<p>One quarter, one half, one quarter is the best you can do. Whatever the other one shows, you neither win nor
lose on average.</p>
<p><b>How do you know when to stop?</b> Show your averages to the other player, who picks the best answer to them.
What you win then is what you are sure to get. Now turn it round: take the other player's averages, and pick your
own best answer. You can't get more than that. The two numbers come closer and closer:</p>
<img src="img/bounds.svg" alt="for runs of 10 to 20,000 rounds of rock, paper, scissors with rock counting double against scissors, what you are sure to get rises from below minus 0.05 to nearly 0, and what you can get at most falls from 0.1 to nearly 0" style="display: block; width: 85%; margin: 2em auto;"/>
<p>In between lies what the game is worth for you, here $0$. John von Neumann proved in 1928 that the two always meet,
for every game in which one player wins what the other loses. The rule with the points is another proof: you are
never far behind your best choice, so the gap has to close.</p>
<p>You can also find the best play exactly, with the <a href="../simplex/index.html">Simplex Method</a>. But
if there are very many choices, such as all the roads through a city, it is easier to search for a best answer again
and again. Many fast programs for traffic and networks work like this.</p>
<p><a href="../regret-matching/index.html">Regret Matching and CFR</a> also learns by playing. There you don't have to
choose how hard to punish, but many choices cost you more.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># c is what a mistake takes away, for example 1/2
follow(friends, c) {
  w[i] <- 1 for every friend i
  every day {
    do what i says, with probability w[i] / sum(w)
    for each friend i who was wrong:
      w[i] <- w[i] * (1 - c)
  }
}

# a game in which you win A[i][j]; best play for you
zero_sum(A, T) {          # payoffs scaled to [0, 1]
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
<p>First the three friends. Tick who was wrong today and go to the next day. You can also change how much a
mistake takes away.</p>
<p>Below them is the game. Each line of the table says what you win with one of your choices, for each choice
of the other player. It starts with rock, paper and scissors.</p>
'''
demo_js = ESC + r'''
const mwNames = ['Ann', 'Bob', 'Carol'];
let mwDays = [[1, 0, 1], [1, 0, 0], [0, 0, 1], [1, 0, 0]];
function mwFriends() {
    const c = Number(document.getElementById('mwc').value), risks = mwDays.length ? hedge(mwDays, -Math.log(1 - c)) : [], w = [8, 8, 8];
    const show = v => +v.toPrecision(3), row = (day, risk) => '<tr><td>' + day + '</td>' + w.map(v => '<td>' + show(v) + '</td>').join('') + '<td>' + risk + '</td></tr>';
    const rows = [row('start', '')];
    mwDays.forEach((d, t) => { d.forEach((wrong, i) => { if (wrong) w[i] *= 1 - c; }); rows.push(row(t + 1, (100 * risks[t]).toFixed(0) + '%')); });
    const all = w.reduce((x, y) => x + y, 0), missed = mwNames.map((_, i) => mwDays.reduce((x, d) => x + d[i], 0)), few = Math.min(...missed);
    document.getElementById('mwfout').innerHTML = '<table class="steps"><thead><tr><th>day</th><th>Ann</th><th>Bob</th><th>Carol</th><th>risk</th></tr></thead><tbody>' + rows.slice(-8).join('') + '</tbody></table>' +
        '<p>Tomorrow you follow ' + mwNames.map((n, i) => n + ' ' + (100 * w[i] / all).toFixed(0) + '%').join(', ') + ' of the time. So far you expect ' + risks.reduce((x, y) => x + y, 0).toFixed(1) + ' mistakes. The best friend made ' + few + '.</p>';
}
function mwNext() { mwDays.push([0, 1, 2].map(i => document.getElementById('mwd' + i).checked ? 1 : 0)); mwFriends(); }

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
    out.innerHTML = svg + '<p>After ' + T.toLocaleString('en-US') + ' rounds, ' + ms.toFixed(0) + ' ms: you are sure to get ' + r.lower.toFixed(4) + ' (blue), and you can get ' + r.upper.toFixed(4) + ' at most (red). Your choices: ' + fmt(r.x) + '. The other player: ' + fmt(r.y) + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  wrong today: <label><input type="checkbox" id="mwd0"/> Ann</label> <label><input type="checkbox" id="mwd1" checked/> Bob</label> <label><input type="checkbox" id="mwd2"/> Carol</label>
  <button onClick="mwNext()">Next day</button> <button onClick="mwDays = []; mwFriends()">Start again</button><br/>
  a mistake takes away <select id="mwc" onchange="mwFriends()"><option value="0.5" selected>1/2</option><option value="0.1">1/10</option><option value="0.01">1/100</option></select>
  <div id="mwfout"></div>
  <textarea id="mwa" rows="4" cols="30">0 -1 2
1 0 -1
-2 1 0</textarea><br/>
  <label>rounds <input id="mwt" size="7" value="20000"/></label>
  <button onClick="mwRun()">Play</button>
  <div id="mwout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1006/jcss.1997.1504">A Decision-Theoretic Generalization of On-Line Learning and an Application to Boosting</a> - Freund and Schapire (1997), Hedge.</li>',
 '<li><a rel="external" href="https://doi.org/10.1006/game.1999.0738">Adaptive Game Playing Using Multiplicative Weights</a> - Freund and Schapire (1999).</li>',
 '<li><a rel="external" href="https://doi.org/10.4086/toc.2012.v008a006">The Multiplicative Weights Update Method: a Meta-Algorithm and Applications</a> - Arora, Hazan and Kale (2012).</li>',
]
page('multiplicative-weights/index.html', 'Multiplicative Weights', body, 'cores/multiplicative-weights.js', demo_js, demo_html, 'mwFriends(); mwRun();', further)
