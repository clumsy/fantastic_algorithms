import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Water runs from a spring to a town, through a network of pipes. Some are wide, some are narrow. How much can arrive at most? And if the town needs more, which pipe should you replace?</p>
<p>Often you replace a pipe by a wider one and nothing changes at all, because it was narrow somewhere else.</p>
<p>The same question comes up with cars on roads, with data in cables, and with people who have to leave a stadium. It even comes up where nothing flows at all. Can this team still win the league? Which pixels belong to the person, and which to the background?</p>
<p>I like it because you may make mistakes. You send the water somewhere, and later you can still change your mind.</p>

<h3 id="augmenting-paths">Changing Your Mind</h3>
<p>Begin with a tiny network. From the spring $s$ one pipe goes to $A$ and one to $B$. From $A$ and from $B$ one goes to the town $t$. There is also a pipe across, from $A$ to $B$. Each can carry $10$.</p>
<p>You send the first water a silly way, from $s$ to $A$, across to $B$ and on to $t$. Now look for a second way:</p>
<table class="steps words">
<thead><tr><th>way</th><th>carries</th><th>what is full then</th></tr></thead>
<tbody>
<tr><td>s, A, B, t</td><td>10</td><td>s to A, A to B, B to t</td></tr>
<tr><td>s, B, and then?</td><td></td><td>B to t is full</td></tr>
<tr><td>s, B, back to A, t</td><td class="result">10</td><td>s to B, A to t</td></tr>
</tbody>
</table>
<p>What does "back to $A$" mean? No water flows backwards. $B$ now gets its water straight from the spring, so it no longer needs the $10$ from $A$. $A$ keeps them and sends them to the town itself. In the end nothing goes through the pipe across, and $20$ arrive.</p>
<p><b>So each pipe has two numbers. What still fits in, and what you can take back.</b> That's why no beginning is wrong. You look for a way, send as much as fits, and repeat until there is none.</p>

<h3 id="the-level-graph">All Short Ways at Once</h3>
<p>Here is a larger network. It says on each pipe how much runs through it and how much fits:</p>
<img src="img/phase1.svg" alt="a network from s to t in four columns; s to A 10 of 10, s to B 4 of 10, A to C 4 of 4, A to D 6 of 8, B to D 4 of 9, C to t 4 of 10, D to t 10 of 10, and dashed A to B 0 of 2 and D to C 0 of 6"/>
<p>The columns say how many pipes you are away from the spring. Every shortest way goes one column to the right with each pipe. So in the first round leave out the dashed ones, and fill all short ways one after the other:</p>
<table class="steps">
<thead><tr><th>round</th><th>way</th><th>the narrowest place</th><th>arrives</th></tr></thead>
<tbody>
<tr><td>1</td><td>s, A, C, t</td><td>4, from A to C</td><td>4</td></tr>
<tr><td>1</td><td>s, A, D, t</td><td>6, left from s to A</td><td>10</td></tr>
<tr><td>1</td><td>s, B, D, t</td><td>4, left from D to t</td><td class="result">14</td></tr>
<tr><td>2</td><td>s, B, D, C, t</td><td>5, left from B to D</td><td class="result">19</td></tr>
</tbody>
</table>
<p>After the first round every short way is blocked somewhere. So look again how far everything is from the spring. Now the town is four pipes away, and there is one such way. After that there is none at all, and you are done.</p>

<h3 id="phases">Why Short Ways First?</h3>
<p>Go back to the tiny network. Let the four pipes outside carry a million each, and the one across only $1$. If you are clumsy, you go across every time, once there and once back. Each time only $1$ arrives, and you need two million ways.</p>
<p>If you take the short ways first, you need two.</p>
<p>And since each round makes the ways longer, there can't be many rounds. A way can't be longer than the number of places. In practice it is far fewer. In a network with $2{,}000$ places and $20{,}000$ pipes it took three rounds and six milliseconds.</p>

<h3 id="the-narrowest-place">Where Is It Too Narrow?</h3>
<p>Is $19$ really the most? Look where water could still get to. From $s$ to $B$ one more would fit. From $B$ you can't get any further, because the pipe to $D$ is full. So only $s$ and $B$ can be reached.</p>
<p>Now draw a line round these two. Two pipes lead out, from $s$ to $A$ with $10$ and from $B$ to $D$ with $9$. All water has to go through one of them, and that makes $19$. <b>More can't get out, whatever you do.</b></p>
<p>This also answers the question about the town. You have to replace one of these two pipes. All others can stay as they are. In the demo they are red.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>There is a whole family of such questions:</p>
<ul>
<li><b>As much as possible, from one place to another.</b> Take this.</li>
<li><b>Pairs, such as helpers and jobs.</b> Then every pipe carries only one, and it becomes <a href="../hopcroft-karp/index.html">Hopcroft-Karp</a>.</li>
<li><b>Each pipe costs something.</b> See <a href="../min-cost-flow/index.html">the cheapest flow</a>.</li>
<li><b>Through some pipes there must be at least so much.</b> See <a href="../flows-with-lower-bounds/index.html">the seven nurses</a>.</li>
<li><b>Very many pipes.</b> Then it can be faster to <a href="../push-relabel/index.html">flood the network</a> and let the rest run back.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Don't forget the way back.</b> If you only write down what still fits in, you get stuck in the tiny network with $10$. It is the most common mistake, and with many examples you don't notice it.</p>
<p><b>Several springs or towns.</b> Add one large spring in front of them, with pipes to all, as wide as you like.</p>
<p><b>A place can be narrow too.</b> A pump, for example, that can only do $5$. Make two places of it, with a pipe of $5$ between them.</p>
<p><b>Don't try the same dead end again.</b> Remember for each place which pipes led nowhere in this round. Without that it can become very slow.</p>
<p>In books this is maximum flow, the line round the places is a minimum cut, and a way is an augmenting path. Lester Ford and Delbert Fulkerson described it in 1956. Yefim Dinitz found the rounds in 1970, and since then his name has been spelled Dinic.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>most(s, t) {
  sum <- 0
  while t can be reached from s {
    column[v] <- how many pipes v is away from s
    next[v] <- the first pipe of v, for every v
    while (d <- send(s, any amount)) > 0:
      sum <- sum + d
  }
  return sum
}

send(v, amount) {
  if v = t: return amount
  for each pipe v -> w, from next[v] on {
    if something fits and column[w] = column[v] + 1 {
      d <- send(w, min(amount, what fits))
      if d > 0 {
        d less fits into v -> w
        d more can be taken back, w -> v
        return d
      }
    }
    next[v] <- the pipe after this one   # dead end
  }
  return 0
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each entry is a pipe, from where, to where, and how much it can carry. The spring is $s$ and the town is $t$. The red pipes are the ones that are too narrow. Make one of them wider and see what happens. Then do it with a blue one.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function dnRun() {
    const { names, E } = gdParse(document.getElementById('dnedges').value, true), out = document.getElementById('dnout');
    const s = names.indexOf('s'), t = names.indexOf('t');
    if (s < 0 || t < 0) { out.innerHTML = '<p>Call the spring s and the town t.</p>'; return; }
    const g = new Dinic(names.length), ids = E.map(([u, v, c]) => g.addEdge(u, v, Math.max(0, c))), st = { phases: 0, paths: 0 };
    const { flow, side } = g.maxFlow(s, t, st);
    const cut = E.map(([u, v]) => side[u] && !side[v]);
    out.innerHTML = gdDraw(names, E, { directed: true, edgeColor: i => cut[i] ? 'red' : g.flowOn(ids[i]) > 0 ? 'blue' : 'gray', edgeLabel: i => g.flowOn(ids[i]) + '/' + E[i][2], nodeFill: v => side[v] ? '#e8eeff' : 'white' }) +
        '<p><b>' + flow + '</b> can arrive, after ' + st.phases + (st.phases === 1 ? ' round' : ' rounds') + ' with ' + st.paths + (st.paths === 1 ? ' way. ' : ' ways. ') + (flow > 0 ? 'More than that can\'t get out of the shaded places ' + names.filter((_, v) => side[v]).map(escapeHtml).join(', ') + ', because the red pipes carry only ' + E.reduce((a, [u, v, c], i) => a + (cut[i] ? c : 0), 0) + ' together.' : 'There is no way to the town.') + '</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="dnedges" rows="3" cols="60">s A 10, s B 10, A B 2, A C 4, A D 8, B D 9, C t 10, D C 6, D t 10</textarea><br/>
  <button onClick="dnRun()">Let it flow</button>
  <div id="dnout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/11685654_10">Dinitz\' Algorithm: The Original Version and Even\'s Version</a> - Dinitz (2006), on the 1970 algorithm and how it is usually implemented.</li>',
 '<li><a href="../hopcroft-karp/index.html">Hopcroft-Karp Matching</a> - Dinic\'s phases on a bipartite graph.</li>',
 '<li><a href="../gomory-hu/index.html">Gomory-Hu Trees</a> - all-pairs minimum cuts from $n - 1$ maximum flows.</li>',
]
page('dinic/index.html', "Dinic's Maximum Flow", body, 'cores/dinic.js', demo_js, demo_html, 'dnRun();', further)
