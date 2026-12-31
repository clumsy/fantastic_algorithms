import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to go for a walk and come back to where you began, without using any road twice. You may begin wherever you like. What is the shortest round trip there is?</p>
<p>On a small map you see it. On a large one you don't, because there can be more round trips than anybody can count. But you needn't look at them one by one.</p>
<p>Pour water on a village and let it run along all roads at the same speed. <b>Where it comes from two sides, a round trip closes.</b> Do that in every village, and keep the shortest.</p>
<p>That is useful to know about a network. If a road fails, how long is the way round? In codes that correct mistakes, short round trips do harm, so you look for them on purpose.</p>
<p>I like it because a single try may be wrong, and all together are still exactly right.</p>

<h3 id="one-search">Six Villages</h3>
<p>The villages A to F lie in a ring, and there is one more road from B to D. We begin at A, and in each step the water gets one road further:</p>
<table class="steps words">
<thead><tr><th>step</th><th>the water gets to</th></tr></thead>
<tbody>
<tr><td>0</td><td>A</td></tr>
<tr><td>1</td><td>B and F</td></tr>
<tr><td>2</td><td>C and D (from B), E (from F)</td></tr>
</tbody>
</table>
<p>Now all have been reached. The road from C to D hasn't been used yet. At both of its ends there is water after two steps. So a round trip closes here. From A to C are 2 roads, the road itself is 1, and from D back to A are 2. That makes <b>5</b>.</p>
<p>But look at the map. From A to C and from D to A you go over B both times. So the road between A and B would be used twice, and that isn't allowed. The real round trip is B, C, D, and it is only 3 long:</p>
<img src="img/rings.svg" alt="the six villages twice with the number of steps in each; on the left the water begins at A, and the road between C and D closes something that seems to be 5 long; on the right it begins at B, and the round trip B, C, D with 3 roads is orange"/>

<h3 id="why-every-start">Try Every Village</h3>
<p>So the first try was too long. It is as if you walked down your own street, once around the block and back up the street, and counted the street too. You have to begin <em>on</em> the round trip. But you don't know where it is. So begin everywhere:</p>
<table class="steps">
<thead><tr><th>begin at</th><th>A</th><th>B</th><th>C</th><th>D</th><th>E</th><th>F</th></tr></thead>
<tbody>
<tr><td>shortest</td><td>5</td><td class="result">3</td><td class="result">3</td><td class="result">3</td><td>5</td><td>5</td></tr>
</tbody>
</table>
<p>The smallest number is 3, and that is right. Why can you rely on it?</p>
<ul>
<li><b>It is never too small.</b> Each number belongs to a round trip that really exists. It may be shorter than the number says, but never longer.</li>
<li><b>And once it is exactly right.</b> If you begin on the shortest round trip, the water runs around it in both directions. There is no short cut, otherwise it wouldn't be the shortest. So the two meet on the far side after exactly its length.</li>
</ul>

<h3 id="stop-early">You Can Stop Early</h3>
<p>If you have already found one with 5 roads, you needn't go on for long from the next village. After two steps nothing shorter than 5 can come any more. So most tries are over very quickly. In a network with many short round trips it is hardly more than a look at the neighbours.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what the roads are like:</p>
<ul>
<li><b>All roads count the same.</b> Take this.</li>
<li><b>Roads have different lengths.</b> Then take <a href="../dijkstra/index.html">Dijkstra</a> from every village. The rest is the same.</li>
<li><b>One-way streets.</b> Then begin at each village and look when the water first comes back to it.</li>
<li><b>You only want to know whether there is a round trip at all.</b> Then a single walk is enough. See <a href="../bfs-dfs/index.html">looking for a way out</a>. If you meet somebody you know already, there is one.</li>
<li><b>The cheapest round trip for each road.</b> See <a href="../min-mean-cycle/index.html">the tram that runs all day</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't go straight back.</b> The road on which the water has just come isn't a round trip. Remember where it came from.</p>
<p><b>Two roads between the same villages</b> are a round trip of length 2. So remember the road and not only the village.</p>
<p><b>Don't stop at the first one that closes.</b> In the same step a shorter one may come a moment later. It can be shorter by one.</p>
<p><b>If nothing ever closes,</b> there is no round trip. Then the map looks like a tree.</p>
<p>Alon Itai and Michael Rodeh studied this in 1978. The length of the shortest round trip is called the girth of a network.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>shortest_round_trip(villages) {
  best <- infinity
  for each village s {
    steps[s] <- 0, the water begins at s
    for each village u in the order it is reached {
      if 2 * steps[u] + 1 >= best: stop with s
      for each road from u to v, except the one
          on which the water has come {
        if v is new: steps[v] <- steps[u] + 1
        else
          best <- min(best, steps[u] + 1 + steps[v])
      }
    }
  }
  return best
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the six villages, and each pair of letters is a road. The shortest round trip is orange. Take out <code>B D</code>. How long is it now? The second button shows a famous network in which every village has three roads, and still no round trip is shorter than 5.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function scRun() {
    const { names, E } = gdParse(document.getElementById('scedges').value, false);
    const r = shortestCycle(names.length, E.map(([u, v]) => [u, v]));
    const on = new Set();
    if (r.cycle) for (let i = 0; i < r.cycle.length; i++) { const a = r.cycle[i], b = r.cycle[(i + 1) % r.cycle.length]; on.add(E.findIndex(([x, y]) => (x === a && y === b) || (x === b && y === a))); }
    document.getElementById('scout').innerHTML = gdDraw(names, E, { edgeColor: i => on.has(i) ? 'darkorange' : 'gray' }) + '<p>' +
        (r.cycle ? 'The shortest round trip has <b>' + r.length + '</b> roads, ' + r.cycle.concat(r.cycle[0]).map(v => escapeHtml(names[v])).join(', ') + '.' : 'There is no round trip.') + '</p>';
}
function scExample(s) { document.getElementById('scedges').value = s; scRun(); }
'''
demo_html = r'''
<div id="demo">
  <textarea id="scedges" rows="3" cols="44" style="max-width: 100%;" aria-label="the roads">A B, B C, C D, D E, E F, F A, B D</textarea><br/>
  <button onClick="scRun()">Find</button>
  <button onClick="scExample('0 1, 1 2, 2 3, 3 4, 4 0, 0 5, 1 6, 2 7, 3 8, 4 9, 5 7, 7 9, 9 6, 6 8, 8 5')">Three roads each</button>
  <button onClick="scExample('1 2, 2 3, 3 4, 4 5')">All in a row</button>
  <div id="scout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1137/0207033">Finding a Minimum Circuit in a Graph</a> - Itai and Rodeh (1978), the BFS method and faster ones using matrix multiplication.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Petersen_graph">Petersen graph</a> - Wikipedia.</li>',
]
page('shortest-cycle/index.html', 'Shortest Cycle', body, 'cores/shortest-cycle.js', demo_js, demo_html, 'scRun();', further)
