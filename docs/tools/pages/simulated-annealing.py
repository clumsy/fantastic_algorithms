import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to fit as many nuts as possible into a jar. You shake it hard, then less and less. The nuts settle closer together than you could have laid them by hand. If you had only pushed them down, they would have jammed.</p>
<p>A little disorder at the right time helps. That is true for nuts, and it is true for a computer that looks for a good answer.</p>
<p>A smith knows it too. If he lets hot metal cool down slowly, it gets even and tough. If he throws it into water, it gets brittle. Scott Kirkpatrick and his colleagues at IBM had this in mind in 1983 when they tried to place thousands of parts on a chip.</p>
<p>Since then people have used it for timetables, for the routes of lorries, for folding molecules, and for everything where you can say how good an answer is but not how to find the best one.</p>
<p>I like it because the rule is one line long, and it says that you should sometimes do the wrong thing.</p>

<h3 id="seven-places">Seven Places in the Hills</h3>
<p>You walk along a path and look for the lowest place. These are the heights:</p>
<table class="steps">
<thead><tr><th>place</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th></tr></thead>
<tbody>
<tr><td>height</td><td>5</td><td>3</td><td>4</td><td>6</td><td>2</td><td class="result">1</td><td>4</td></tr>
</tbody>
</table>
<p>You begin at place $1$. If you only ever go down, you come to place $2$, with the height $3$. On both sides it goes up, so you stay there. The lowest place is $6$, but between you and it there is a hill.</p>
<p><b>To get there you must go up first</b>, by $1$ and then by $2$. So let us allow that now and then. How often? That depends on two things, how much it goes up and how hot it is:</p>
<table class="steps">
<thead><tr><th>temperature</th><th>up by 1</th><th>up by 2</th><th>over the hill</th></tr></thead>
<tbody>
<tr><td>2</td><td>61%</td><td>37%</td><td class="result">22%</td></tr>
<tr><td>1</td><td>37%</td><td>14%</td><td>5%</td></tr>
<tr><td>0.5</td><td>14%</td><td>2%</td><td>0.2%</td></tr>
<tr><td>0.1</td><td>1 in 22,000</td><td>never, really</td><td>never</td></tr>
</tbody>
</table>
<p>When it is hot, you wander about, up and down. When it is cold, you only go down. <b>So begin hot and cool down slowly.</b> At first you get over every hill. Later only over small ones. In the end you settle in the deepest valley that you have found.</p>

<h3 id="the-acceptance-rule">The Rule</h3>
<p>Make a small random change. If the result is better, take it. If it is worse by $\Delta$, take it with the chance
$$e^{-\Delta / T}.$$</p>
<p>$T$ is the temperature. That is all. A program needs three lines for it.</p>
<p><b>Why this formula?</b> Physicists use it for atoms in a hot metal. If you keep the temperature the same for a long time, you spend more time in low places than in high ones, and exactly as much more as the formula says. The colder it is, the more time you spend in the lowest place of all. See <a href="../metropolis-hastings/index.html">Metropolis-Hastings</a> for that.</p>

<h3 id="a-travelling-salesman">A Round Trip</h3>
<p>A salesman wants to visit $120$ cities and come home, with as little driving as possible. A small change is to take a piece of the trip and drive it backwards. Only two roads are different after that, so you know at once how much longer or shorter it is.</p>
<img src="img/cooling.svg" alt="left: the length of the trip falls from about 29 to 8.8 while the temperature, a dashed line, falls; right: the trip in the end, without crossings, 8.77 long"/>
<p>The random trip at the beginning had the length $61$. In the end it is $8.8$. It took $400{,}000$ tries, and that is less than a second.</p>
<p>Then we took $200$ cities and compared. If you only ever accept what is better, you end at $11.83$ on average. With cooling you end at $11.06$. That is $7\%$ less driving, for one more line of code. For small trips, where the best one can be worked out, it found the best one every time.</p>

<h3 id="cooling-schedules">How to Cool</h3>
<p>These rules work for most problems:</p>
<ul>
<li><b>Where to begin.</b> Try a few hundred changes and see how much worse they usually are. Begin so hot that about half of the bad ones are accepted.</li>
<li><b>Where to stop.</b> When hardly any bad change is accepted any more.</li>
<li><b>In between</b>, multiply the temperature again and again by a number just below $1$, such as $0.99999$.</li>
<li><b>More time is better, but not much.</b> With $400{,}000$ tries it was $11.45$, with two million $11.10$. Twice as many as that saved only $0.05$ more.</li>
</ul>
<p><b>Is it sure to find the best?</b> If you cool slowly enough, yes. That has been proved. But "slowly enough" means longer than anybody wants to wait.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Look at your problem first:</p>
<ul>
<li><b>There is a method that is exact and fast</b>, as for shortest ways or for matching. Take that one.</li>
<li><b>You know the slope</b>, and there are few valleys. Go down the slope.</li>
<li><b>It is messy, you can judge an answer quickly, and you can change it a little.</b> Take this one.</li>
</ul>
<p><b>Everything depends on the small change.</b> It should really be small, and it should be quick to say what it costs. If you have to work out the whole trip again after each try, you get a thousand times fewer tries.</p>
<p><b>Remember the best that you have seen.</b> At the end you may be somewhere else.</p>
<p><b>The temperature must fit your numbers.</b> If a usual change costs $1{,}000$ and not $1$, then $T = 1$ is icy cold.</p>
<p><b>You never know how good it is.</b> It may be the best answer or $5\%$ worse. Run it a few times from different beginnings. If the results are nearly the same, that is a good sign. If you need a promise, look at <a href="../approximation-algorithms/index.html">approximation algorithms</a>.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cool_down(x, hot, cold, tries) {
  shrink <- (cold / hot)^(1 / tries)
  T <- hot
  best <- x
  repeat tries times {
    y <- x with a small random change
    d <- cost(y) - cost(x)
    if d &lt;= 0 or random() &lt; e^(-d / T):
      x <- y
    if cost(x) &lt; cost(best):
      best <- x
    T <- T * shrink
  }
  return best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Let the trip cool down and watch. At first it is a tangle, then the long roads disappear, and in the end only small corners change. "Only better" is the same without ever accepting anything worse. Compare the two lengths.</p>
'''
demo_js = ESC + r'''

let saP = [], saSt = null, saTimer = null, saSeed = 1;
function saCities() {
    const n = Math.max(4, Math.min(1000, Math.floor(Number(document.getElementById('san').value)) || 150)), r = mulberry(saSeed++);
    saP = Array.from({ length: n }, () => [r(), r()]);
}
function saStop() { if (saTimer) { clearTimeout(saTimer); saTimer = null; } }
function saNew() { saStop(); saCities(); saStart(false); }
function saStart(animate) {
    saStop(); if (!saP.length) saCities();
    const moves = Math.max(1000, Math.min(2e7, Math.floor(Number(document.getElementById('samoves').value)) || 1e6));
    saSt = makeAnnealer(saP, { moves, seed: saSeed });
    if (!animate) { saSt.run(Infinity); saDraw('annealed'); return; }
    const chunk = Math.ceil(moves / 150);
    const tick = () => { saSt.run(chunk); saDraw('annealing'); if (saSt.done < saSt.moves) saTimer = setTimeout(tick, 16); else { saTimer = null; saDraw('annealed'); } };
    tick();
}
function saFinish() { if (!saSt) return; saStop(); saSt.run(Infinity); saDraw('annealed'); }
function saDescent() { saStop(); if (!saP.length) saCities(); const r = twoOptDescent(saP, saSeed); saDraw('descent', r.tour, r.length); }
function saDraw(mode, tour, len) {
    const W = 400, S = 380, live = mode !== 'descent', t = tour || (mode === 'annealed' ? saSt.bestTour : saSt.tour), L = len ?? tourLength(saP, t);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + W + '" width="60%" xmlns="http://www.w3.org/2000/svg"><polyline points="' + t.concat(t.slice(0, 1)).map(v => (10 + saP[v][0] * S).toFixed(1) + ',' + (10 + saP[v][1] * S).toFixed(1)).join(' ') + '" fill="none" stroke="red" stroke-width="1.5"/>';
    saP.forEach(([x, y]) => svg += '<circle cx="' + (10 + x * S) + '" cy="' + (10 + y * S) + '" r="2.5" fill="currentColor"/>');
    svg += '</svg>';
    const msg = live ? (mode === 'annealing' ? 'Cooling: ' : 'Cold: ') + saSt.done.toLocaleString('en-US') + ' of ' + saSt.moves.toLocaleString('en-US') + ' tries, temperature ' + saSt.T.toPrecision(3) + ', length ' + L.toFixed(3) + ', ' + (saSt.accepted ? Math.round(100 * saSt.uphill / saSt.accepted) : 0) + '% of the accepted changes made it longer.'
        : '2-opt descent stopped at a local minimum: length ' + L.toFixed(3) + '.';
    document.getElementById('saout').innerHTML = svg + '<p>' + saP.length + ' cities. ' + msg + ' For very many cities the best trip would be about ' + (0.7124 * Math.sqrt(saP.length)).toFixed(2) + ' long, for few it is a little longer.</p>';
}
'''
demo_html = r'''
<div id="demo">
  cities <input id="san" value="150" size="5"/> tries <input id="samoves" value="1000000" size="9"/>
  <button onClick="saNew()">New cities</button>
  <button onClick="saStart(true)">Cool down</button>
  <button onClick="saFinish()">To the end</button>
  <button onClick="saDescent()">Only better</button>
  <div id="saout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1126/science.220.4598.671">Optimization by Simulated Annealing</a> - Kirkpatrick, Gelatt and Vecchi (1983), Science.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF00940812">Thermodynamical Approach to the Traveling Salesman Problem</a> - Černý (1985), the same idea found independently.</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/moor.13.2.311">Cooling Schedules for Optimal Annealing</a> - Hajek (1988), when logarithmic cooling reaches the global minimum.</li>',
]
page('simulated-annealing/index.html', 'Simulated Annealing', body, 'cores/simulated-annealing.js', demo_js, demo_html, 'saNew();', further)
