import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You run a delivery service. In your book stand the deliveries for today, each with a time and a place. A lorry can do two of them, one after the other, if it gets from the first to the second in time. How few lorries are enough?</p>
<p>Trying it out takes long. And even if you find a plan with three lorries, a doubt is left. Would two have been enough after all?</p>
<p>There is a simple way to be sure. Look for three deliveries of which no lorry can do two. Then you need at least three, and nobody can argue about it. The surprising thing is that you can always find such a proof. If two lorries aren't enough, three such deliveries always exist.</p>
<p>In the same way you plan rooms for meetings, gates for planes, or machines for jobs that build on each other.</p>
<p>I like it because the plan and the proof that it can't be done better come out of the same calculation.</p>

<h3 id="chains-and-antichains">Seven Deliveries</h3>
<p>All customers live along one long road, and a lorry drives one kilometre per minute. These are the deliveries for this morning:</p>
<table class="steps">
<thead><tr><th></th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th><th>F</th><th>G</th></tr></thead>
<tbody>
<tr><td>time</td><td>8:00</td><td>8:10</td><td>8:10</td><td>8:50</td><td>9:00</td><td>9:10</td><td>9:10</td></tr>
<tr><td>kilometre</td><td>50</td><td>10</td><td>30</td><td>30</td><td>10</td><td>40</td><td>60</td></tr>
</tbody>
</table>
<p>After A a lorry has $50$ minutes until D and only $20$ kilometres to drive. That works. From A to C it has ten minutes for $20$ kilometres. That doesn't.</p>
<p>The simplest plan is to give each lorry the nearest delivery that it can still reach. That makes four lorries. But three are enough:</p>
<table class="steps words">
<thead><tr><th></th><th>nearest next</th><th>the best plan</th></tr></thead>
<tbody>
<tr><td>lorry 1</td><td>A, F</td><td class="result">A, D, F</td></tr>
<tr><td>lorry 2</td><td>B, E</td><td class="result">B, G</td></tr>
<tr><td>lorry 3</td><td>C, D</td><td class="result">C, E</td></tr>
<tr><td>lorry 4</td><td>G</td><td></td></tr>
</tbody>
</table>
<img src="img/chains.svg" alt="the seven deliveries with the time to the right and the kilometre upwards; three lines in different colours join A, D, F, then B, G, then C, E; dashed rings stand round A, B and C"/>
<p>Are two enough as well? Look at the rings, A, B and C. From none of them does a lorry get to another in time. <b>So each of these three needs a lorry of its own.</b> With that it is settled. Three is the smallest number.</p>

<h3 id="matching">How Do You Find the Plan?</h3>
<p>Think of it like this. At first each delivery has its own lorry, so there are seven. Now let one delivery follow another in the same lorry. Then you save one. If D follows A, there are six left, and so on.</p>
<p>Each delivery can be followed by one other at most, and can itself follow only one. So you are looking for as many pairs "before and after" as possible. That is the same as <a href="../hopcroft-karp/index.html">helpers at the party</a>, where as many as possible find a partner. On the left stand all seven as "before", and on the right all seven as "after".</p>
<p>Here you find four pairs, A–D, D–F, B–G and C–E. Seven less four is three.</p>
<p>And the proof? It comes with it. When no more pairs can be found, some deliveries are left over in a certain way. If you follow up why that is so, you come to A, B and C.</p>

<h3 id="why-equal">Why Are the Two Numbers Always Equal?</h3>
<p>It is easy to see that you need at least as many lorries as there are deliveries that can't be combined. The other direction is the surprise. You never need more than that.</p>
<p>So there are never bad days on which every few deliveries can be combined and you still need more lorries. If you need five, you can always name five that all get in each other's way.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what is in the way of what:</p>
<ul>
<li><b>If B can follow A and C can follow B, then C can follow A.</b> It is always like that with times. Take this.</li>
<li><b>Only times and no places, like meetings in rooms.</b> Then it is much easier. Count how many are going on at the same time. See <a href="../greedy-exchange/index.html">one after the other</a>.</li>
<li><b>One row of numbers, and you want the longest that keeps rising.</b> See <a href="../patience-sorting/index.html">a game of patience</a>. There the same law is hidden.</li>
<li><b>A trip costs something, and it should be cheap in all.</b> See <a href="../min-cost-flow/index.html">the cheapest flow</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Write down all pairs, not only neighbours.</b> A lorry may leave out a delivery that somebody else does. So A–F is a pair too, even though D lies in between.</p>
<p><b>The time for unloading.</b> Add it to each delivery. Otherwise the plan is too tight.</p>
<p><b>Where does the lorry start?</b> Here it can be anywhere in the morning. If they all start from the yard, put that in as the first delivery for each.</p>
<p><b>A plan with few lorries can be a bad plan.</b> Here only their number counts, not how far they drive.</p>
<p>Robert Dilworth proved it in 1950, and Ray Fulkerson showed in 1956 how to calculate it. In books the trips are chains, and deliveries that get in each other's way are an antichain.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>fewest_lorries(deliveries) {
  left: every delivery as "before"
  right: every delivery as "after"
  join i on the left to j on the right
    if a lorry gets from i to j in time
  P <- as many pairs as possible, each delivery
       once at most on the left and on the right
  for each delivery that follows nobody
    a new lorry does it, then the one after it, ...
  return the trips      # deliveries less pairs in P
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each point is a delivery, with the time to the right and the place upwards. Each line is the trip of one lorry. The points with a ring all get in each other's way. How many lorries do you need for twice as many deliveries? It is less than twice as many.</p>
'''
demo_js = ESC + r'''

function dwRun() {
    const n = Math.max(2, Math.min(150, parseInt(document.getElementById('dwn').value, 10) || 30));
    const P = Array.from({ length: n }, () => [Math.random(), Math.random()]);
    const less = (i, j) => i !== j && Math.abs(P[i][1] - P[j][1]) <= P[j][0] - P[i][0];      // in time at one length a minute
    const t = performance.now(), { chains, antichain } = minChainCover(n, less), ms = performance.now() - t;
    const S = 380, X = p => 10 + p[0] * (S - 20), Y = p => S - 10 - p[1] * (S - 20), cols = ['blue', 'red', 'darkgreen', 'darkorange', 'purple', 'teal', 'brown', 'magenta', 'navy', 'olive'];
    let svg = '<svg viewBox="0 0 ' + S + ' ' + S + '" width="' + S + '" style="max-width: 100%; border: 1px solid #ccc;" xmlns="http://www.w3.org/2000/svg">';
    chains.forEach((c, k) => { const col = cols[k % cols.length]; for (let i = 0; i + 1 < c.length; i++) svg += '<line x1="' + X(P[c[i]]) + '" y1="' + Y(P[c[i]]) + '" x2="' + X(P[c[i + 1]]) + '" y2="' + Y(P[c[i + 1]]) + '" stroke="' + col + '" stroke-width="2"/>';
        for (const u of c) svg += '<circle cx="' + X(P[u]) + '" cy="' + Y(P[u]) + '" r="4" fill="' + col + '"/>'; });
    for (const u of antichain) svg += '<circle cx="' + X(P[u]) + '" cy="' + Y(P[u]) + '" r="9" fill="none" stroke="black" stroke-dasharray="3 2"/>';
    document.getElementById('dwout').innerHTML = svg + '</svg><p>' + 'For ' + n + ' deliveries <b>' + chains.length + ' lorr' + (chains.length === 1 ? 'y is' : 'ies are') + '</b> enough. The ' + antichain.length + ' with a ring all get in each other’s way, so fewer won’t do.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <label>deliveries <input type="number" id="dwn" value="30" min="2" max="150" style="width: 5em;" /></label>
  <button onClick="dwRun()">Another day</button>
  <div id="dwout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.2307/1969503">A Decomposition Theorem for Partially Ordered Sets</a> - Dilworth (1950), the theorem.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2033375">Note on Dilworth\'s Decomposition Theorem for Partially Ordered Sets</a> - Fulkerson (1956), the proof by bipartite matching.</li>',
 '<li><a href="../patience-sorting/index.html">Patience Sorting</a> - the dual for sequences: the longest increasing subsequence equals the fewest decreasing piles.</li>',
]
page('dilworth/index.html', "Dilworth's Theorem", body, 'cores/dilworth.js', demo_js, demo_html, 'dwRun();', further)
