import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A tram runs round and round all day. There are several round trips it could take, and each stretch of track costs electricity. Which one is the cheapest?</p>
<p>Careful, the cheapest isn't the one with the smallest sum. A long round trip costs more than a short one, but it also has more stretches. If the tram runs all day anyway, what matters is <b>how much a stretch costs on average</b>.</p>
<p>The same question comes up with machines that do the same steps again and again. How much time does a step take on average, and which loop slows everything down? Or with money. If you change it round in a circle, where do you lose the least at each exchange?</p>
<p>You could write down all round trips. But in a large network there are more of them than anybody can count. It can be done with a small table.</p>
<p>I like it because at first sight the formula can't possibly be right. And then it is.</p>

<h3 id="three-stops">Three Stops</h3>
<p>There are three stops, A, B and C, and five stretches of track. Between A and B you can go in both directions, between B and C as well, and from C you can go back to A:</p>
<img src="img/graph.svg" alt="three stops; A to B costs 4 and back 2, B to C costs 1 and back 3, C to A costs 2; the round trip between B and C is orange"/>
<p>Here you can still write down all the round trips:</p>
<table class="steps words">
<thead><tr><th>round trip</th><th>costs</th><th>stretches</th><th>on average</th></tr></thead>
<tbody>
<tr><td>A, B, A</td><td>4 + 2 = 6</td><td>2</td><td>3</td></tr>
<tr><td>A, B, C, A</td><td>4 + 1 + 2 = 7</td><td>3</td><td>2.33</td></tr>
<tr><td>B, C, B</td><td>1 + 3 = 4</td><td>2</td><td class="result">2</td></tr>
</tbody>
</table>
<p>So the tram should go back and forth between B and C.</p>

<h3 id="walks-of-exactly-k-edges">Without Writing Down the Round Trips</h3>
<p>Ask something easier. What is the cheapest trip with exactly one stretch that ends at A? What is it with exactly two, and with exactly three? Where the trip begins doesn't matter. Each row follows from the one before it. To get to A with two stretches, you must have been at B or C with one:</p>
<table class="steps">
<thead><tr><th>stretches</th><th>to A</th><th>to B</th><th>to C</th></tr></thead>
<tbody>
<tr><td>0</td><td>0</td><td>0</td><td>0</td></tr>
<tr><td>1</td><td>2</td><td>3</td><td>1</td></tr>
<tr><td>2</td><td>3</td><td>4</td><td>4</td></tr>
<tr><td>3</td><td>6</td><td>7</td><td class="result">5</td></tr>
</tbody>
</table>
<p>With three stretches the tram has been at four stops. But there are only three different ones. So <b>one of them must have come up twice</b>, and in between there is a round trip. That is why we go exactly as far as there are stops.</p>
<p>Now compare the last row with the others. How much does each further stretch cost? For C, three stretches cost 5 and one costs 1. So the two further ones cost 4, and that is 2 each. Do that for each row, and take the largest:</p>
<table class="steps">
<thead><tr><th></th><th>from 0</th><th>from 1</th><th>from 2</th><th>largest</th></tr></thead>
<tbody>
<tr><td>A</td><td>6 / 3 = 2</td><td>4 / 2 = 2</td><td>3</td><td>3</td></tr>
<tr><td>B</td><td>7 / 3 = 2.33</td><td>4 / 2 = 2</td><td>3</td><td>3</td></tr>
<tr><td>C</td><td>5 / 3 = 1.67</td><td>4 / 2 = 2</td><td>1</td><td class="result">2</td></tr>
</tbody>
</table>
<p>The smallest of these is $2$, and that is exactly the average of the best round trip. To find the trip itself, go backwards along the three stretches to C, and look for the stop that comes up twice.</p>

<h3 id="why-it-works">Why Is That Right?</h3>
<p>Make every stretch cheaper by $2$. Then every average gets smaller by $2$, and so does every number in the last table. It is still the same round trip that is best, only now it costs exactly $0$. All the others cost $0$ or more.</p>
<p>So going round never saves anything now. For each stop there is a cheapest trip, and it needs no round trip, so it has fewer than three stretches. A trip with three stretches can't be cheaper than that. This is why the largest number in each row is at least $0$.</p>
<p>And for one stop it is exactly $0$. If you go round the free loop, you can use up as many stretches as you like without paying anything. So there is a trip with exactly three stretches that is just as cheap as the cheapest of all. Make every stretch dearer by $2$ again, and $2$ comes out.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what "cheapest" means to you:</p>
<ul>
<li><b>The smallest average.</b> Take this.</li>
<li><b>Is there a round trip that pays you money?</b> For that you only need <a href="../bellman-ford/index.html">Bellman-Ford</a>.</li>
<li><b>The fewest stretches.</b> That is the <a href="../shortest-cycle/index.html">shortest cycle</a>.</li>
<li><b>Each stretch takes a different time, and you want the smallest cost per minute.</b> Guess a number, take it away from every minute, and look with Bellman-Ford whether a round trip gets below zero. Then guess higher or lower. That also works here, if you don't need it to be exact.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Exactly so many stretches, not at most.</b> If you also allow fewer, the table is no use any more.</p>
<p><b>Some stops can't be reached with exactly three stretches.</b> Then leave them out. If that is so for all of them, there is no round trip at all.</p>
<p><b>First the largest, then the smallest.</b> In each row take the largest number, and from these the smallest. The other way round something else comes out.</p>
<p><b>The table gets large.</b> With ten thousand stops it has a hundred million numbers. You can calculate it twice and keep only two rows, if you don't mind the time.</p>
<p>Richard Karp published the formula in 1978. The average cost of a round trip is called the cycle mean.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cheapest_round_trip(stops, stretches) {
  n <- the number of stops
  cost[0][v] <- 0 for each stop v
  for k in 1 .. n
    for each stop v
      cost[k][v] <- the least of cost[k - 1][u] + w
                    over all stretches u to v for w
  for each stop v that can be reached with n
    worst[v] <- the largest of
        (cost[n][v] - cost[k][v]) / (n - k)
        for k in 0 .. n - 1
  return the smallest worst[v]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>In each group there are two stops and what the stretch between them costs. The best round trip is orange. Make the way from <code>C B</code> dearer, 5 in place of 3. Which round trip is the best now?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function mmRun() {
    const { names, E } = gdParse(document.getElementById('mmedges').value, true);
    const r = minMeanCycle(names.length, E);
    const on = new Set();
    if (r && r.cycle) for (let i = 0; i < r.cycle.length; i++) {
        const u = r.cycle[i], v = r.cycle[(i + 1) % r.cycle.length];
        let best = -1; E.forEach(([a, b, w], j) => { if (a === u && b === v && (best < 0 || w < E[best][2])) best = j; });
        on.add(best);
    }
    document.getElementById('mmout').innerHTML = gdDraw(names, E, { directed: true, edgeColor: i => on.has(i) ? 'darkorange' : 'black', edgeLabel: i => E[i][2] }) +
        '<p>' + (r ? 'The best round trip costs ' + (Math.round(r.mean * 1e3) / 1e3) + ' for each stretch' + (r.cycle ? ', and it goes ' + r.cycle.concat(r.cycle[0]).map(v => escapeHtml(names[v])).join(', ') : '') + '.' : 'There is no round trip.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="mmedges" rows="2" cols="44" style="max-width: 100%;" aria-label="the stretches">A B 4, B A 2, B C 1, C B 3, C A 2</textarea><br/>
  <button onClick="mmRun()">Find the best round trip</button>
  <div id="mmout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0012-365X(78)90011-0">A Characterization of the Minimum Cycle Mean in a Digraph</a> - Karp (1978), the theorem and the algorithm.</li>',
 '<li><a href="../hungarian/index.html">Hungarian Algorithm</a> - another place where shifting all weights by a constant changes nothing.</li>',
]
page('min-mean-cycle/index.html', "Karp's Minimum Mean Cycle", body, 'cores/min-mean-cycle.js', demo_js, demo_html, 'mmRun();', further)
