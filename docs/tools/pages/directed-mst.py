import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Water from a spring has to reach four villages. Each pipe has a pump that pushes the water one way only. Which pipes do you build, so that every village gets water and you pay as little as possible?</p>
<p>Let every village take the cheapest pipe that comes in. That sounds right, and it nearly is. But if village $B$ gets its water from $C$, and $C$ gets it from $B$, both stay dry.</p>
<p>The repair is surprisingly small. You treat $B$ and $C$ as one place and ask what it costs to break into the ring.</p>
<p>Programs that take sentences apart use the same method. There every word chooses the word that it belongs to, and nobody may choose in a circle. Yoeng-jin Chu and Tseng-hong Liu found it in 1965, and Jack Edmonds found it again two years later.</p>
<p>I like it because the greedy answer is nearly right, and you only pay for the place where it is wrong.</p>

<h3 id="cheapest-edge-in">Four Villages</h3>
<p>These are all the pipes that could be built, and what they cost:</p>
<table class="steps">
<thead><tr><th>village</th><th>pipes that come in</th><th>cheapest</th></tr></thead>
<tbody>
<tr><td>A</td><td>from the spring 4, from D 9</td><td>4</td></tr>
<tr><td>B</td><td>from the spring 9, from A 6, from C 1</td><td class="result">1, from C</td></tr>
<tr><td>C</td><td>from the spring 8, from B 2</td><td class="result">2, from B</td></tr>
<tr><td>D</td><td>from A 7, from C 5</td><td>5, from C</td></tr>
</tbody>
</table>
<p>Every village needs exactly one pipe that comes in. So nobody can do it for less than $4 + 1 + 2 + 5 = 12$. If all of them got water, this would be the answer.</p>
<img src="img/graph.svg" alt="two drawings of the spring S and the villages A, B, C and D; left: every village's cheapest pipe in blue, and in red the pipes between B and C that form a ring; right: the best plan in blue, from S to A, A to B, B to C and C to D, for 17"/>
<p>But look at the red ring on the left. $B$ and $C$ pass the same water back and forth, and $D$ gets nothing either.</p>

<h3 id="contracting-a-cycle">Breaking Into the Ring</h3>
<p>Some pipe must lead into the ring from outside. And when it comes in at $B$, then $B$ no longer needs the pipe from $C$. So you pay for the new pipe, but you save the old one:</p>
<table class="steps">
<thead><tr><th>way in</th><th>pipe</th><th>saves</th><th>costs more</th></tr></thead>
<tbody>
<tr><td>spring to B</td><td>9</td><td>1</td><td>8</td></tr>
<tr><td>spring to C</td><td>8</td><td>2</td><td>6</td></tr>
<tr><td>A to B</td><td>6</td><td>1</td><td class="result">5</td></tr>
</tbody>
</table>
<p><b>Now treat the ring as one village.</b> The pipes into it cost what is in the last column. You have a smaller puzzle with the spring, $A$, the ring and $D$. Again everybody takes the cheapest: $A$ from the spring for $4$, the ring from $A$ for $5$, and $D$ from the ring for $5$. This time there is no ring, so you are done.</p>
<p><b>Then open the ring again.</b> The pipe from $A$ comes in at $B$, so the one from $C$ to $B$ goes. The pipe from $B$ to $C$ stays. The whole plan is spring to $A$, $A$ to $B$, $B$ to $C$, $C$ to $D$, and it costs $4 + 6 + 2 + 5 = 17$.</p>
<p>You can check it another way. $12$ was too little, and to break in cost $5$ more. $12 + 5 = 17$.</p>

<h3 id="why-it-works">Why You Pay for Only One Break</h3>
<p>Couldn't it be better to break the ring in two places? No. If water comes in at one place, it runs through the whole ring by itself, over the cheapest pipes that there are. A second way in would replace a cheap pipe with one that costs more.</p>
<p>So one break is enough, and the last column tells you which one is the cheapest.</p>
<p><b>In the smaller puzzle a new ring can appear</b>, perhaps with the old one as a part of it. Then do the same again. Each time there are fewer places, so it must end.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Whenever each thing hangs on exactly one other thing:</p>
<ul>
<li><b>Sentences.</b> In "the old man sleeps", "the" and "old" belong to "man", and "man" belongs to "sleeps". A program gives points to every possible pair. The best tree without a ring is the structure of the sentence.</li>
<li><b>Sending news through a network</b> where the lines cost different amounts in the two directions.</li>
<li><b>Where did it come from?</b> You have many versions of an old text or of a virus, and you know how far each is from each other one. The cheapest tree says which was probably copied from which.</li>
</ul>
<p><b>If the pipes work in both directions</b>, it is much easier. Then take a normal <a href="../minimum-spanning-tree/index.html">minimum spanning tree</a>. Don't use that method here. It takes cheap pipes without looking which way they push.</p>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Some villages can't be reached at all.</b> Then at some point a village, or a whole ring, has no pipe that comes in. So say clearly that there is no answer.</p>
<p><b>It isn't the shortest way for each village.</b> All of them together cost as little as possible. One village may get its water over a long detour. If each should have its own cheapest way, take <a href="../dijkstra/index.html">Dijkstra</a>.</p>
<p><b>You don't know where to begin?</b> Then add a spring that is joined to every place by a very expensive pipe. The plan will use only one of them, and that tells you the best place to begin.</p>
<p><b>How long does it take?</b> Every round looks at all $E$ pipes and removes at least one place. For $V$ places that is $O(VE)$. A thousand places with ten thousand pipes are at most ten million steps. Robert Tarjan made it much faster in 1977, with heaps that can be joined.</p>
<p>In books such a tree is called an arborescence, and to treat the ring as one place is to contract it.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>plan(places, pipes, spring) {
  for each place v except the spring:
    in[v] <- the cheapest pipe that comes into v
    if there is none: return impossible
  if the pipes in[v] have no ring: return them

  R <- a ring among them
  make R one place r:
    a pipe into v in R of cost w
      now costs w - cost(in[v])
    pipes inside R are dropped
  T <- plan(the smaller puzzle, spring)
  p <- the pipe of T that comes into r
  v <- the place in R where p really ends
  return T, and all pipes of R except in[v]
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Here is a new puzzle with the spring at $0$, in red. The blue pipes are the cheapest plan. Follow them backwards from any village, and you always come to the spring.</p>
'''
demo_js = ESC + r'''

let dmG = null;
function dmNew() {
    const n = Number(document.getElementById('dmn').value), E = [];
    const seen = [0], rest = Array.from({ length: n - 1 }, (_, i) => i + 1).sort(() => Math.random() - 0.5);
    for (const v of rest) { E.push([seen[Math.floor(Math.random() * seen.length)], v, 10 + Math.floor(Math.random() * 20)]); seen.push(v); }   // every vertex reachable
    for (let i = 0; i < 2 * n; i++) { const u = Math.floor(Math.random() * n), v = Math.floor(Math.random() * n); if (u !== v) E.push([u, v, 1 + Math.floor(Math.random() * 20)]); }
    dmG = { n, E, A: arborescence(n, E, 0) }; dmDraw();
}
function dmDraw() {
    const { n, E, A } = dmG, on = new Set(A ? A.chosen : []), P = i => [190 + 140 * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 160 + 140 * Math.sin(2 * Math.PI * i / n - Math.PI / 2)];
    let svg = '<svg viewBox="0 0 380 330" width="380" height="330" xmlns="http://www.w3.org/2000/svg"><defs><marker id="dmar" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="7" markerHeight="7" orient="auto"><path d="M0,0 L10,5 L0,10 z" fill="blue"/></marker></defs>';
    E.forEach(([u, v, w], i) => {
        const a = P(u), b = P(v), dx = b[0] - a[0], dy = b[1] - a[1], L = Math.hypot(dx, dy), s = 13 / L, ch = on.has(i);
        if (!ch) { svg += '<line x1="' + (a[0] + dx * s).toFixed(1) + '" y1="' + (a[1] + dy * s).toFixed(1) + '" x2="' + (b[0] - dx * s).toFixed(1) + '" y2="' + (b[1] - dy * s).toFixed(1) + '" stroke="#999999" stroke-width="0.7"/>'; return; }
        svg += '<line x1="' + (a[0] + dx * s).toFixed(1) + '" y1="' + (a[1] + dy * s).toFixed(1) + '" x2="' + (b[0] - dx * s).toFixed(1) + '" y2="' + (b[1] - dy * s).toFixed(1) + '" stroke="blue" stroke-width="2.2" marker-end="url(#dmar)"/>';
        svg += '<text x="' + ((a[0] + b[0]) / 2 - dy / L * 9).toFixed(1) + '" y="' + ((a[1] + b[1]) / 2 + dx / L * 9 + 4).toFixed(1) + '" font-size="11" text-anchor="middle" fill="blue">' + w + '</text>';
    });
    for (let i = 0; i < n; i++) { const a = P(i); svg += '<circle cx="' + a[0].toFixed(1) + '" cy="' + a[1].toFixed(1) + '" r="11" fill="white" stroke="' + (i ? 'black' : 'red') + '" stroke-width="' + (i ? 1 : 2) + '"/><text x="' + a[0].toFixed(1) + '" y="' + (a[1] + 4).toFixed(1) + '" font-size="11" text-anchor="middle">' + i + '</text>'; }
    document.getElementById('dmfig').innerHTML = svg + '</svg>';
    document.getElementById('dmout').textContent = A ? (n - 1) + ' villages and ' + E.length + ' possible pipes. The cheapest plan costs ' + A.weight + '.' : 'The water does not reach every village. Try again.';
}
'''
demo_html = r'''
<div id="demo">
  <p><label>villages <select id="dmn" onchange="dmNew()"><option value="6">5</option><option value="9" selected>8</option><option value="12">11</option></select></label>
  <button onClick="dmNew()">New puzzle</button></p>
  <div id="dmfig"></div>
  <p id="dmout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.6028/jres.071B.032">Optimum Branchings</a> - Edmonds (1967), Journal of Research of the National Bureau of Standards.</li>',
 '<li><a rel="external" href="https://doi.org/10.1002/net.3230070103">Finding Optimum Branchings</a> - Tarjan (1977), Networks: $O(E \\log V)$.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF02579168">Efficient Algorithms for Finding Minimum Spanning Trees in Undirected and Directed Graphs</a> - Gabow, Galil, Spencer and Tarjan (1986), Combinatorica.</li>',
 '<li><a rel="external" href="https://aclanthology.org/H05-1066/">Non-Projective Dependency Parsing using Spanning Tree Algorithms</a> - McDonald, Pereira, Ribarov and Hajič (2005), the arborescence as a parser.</li>',
]
page('directed-mst/index.html', 'Minimum Spanning Arborescence by Chu-Liu/Edmonds', body, 'cores/directed-mst.js', demo_js, demo_html, 'dmNew();', further)
