import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to fit as many nuts as possible into a jar. You shake it hard,
then less and less, and they settle closer than you could have laid them by
hand. If you only ever pushed them down, they would jam. A little disorder at
the right time helps.</p>
<p>This post describes simulated annealing, a random local search for hard optimisation
problems that sometimes takes a step that makes things worse. Plain local search, always
moving to a better neighbour, stops at the first local minimum it reaches. Annealing
accepts a move that raises the cost by $\Delta$ with probability $e^{-\Delta/T}$. The temperature $T$
starts high, so it wanders freely, and falls slowly, so it settles into a deep minimum.</p>
<p>Kirkpatrick, Gelatt and Vecchi (1983) and, independently, Černý (1985) took the idea from metallurgy,
where a metal cooled slowly forms larger crystals with less stored energy. It is used for chip placement
and routing, timetables, and protein and molecule configurations. It is
also popular in contest "heuristic" rounds, because it needs only a cost function and a
way to make small changes. Each fixed temperature runs <a href="../metropolis-hastings/index.html">Metropolis-Hastings</a>, and that is why it
works.</p>
<p>I like it because the whole method is one line of acceptance rule and a
cooling schedule, and it often comes within a few percent of the best answer on
problems that have no good exact algorithm.</p>

<h3 id="the-acceptance-rule">The Acceptance Rule</h3>
<p>Pick a random neighbour of the current state, a small change, and compute
$\Delta = \text{cost(new)} - \text{cost(old)}$. If $\Delta \le 0$, move. Otherwise move
with probability $e^{-\Delta / T}$. A step that costs $1$ more is taken
$37\%$ of the time at $T = 1$, $14\%$ at $T = 0.5$, and once in $22{,}000$
tries at $T = 0.1$.</p>
<p>At a fixed $T$ this is exactly the Metropolis
rule, and the chain spends time in each state in proportion to the Boltzmann weight
$$\pi_T(x) \propto e^{-\text{cost}(x)/T}.$$
At high $T$ all states are almost equally likely. As $T \to 0$ the weight of every state
but the cheapest goes to zero relative to the cheapest: a state $\Delta$ above the
minimum is $e^{-\Delta/T}$ times as likely. With six states and energies
$0, 1, 1, 2, 3, 0.5$ at $T = 0.8$, the demo's code visited each in the predicted
share to within $0.005$. At $T = 0.05$ it spent over $99\%$ of its time in the minimum.</p>
<p>Annealing exploits that: start where the chain mixes quickly, then lower $T$ so slowly
that the chain keeps up with its changing target. If it keeps up, it ends near the
global minimum. Uphill moves are what carry it out of local minima on the way. In the
runs below, $43\%$ of the accepted moves went uphill.</p>

<h3 id="a-travelling-salesman">A Travelling Salesman</h3>
<p>For the travelling salesman, a state is a tour of the cities. A move reverses a random
stretch of it, a 2-opt move, which swaps two edges for two others. The cost change needs
only those four edges, $O(1)$ per move however long the tour is. With geometric cooling
from $0.3$ times the average edge of the random start to $1/1000$ of it:</p>
<img src="img/cooling.svg" alt="left, the tour length of one annealing run on 120 random cities falling from about 29 to 8.8 as the temperature, a straight dashed line on a log scale, falls; right, the final tour of length 8.77, from a random start of length 61.4" style="display: block; width: 95%; margin: 2em auto;"/>
<p>On $200$ random cities in the unit square, two million moves took about a quarter of a
second. The tours averaged $11.06$, against $11.83$ for 2-opt descent stopped at its first
local minimum. The best of $5$ annealing runs was $10.90$, against $11.51$ for the best of
$5$ descents. On $60$ small instances of $5$ to $10$ cities annealing found the optimal tour every time,
checked against <a href="../held-karp/index.html">Held-Karp</a>.</p>

<h3 id="cooling-schedules">Cooling Schedules</h3>
<ul>
<li><em>Geometric</em>, $T \leftarrow \alpha T$ with $\alpha$ just below $1$, is the
usual choice. The demo uses it, with $\alpha$ set so that $T$ goes from $T_0$ to $T_1$ in the
given number of moves.</li>
<li><em>The guarantee</em>: Hajek (1988) proved that $T_k = c / \log k$ reaches a global
minimum with probability tending to $1$, if $c$ is at least the depth of the deepest local
minimum that is not global. That is far too slow to use, but it explains why slower cooling helps.</li>
<li><em>Choosing $T_0$ and $T_1$</em>: start where a good share, say half, of uphill moves are accepted, and stop where
almost none are. Measure the typical $\Delta$ of a move and pick temperatures relative to it.
Tuning on $200$ cities: $400{,}000$ moves gave $11.45$, two million gave $11.10$,
and starting at a third of the temperature as well gave $10.99$. Doubling the moves again bought only
$0.05$ more.</li>
<li><em>Restarts and reheating</em>: several independent runs, or raising $T$ again when the search
stalls, use the same time differently. Parallel tempering runs chains at several temperatures and
swaps states between them.</li>
</ul>
<p>Annealing is a heuristic. It gives no bound on how far it is from the optimum, unlike <a href="../approximation-algorithms/index.html">Set Cover and Vertex Cover Approximations</a>. For a
problem with good structure, such as linear programs or matchings, an exact algorithm wins. It
earns its place on the messy problems in between.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>anneal(x, T0, T1, moves) {
  alpha <- (T1 / T0)^(1 / moves); T <- T0
  best <- x
  repeat moves times {
    y <- random neighbour of x
    delta <- cost(y) - cost(x)
    if delta <= 0 or random() < exp(-delta / T)
      x <- y
    if cost(x) < cost(best): best <- x
    T <- alpha * T
  }
  return best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can anneal a tour through random cities and watch it cool, or run plain 2-opt
descent from a random start for comparison.</p>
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
    const msg = live ? (mode === 'annealing' ? 'Annealing: ' : 'Annealed: ') + saSt.done.toLocaleString('en-US') + ' of ' + saSt.moves.toLocaleString('en-US') + ' moves, temperature ' + saSt.T.toPrecision(3) + ', length ' + L.toFixed(3) + ', ' + (saSt.accepted ? Math.round(100 * saSt.uphill / saSt.accepted) : 0) + '% of accepted moves uphill.'
        : '2-opt descent stopped at a local minimum: length ' + L.toFixed(3) + '.';
    document.getElementById('saout').innerHTML = svg + '<p>' + saP.length + ' cities. ' + msg + ' For many random cities in the unit square the optimum approaches 0.7124 √n = ' + (0.7124 * Math.sqrt(saP.length)).toFixed(2) + '; the edges of the square make small instances longer.</p>';
}
'''
demo_html = r'''
<div id="demo">
  cities <input id="san" value="150" size="5"/> moves <input id="samoves" value="1000000" size="9"/>
  <button onClick="saNew()">New cities</button>
  <button onClick="saStart(true)">Anneal</button>
  <button onClick="saFinish()">Finish</button>
  <button onClick="saDescent()">Descent only</button>
  <div id="saout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1126/science.220.4598.671">Optimization by Simulated Annealing</a> - Kirkpatrick, Gelatt and Vecchi (1983), Science.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF00940812">Thermodynamical Approach to the Traveling Salesman Problem</a> - Černý (1985), the same idea found independently.</li>',
 '<li><a rel="external" href="https://doi.org/10.1287/moor.13.2.311">Cooling Schedules for Optimal Annealing</a> - Hajek (1988), when logarithmic cooling reaches the global minimum.</li>',
]
page('simulated-annealing/index.html', 'Simulated Annealing', body, 'cores/simulated-annealing.js', demo_js, demo_html, 'saNew();', further)
