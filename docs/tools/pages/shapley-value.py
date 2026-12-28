import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Ann, Bob and Carol share a taxi. Alone, Ann would pay $6$ euros to get home, Bob $12$ and Carol $42$. They
all live along the same road, so the taxi drives to Carol's house and costs $42$. Who pays what?</p>
<p>If each paid a third, Ann would pay $14$, and she would be better off alone. The fair answer is $2$, $5$
and $35$. You find it by letting them get in one after the other, in every possible order.</p>
<p>This is the Shapley value. Lloyd Shapley found it in 1953. It tells you how to share a cost or a profit,
how much power a party has in a parliament, and how much each input has contributed to the answer of a
machine learning model.</p>
<p>I like it because you write down four rules that everybody finds fair, and only one way to share is
left.</p>

<h3 id="six-orders">Six Orders</h3>
<p>Let them get in one after the other, and let each pay what they add to the bill. If Ann is first, she
pays $6$. Then Bob gets in. The ride now costs $12$, so he adds $6$. Then Carol adds $30$.</p>
<p>But if Carol is first, she pays all $42$, and the others ride for nothing. So it matters who comes first,
and that isn't fair. Take all six orders and then the average:</p>
<table class="steps">
<thead><tr><th>order</th><th>Ann</th><th>Bob</th><th>Carol</th></tr></thead>
<tbody>
<tr><td>A, B, C</td><td>6</td><td>6</td><td>30</td></tr>
<tr><td>A, C, B</td><td>6</td><td>0</td><td>36</td></tr>
<tr><td>B, A, C</td><td>0</td><td>12</td><td>30</td></tr>
<tr><td>B, C, A</td><td>0</td><td>12</td><td>30</td></tr>
<tr><td>C, A, B</td><td>0</td><td>0</td><td>42</td></tr>
<tr><td>C, B, A</td><td>0</td><td>0</td><td>42</td></tr>
<tr><td>average</td><td class="result">2</td><td class="result">5</td><td class="result">35</td></tr>
</tbody>
</table>
<p>In every row the three numbers add up to $42$. So the averages do too, and the bill is paid.</p>

<h3 id="why-it-is-fair">Why It Is Fair</h3>
<p>You can also cut the road into three pieces. All three ride on the first one, so they share it. On the
second one only Bob and Carol are left. On the last one Carol is alone:</p>
<img src="img/taxi.svg" alt="the road in three pieces: the first costs 6 and is shared by Ann, Bob and Carol, 2 each; the second costs 6 and is shared by Bob and Carol, 3 each; the third costs 30 and Carol pays it alone; so Ann pays 2, Bob 5 and Carol 35" style="display: block; width: 90%; margin: 2em auto;"/>
<p>It is the same answer. We have only used four rules here:</p>
<ul>
<li>Together they pay exactly the bill.</li>
<li>Whoever adds the same pays the same. On the first piece that is everybody.</li>
<li>Whoever adds nothing pays nothing. Ann isn't in the car on the second piece.</li>
<li>Two bills can be shared one by one or together, and it makes no difference. So we may cut the road into
pieces.</li>
</ul>
<p><b>The rules leave no choice.</b> Shapley showed that you can cut every such problem into pieces in which some
people are equal and the others add nothing. For each piece the rules say who pays what. So there is only one
way to share that keeps all four, and it is the average over all orders.</p>

<h3 id="who-has-the-power">Who Has the Power?</h3>
<p>Now Ann has $2$ votes in a club, and Bob and Carol have $1$ each. To decide something, $3$ votes are needed.
Ann has half of the votes. Does she have half of the power?</p>
<p>Let them come in one after the other again and say yes. Whoever brings the votes to $3$ has made the
difference. If Bob comes first and Ann second, it is Ann.</p>
<p>Go through the six orders. Ann makes the difference whenever she comes second or third, and that is in $4$ of
them. Bob does it once, and Carol does it once. So Ann has two thirds of the power.</p>

<h3 id="a-vote-without-power">A Vote without Power</h3>
<p>In 1958 the European Economic Community began with six countries. France, Germany and Italy had $4$ votes each,
Belgium and the Netherlands $2$, and Luxembourg $1$. Of the $17$ votes, $12$ were needed:</p>
<img src="img/eec.svg" alt="bars for the six members of the 1958 EEC Council: France, Germany and Italy have 24% of the votes and 23% of the power each, Belgium and the Netherlands 12% of the votes and 15% of the power, and Luxembourg 6% of the votes and no power at all" style="display: block; width: 90%; margin: 2em auto;"/>
<p>Luxembourg had a vote and no power at all. The others only have even numbers of votes. So before Luxembourg
comes in, there are never exactly $11$ votes, and its single vote never makes the difference.</p>
<p>If $13$ votes had been needed, it would have had as much power as Belgium.</p>
<p>In the Security Council of the United Nations, $9$ of $15$ votes are needed, and all $5$ permanent members have to
agree. Each of these has $19.6\%$ of the power. Each of the other ten has $0.19\%$, about a hundred times
less.</p>

<h3 id="without-all-the-orders">Without All the Orders</h3>
<p>For $15$ countries there are more than a trillion orders. You don't need to go through them.</p>
<p><b>Only who came before matters.</b> It makes no difference in which order they came. Look at Carol in the taxi:</p>
<table class="steps">
<thead><tr><th>before Carol</th><th>orders</th><th>she adds</th></tr></thead>
<tbody>
<tr><td>nobody</td><td>2</td><td>42</td></tr>
<tr><td>Ann</td><td>1</td><td>36</td></tr>
<tr><td>Bob</td><td>1</td><td>30</td></tr>
<tr><td>Ann and Bob</td><td>2</td><td>30</td></tr>
</tbody>
</table>
<p>$2 \cdot 42 + 36 + 30 + 2 \cdot 30 = 210$, and a sixth of that is $35$. For $15$ countries this leaves about
$16{,}000$ groups for each of them instead of a trillion orders.</p>
<p><b>For votes it is even easier.</b> There you only need to know how many came before and how many votes they have.
You count such groups in a table, as with the coins in
<a href="../dynamic-programming/index.html">Dynamic Programming</a>. With $n$ members and $W$ votes in all, this takes
$O(n^2 W)$ steps for each member.</p>

<h3 id="the-formula">The Formula</h3>
<p>Write $v(S)$ for what a group $S$ costs or earns. If $i$ comes in after the group, $i$ adds
$$d_i(S) = v(S \cup \{i\}) - v(S).$$
There are $n$ members. If the $k$ members of $S$ come before $i$, they can come in $k!$ orders, and those after
$i$ in $(n - k - 1)!$ orders. In the taxi, nobody is before Carol in $0! \cdot 2! = 2$ orders. So the share of $i$ is
$$\phi_i = \sum_S \frac{k!\,(n - k - 1)!}{n!} \, d_i(S).$$
The sum goes over all groups $S$ without $i$.</p>

<h3 id="sampling">Sampling</h3>
<p>What if there are $100$ members and no shortcut? Then draw some orders at random and take the average of
those. In the taxi, Carol's share is then typically wrong by this much:</p>
<table class="steps">
<thead><tr><th>random orders</th><th>error in euros</th></tr></thead>
<tbody>
<tr><td>100</td><td>0.54</td></tr>
<tr><td>400</td><td>0.27</td></tr>
<tr><td>1,600</td><td>0.13</td></tr>
</tbody>
</table>
<p>Four times as many orders make the error half as large. It doesn't depend on how many orders there are in all,
and that is why this works for large groups.</p>
<p><b>Explaining a model.</b> A program says that a flat is worth $300{,}000$ euros. How much of that is due to its size, and
how much to the street? The inputs are now the people in the taxi, and each gets what it adds on average. The method
SHAP by Scott Lundberg and Su-In Lee does this. The hard part is to say what the program would answer without
knowing the street. For that you have to put something in its place.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code># the power of player i: w are the votes, q are needed
# cnt[k][s]: groups of k others with s votes in all
shapley_shubik(w, q, i) {
  cnt[0][0] <- 1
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
<p>First the taxi. Change what the ride home costs for each of them, and see what they add in every order.</p>
<p>Below it you can enter the votes in a council and how many are needed. You see the power of each member, and an
estimate from random orders.</p>
'''
demo_js = ESC + r'''
function shTaxi() {
    const out = document.getElementById('shtout'), fare = ['sha', 'shb', 'shc'].map(id => Number(document.getElementById(id).value));
    if (!fare.every(x => x >= 0 && x <= 10000)) { out.textContent = 'Between 0 and 10,000 euros, please.'; return; }
    const v = S => Math.max(0, ...fare.filter((_, i) => S >> i & 1)), show = x => String(+x.toFixed(2));
    let html = '<table class="steps"><thead><tr><th>order</th><th>Ann</th><th>Bob</th><th>Carol</th></tr></thead><tbody>';
    for (const order of [[0, 1, 2], [0, 2, 1], [1, 0, 2], [1, 2, 0], [2, 0, 1], [2, 1, 0]]) {
        let S = 0; const adds = [0, 0, 0];
        for (const i of order) { adds[i] = v(S | 1 << i) - v(S); S |= 1 << i; }
        html += '<tr><td>' + order.map(i => 'ABC'[i]).join(', ') + '</td>' + adds.map(x => '<td>' + show(x) + '</td>').join('') + '</tr>';
    }
    out.innerHTML = html + '<tr><td>average</td>' + shapleyExact(3, v).map(x => '<td class="result">' + show(x) + '</td>').join('') + '</tr></tbody></table>';
}

function shRun() {
    const out = document.getElementById('shout'), w = document.getElementById('shw').value.split(/[\s,]+/).filter(Boolean).map(Number), q = +document.getElementById('shq').value, M = +document.getElementById('shm').value;
    const W = w.reduce((a, b) => a + b, 0);
    if (!w.length || w.length > 60 || w.some(x => !Number.isInteger(x) || x < 0) || W > 20000) { out.textContent = 'Up to 60 whole numbers, at most 20,000 votes in all.'; return; }
    if (!(q > 0 && q <= W)) { out.textContent = 'The votes needed must be between 1 and all ' + W + '.'; return; }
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
    out.innerHTML = svg + '</svg><p>Grey: share of the votes. Blue: power (' + ms.toFixed(0) + ' ms).' + (est ? ' Red: estimate from ' + M.toLocaleString('en-US') + ' random orders.' : '') + ' Power: ' + exact.map(p => (100 * p).toFixed(1) + '%').join(', ') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>Ann <input id="sha" size="4" value="6" oninput="shTaxi()"/></label>
  <label>Bob <input id="shb" size="4" value="12" oninput="shTaxi()"/></label>
  <label>Carol <input id="shc" size="4" value="42" oninput="shTaxi()"/></label>
  <div id="shtout"></div>
  <label>votes <input id="shw" size="30" value="4, 4, 4, 2, 2, 1"/></label>
  <label>needed <input id="shq" size="5" value="12"/></label>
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
page('shapley-value/index.html', 'Shapley Value', body, 'cores/shapley-value.js', demo_js, demo_html, 'shTaxi(); shRun();', further)
