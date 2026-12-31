import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In winter a tree falls across a road. Usually that is no trouble, you just drive another way. But there are roads where a tree cuts off a whole valley. Which ones are they? The snowplough should clear those first.</p>
<p>You could close each road on paper and look whether everybody can still get everywhere. With a thousand roads you would have to look at the whole map a thousand times.</p>
<p>Once is enough. You walk through all villages, number them, and in each you remember a second number. At the end you know every road and every village on which everything depends.</p>
<p>In the same way you find the one cable or the one computer in a network that must not fail.</p>
<p>I like it because you ask just one question in each village. How far back up can I get from here if I don't use the road I came by?</p>

<h3 id="the-pieces">Six Villages</h3>
<p>There are two groups of three villages, and one road between them. We begin in A and always walk on to a village where we haven't been yet. Each gets a number when we come there for the first time:</p>
<img src="img/graph.svg" alt="six villages; A, B and C form a triangle, D, E and F form another, and a dashed road joins C and D; the numbers 1 to 6 stand next to them in the order A, B, C, D, E, F; C and D are shaded"/>
<p>From C there is a road straight back to A, and from F one back to D. We have been to both already, so we don't walk along these roads. But we remember them. They are ways back that don't use the road we came by.</p>
<p>Now the second number. <b>What is the smallest number that you can get back to from here, or from any village that we walked to after it?</b></p>
<table class="steps words">
<thead><tr><th>village</th><th>number</th><th>gets back to</th><th>because</th></tr></thead>
<tbody>
<tr><td>A</td><td>1</td><td>1</td><td>we began here</td></tr>
<tr><td>B</td><td>2</td><td>1</td><td>on to C, and from there to A</td></tr>
<tr><td>C</td><td>3</td><td>1</td><td>the road to A</td></tr>
<tr><td>D</td><td>4</td><td class="result">4</td><td>no way back beyond D</td></tr>
<tr><td>E</td><td>5</td><td>4</td><td>on to F, and from there to D</td></tr>
<tr><td>F</td><td>6</td><td>4</td><td>the road to D</td></tr>
</tbody>
</table>
<p>Look at D. We came there from C, which has number $3$. But from D, E and F nobody gets further back than to $4$. So the road from C to D is the only one. If a tree falls there, the valley is cut off.</p>

<h3 id="low-links">The Rule for Roads and Villages</h3>
<p>For each road that we walked, compare two numbers. Say we came from $p$ to $v$:</p>
<ul>
<li><b>From $v$ you only get back to a larger number than that of $p$.</b> Then everything depends on this road. It is called a bridge.</li>
<li><b>From $v$ you get back to $p$ at best, and no further.</b> Then everything depends on the village $p$. If $p$ is snowed in, everything behind it is cut off.</li>
</ul>
<p>Why does "to $p$ itself" count for the village and not for the road? If you can get back to $p$ on another way, one closed road does no harm. But if $p$ itself is closed, both ways are gone.</p>
<p>In our example that holds for C, because of D. And it holds for D, because from E you get back to D at best. In the picture both are shaded.</p>
<p>For the village where we began the rule doesn't work, since there is nothing before it. Count how often you had to set out from there. If once was enough, nothing depends on it. If you had to set out twice, the two parts are joined only through it.</p>

<h3 id="groups">The Safe Groups</h3>
<p>If you take away all the bridges, groups are left. In each group no closed road can separate anybody. Here they are A, B, C and D, E, F.</p>
<p>You can get them on the same walk. Put every road on a pile when you come to it. As soon as you find a village on which everything behind it depends, take the pile off down to that road. That is one group.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you are afraid of:</p>
<ul>
<li><b>One road or one village fails.</b> Take this.</li>
<li><b>Several roads fail at the same time.</b> How many does it take at least? See <a href="../stoer-wagner/index.html">the weakest place in a net</a>.</li>
<li><b>There are only one-way streets.</b> Which villages can all reach each other? See <a href="../tarjan-scc/index.html">the same walk with arrows</a>.</li>
<li><b>New roads are being built, and you only want to know who is connected.</b> See <a href="../union-find/index.html">islands with signposts</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Two roads between the same villages.</b> Then neither of them is a bridge. So on the way back leave out only the one road that you came by, not every road to that village.</p>
<p><b>A village at the end of a road.</b> The road to it is a bridge. But nothing depends on the village itself. If it is snowed in, all the others can still reach each other.</p>
<p><b>Several countries without a road between them.</b> Begin again in each of them.</p>
<p><b>Very long roads.</b> With $100{,}000$ villages in one row a program that calls itself runs out of room. Then keep the list of villages yourself.</p>
<p>John Hopcroft and Robert Tarjan published it in 1973. In books the second number is the low-link, the villages are cut vertices, and the groups are biconnected components.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>visit(v, the road we came by) {
  number[v] <- the next number
  back[v] <- number[v]
  for each road r from v to w, but not that one {
    if w has no number yet {
      put r on the pile
      visit(w, r)
      back[v] <- min(back[v], back[w])
      if back[w] >= number[v] {
        everything behind w depends on v
        take the pile off down to r: one group
        if back[w] > number[v]: r is a bridge
      }
    } else if number[w] &lt; number[v] {   # a way back
      put r on the pile
      back[v] <- min(back[v], number[w])
    }
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Each pair of letters is a road. Bridges are dashed, and villages on which something depends are shaded. Each group has its own colour. Add the road B E. What is still in danger now?</p>
'''
demo_js = ESC + GRAPH_JS + r'''

function bcRun() {
    const { names, E } = gdParse(document.getElementById('bcedges').value, false);
    const r = biconnected(names.length, E.map(([u, v]) => [u, v]));
    const comp = new Int32Array(E.length).fill(-1);
    r.components.forEach((c, k) => c.forEach(e => comp[e] = k));
    const bridges = new Set(r.bridges), cut = new Set(r.cutVertices);
    let k2 = 0; const colorOf = {};
    r.components.forEach((c, k) => { if (c.length > 1 || !bridges.has(c[0])) colorOf[k] = GD_PALETTE[k2++ % GD_PALETTE.length]; });
    const svg = gdDraw(names, E, { edgeColor: i => bridges.has(i) ? 'black' : colorOf[comp[i]], edgeDash: i => bridges.has(i), nodeFill: v => cut.has(v) ? '#dddddd' : 'white' });
    document.getElementById('bcout').innerHTML = svg + '<p>' + 'There ' + (r.components.length === 1 ? 'is 1 group. ' : 'are ' + r.components.length + ' groups, and a bridge counts as one. ') + 'Bridges: ' + (r.bridges.length ? r.bridges.map(i => escapeHtml(names[E[i][0]]) + '–' + escapeHtml(names[E[i][1]])).join(', ') : 'none') +
        '. Everything also depends on: ' + (r.cutVertices.length ? r.cutVertices.map(v => escapeHtml(names[v])).join(', ') : 'nothing else') + '.</p>';
}
'''
demo_html = r'''
<div id="demo">
  <textarea id="bcedges" rows="3" cols="60">A B, B C, C A, C D, D E, E F, F D</textarea><br/>
  <button onClick="bcRun()">What is in danger?</button>
  <div id="bcout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1145/362248.362272">Algorithm 447: Efficient Algorithms for Graph Manipulation</a> - Hopcroft and Tarjan (1973), biconnected components in linear time.</li>',
 '<li><a rel="external" href="https://doi.org/10.1137/0201010">Depth-First Search and Linear Graph Algorithms</a> - Tarjan (1972), low-links for strong and biconnected components.</li>',
]
page('biconnected-components/index.html', 'Bridges and Biconnected Components', body, 'cores/biconnected-components.js', demo_js, demo_html, 'bcRun();', further)
