import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A courier has $17$ parcels in her van. She wants to bring them all and be home again as early as possible. In what order should she drive?</p>
<p>She could try every order. But there are $350$ million million of them. If a computer looks at a million every second, it is done in eleven years. By then nobody wants the parcels any more.</p>
<p>With one idea it takes less than a tenth of a second. And the result is really the best one, not just a good one.</p>
<p>The same question comes up for a machine that drills holes in a plate, for a school bus, and for a walk through a town with a list of sights.</p>
<p>I like it because the idea is to forget something. Usually programs get faster if they remember more.</p>

<h3 id="forgetting-the-order">Four Parcels</h3>
<p>Let us take four parcels, for A, B, C and D, and the courier starts at home. This is how many minutes she needs from door to door:</p>
<table class="steps">
<thead><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th></tr></thead>
<tbody>
<tr><td>home</td><td>3</td><td>8</td><td>4</td><td>4</td></tr>
<tr><td>A</td><td></td><td>5</td><td>4</td><td>7</td></tr>
<tr><td>B</td><td>5</td><td></td><td>7</td><td>12</td></tr>
<tr><td>C</td><td>4</td><td>7</td><td></td><td>6</td></tr>
</tbody>
</table>
<p>The easy way would be to drive to the nearest door each time. First A, then C, then D. But now B is left over, far away on the other side. That makes $33$ minutes. It can be done in $25$:</p>
<img src="img/tour.svg" alt="two maps with home and four doors; left the way to the nearest door each time, 33 minutes, with one long line back across the map; right the best round, home, A, B, C, D, home, 25 minutes"/>
<p>So how do you find the best round? Imagine the courier at the door of C. She has already been at A and B. There are two ways how this can have come about:</p>
<table class="steps">
<thead><tr><th>been so far</th><th>minutes</th><th></th></tr></thead>
<tbody>
<tr><td>home, A, B, C</td><td>3 + 5 + 7</td><td class="result">15</td></tr>
<tr><td>home, B, A, C</td><td>8 + 5 + 4</td><td>17</td></tr>
</tbody>
</table>
<p>What comes next is the same for both. She stands in the same place, and the same parcels are left. So the second way can never win any more. <b>You may forget it for ever, and with it everything that would have come after it.</b></p>
<p>You only need to write down three things. Which parcels are gone, where she stands now, and how many minutes it took at best. In what order she did it doesn't matter.</p>

<h3 id="step-by-step">From Small to Large</h3>
<p>Now build it up. First all notes with one parcel gone, then those with two, then three. Each note comes from the smaller ones. For example, all four are gone, and she stands at D. Where was she just before?</p>
<table class="steps">
<thead><tr><th>just before at</th><th>best until there</th><th>on to D</th><th>together</th></tr></thead>
<tbody>
<tr><td>A</td><td>16</td><td>7</td><td>23</td></tr>
<tr><td>B</td><td>13</td><td>12</td><td>25</td></tr>
<tr><td>C</td><td>15</td><td>6</td><td class="result">21</td></tr>
</tbody>
</table>
<p>The $15$ is the one from above. So the best is $21$, and four minutes home make $25$. You do the same for A, B and C as the last door, and take the smallest of the four.</p>
<p>And the way itself? In each note you also write where she came from. Then you can read it backwards at the end.</p>

<h3 id="how-much-it-saves">How Much It Saves</h3>
<p>Each parcel is either gone or not. So with one parcel more there are twice as many notes. With the orders it is much worse:</p>
<table class="steps">
<thead><tr><th>parcels</th><th>orders</th><th>notes</th></tr></thead>
<tbody>
<tr><td>4</td><td>24</td><td>32</td></tr>
<tr><td>10</td><td>3,628,800</td><td>5,120</td></tr>
<tr><td>17</td><td>356 million million</td><td class="result">1,114,112</td></tr>
</tbody>
</table>
<p>With four parcels it isn't worth it yet. With $17$ my browser needs $84$ thousandths of a second.</p>
<p>But don't rejoice too early. Doubling is still a lot. With $25$ parcels the notes fill several gigabytes, and with $40$ no computer in the world has room for them.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on how many places there are, and on how good it has to be:</p>
<ul>
<li><b>Up to about twenty places, and it must be the best.</b> Take this.</li>
<li><b>Hundreds of places, and good is good enough.</b> Start with any round and <a href="../simulated-annealing/index.html">improve it bit by bit</a>. Usually only a few percent are missing.</li>
<li><b>Hundreds of places, and it must be the best.</b> There are large programs for that. They need days sometimes.</li>
<li><b>Not every door but every street,</b> like a postman. That is much easier, see <a href="../chinese-postman/index.html">the postman</a>.</li>
<li><b>Everything should only be connected,</b> without a round. See <a href="../minimum-spanning-tree/index.html">the cheapest net</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Memory is full before time runs out.</b> You need the notes with five parcels only for those with six. If you only want the minutes, you can throw the old ones away.</p>
<p><b>Where she stands belongs in the note.</b> If you only write down which parcels are gone, the result is wrong. The way on depends on where you are.</p>
<p><b>One-way streets are no problem.</b> The minutes there and back may differ. And if there is no road at all, write infinity.</p>
<p><b>Which parcels are gone</b> fits into one number. Each parcel gets a bit, $1$ for gone. That makes the program short and fast.</p>
<p>Michael Held and Richard Karp published it in 1962, and Richard Bellman in the same year. Since then nobody has found a way that is really faster for all cases. In books it is called the travelling salesman problem.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>shortest_round(minutes) {
  best[only home, at home] <- 0
  for each group of places with home, small ones first
    for each place v in the group
      for each place w outside of it {
        t <- best[group, at v] + minutes[v][w]
        if t &lt; best[group and w, at w] {
          best[group and w, at w] <- t
          came_from[group and w, at w] <- v
        }
      }
  return the smallest of
    best[all, at v] + minutes[v][home]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here the doors are scattered at random, and the red point is home. You get the shortest round. Then take one place more, and one more again. How much longer does it take each time?</p>
'''
demo_js = ESC + r'''

function hkRun() {
    const n = Math.max(2, Math.min(19, parseInt(document.getElementById('hkn').value, 10) || 10));
    const P = Array.from({ length: n }, () => [Math.random(), Math.random()]);
    const D = P.map(a => P.map(b => Math.hypot(a[0] - b[0], a[1] - b[1])));
    const t = performance.now(), r = heldKarp(D), ms = performance.now() - t;
    const S = 380, X = p => 15 + p[0] * (S - 30), Y = p => 15 + p[1] * (S - 30);
    let svg = '<svg viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg">';
    for (let i = 0; i + 1 < r.tour.length; i++) svg += '<line x1="' + X(P[r.tour[i]]) + '" y1="' + Y(P[r.tour[i]]) + '" x2="' + X(P[r.tour[i + 1]]) + '" y2="' + Y(P[r.tour[i + 1]]) + '" stroke="blue" stroke-width="1.5"/>';
    P.forEach((p, i) => svg += '<circle cx="' + X(p) + '" cy="' + Y(p) + '" r="4" fill="' + (i ? 'black' : 'red') + '"/>');
    let fact = 1; for (let i = 2; i < n; i++) fact *= i;
    document.getElementById('hkout').innerHTML = svg + '</svg><p>' + n + ' places. The best of ' + (fact / 2 < 1e15 ? Math.max(1, fact / 2).toLocaleString('en-US') : (fact / 2).toExponential(1)) + ' rounds, found in ' + ms.toFixed(1) + ' thousandths of a second.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>places <input type="number" id="hkn" value="12" min="2" max="19" style="width: 4em;" /></label>
  <button onClick="hkRun()">Other places</button>
  <div id="hkout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0110015">A Dynamic Programming Approach to Sequencing Problems</a> - Held and Karp (1962).</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321105.321111">Dynamic Programming Treatment of the Travelling Salesman Problem</a> - Bellman (1962), the same recurrence.</li>',
 '<li><a href="../dynamic-programming/index.html">Dynamic Programming, Pattern by Pattern</a> - more DP over subsets.</li>',
]
page('held-karp/index.html', 'Held-Karp', body, 'cores/held-karp.js', demo_js, demo_html, 'hkRun();', further)
