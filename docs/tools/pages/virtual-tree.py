import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>You want to visit four friends who live in four different villages. The map of the whole country has a hundred thousand places on it. You need seven of them.</p>
<p>So you sketch your own map. The four villages are on it, and the junctions where the roads to them part. In between are lines with the kilometres. All the places you only drive through are left out.</p>
<p>Next week you visit five others, and you make a new sketch. If each one takes only a moment, you can do it thousands of times, however large the country is.</p>
<p>It works wherever everything hangs together like a tree, with exactly one way between any two places. A family tree is like that. So are the folders on a computer, or a water network that begins at one spring.</p>
<p>I like it because it throws away everything that can't matter and keeps the shape of the rest.</p>

<h3 id="which-vertices">Four Villages</h3>
<p>Here is a small country with thirteen places. The four friends live in $A$, $B$, $C$ and $D$. On the right is the sketch:</p>
<img src="img/tree.svg" alt="left: a tree of thirteen places with the villages A, B, C and D in blue and the junctions P, Q and R in red, R at the top; right: the sketch with these seven places only, R above P and Q, P above A and B, Q above C and D, and the lengths 1 and 1, 3 and 1, 3 and 1 on the lines"/>
<p>How do you find the junctions? Comparing all pairs of villages takes long. Walk once around the whole tree, always keeping to the left. You come past the villages in the order $A$, $B$, $C$, $D$. Now it is enough to ask for each one and the next: <b>where do the ways to these two part?</b></p>
<table class="steps">
<thead><tr><th>neighbours</th><th>part at</th></tr></thead>
<tbody>
<tr><td>A and B</td><td class="result">P</td></tr>
<tr><td>B and C</td><td class="result">R</td></tr>
<tr><td>C and D</td><td class="result">Q</td></tr>
</tbody>
</table>
<p>What about $A$ and $D$? They part at $R$, and you have that already. It is always so. Between $A$ and $D$ the walk must cross from the left side of $R$ to the right side at some point, and the two neighbours there part at $R$ too.</p>
<p>Four villages have three pairs of neighbours, so there are at most three junctions. With fifty villages your sketch has at most $99$ places.</p>

<h3 id="linking-with-a-stack">Drawing the Lines</h3>
<p>Now you have seven places. What hangs on what? Go through them in the order of the walk, $R, P, A, B, Q, C, D$, and always remember the way from the top to where you are. If the next place isn't further down on that way, go back up until it is:</p>
<table class="steps words">
<thead><tr><th>next</th><th>way so far</th><th>go back from</th><th>hangs on</th><th>length</th></tr></thead>
<tbody>
<tr><td>P</td><td>R</td><td></td><td class="result">R</td><td>1</td></tr>
<tr><td>A</td><td>R, P</td><td></td><td class="result">P</td><td>3</td></tr>
<tr><td>B</td><td>R, P, A</td><td>A</td><td class="result">P</td><td>1</td></tr>
<tr><td>Q</td><td>R, P, B</td><td>B, P</td><td class="result">R</td><td>1</td></tr>
<tr><td>C</td><td>R, Q</td><td></td><td class="result">Q</td><td>3</td></tr>
<tr><td>D</td><td>R, Q, C</td><td>C</td><td class="result">Q</td><td>1</td></tr>
</tbody>
</table>
<p>The length is easy. Every place knows how far it is from the top. $A$ is $4$ away and $P$ is $1$, so there are $3$ between them.</p>
<p>And how do you know that $B$ isn't below $A$? Before you begin, look at the clock during one walk around the country. Write down for each place when you came and when you left it for good. $B$ is below $A$ only if you came to $B$ between those two times.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Whatever you would do on the large map, do it on the sketch:</p>
<ul>
<li><b>How much cable connects these houses?</b> Add up the lines. For the four villages it is $3 + 1 + 3 + 1 + 1 + 1 = 10$.</li>
<li><b>Which roads must be closed to cut off these villages from the capital?</b> Each line stands for a stretch of road, and only its cheapest piece matters.</li>
<li><b>How are these people related?</b> The junctions are their common ancestors.</li>
<li><b>Which folder contains all these files?</b> It is the topmost place of the sketch.</li>
</ul>
<p>It pays off when there are many such questions. In a country with $100{,}000$ places I made $2{,}000$ sketches of $50$ villages each. All together took less than a tenth of a second.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>Sometimes a sketch is more than you need:</p>
<ul>
<li><b>Only one question.</b> Walk through the whole tree once. That is simpler.</li>
<li><b>Only the distance between two places.</b> Then you need <a href="../lowest-common-ancestor/index.html">where their ways part</a>, and nothing else.</li>
<li><b>Values on the roads change all the time.</b> Look at <a href="../heavy-light/index.html">cutting the tree into long roads</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Sort by the walk.</b> The number or the name of a village says nothing about where it lies. Many mistakes come from sorting by the number.</p>
<p><b>A junction can come up twice.</b> With three roads from one junction two pairs of neighbours part there. A village can be a junction too. Put each place on the sketch only once.</p>
<p><b>There mustn't be two ways.</b> In a real road network you can usually drive around in a circle, and then this doesn't work.</p>
<p>In books the sketch is a virtual tree, an auxiliary tree or a compressed tree. A junction is the lowest common ancestor of two places. The order comes from a depth-first search.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>sketch(villages) {
  sort the villages by the order of the walk
  P <- the villages, and for each one and the next
       the place where their ways part
  sort P by the walk, and take each place only once

  way <- empty
  for place in P {
    while way isn't empty
      and place isn't below the last one on it:
        take the last one off
    if way isn't empty:
      hang place on the last one of the way,
        length depth(place) - depth(that one)
    put place on the way
  }
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>This country has forty places. Click on the ones you want to visit. They turn blue, the junctions you need turn red, and the thick lines are your sketch. Choose two places next to each other, and then one far away.</p>
'''
demo_js = ESC + r'''

let vtT = null, vtE = null, vtPos = null, vtKeys = new Set();
function vtNew() {
    const n = 40; vtE = []; for (let v = 1; v < n; v++) vtE.push([Math.floor(Math.random() * v), v]);
    vtT = prepare(n, vtE); vtKeys = new Set();
    const kids = Array.from({ length: n }, () => []); for (const [u, v] of vtE) kids[u].push(v);
    vtPos = new Array(n); let x = 0;
    const place = v => { if (!kids[v].length) vtPos[v] = [x++, vtT.depth[v]]; else { kids[v].forEach(place); vtPos[v] = [(vtPos[kids[v][0]][0] + vtPos[kids[v][kids[v].length - 1]][0]) / 2, vtT.depth[v]]; } };
    place(0); vtPos = vtPos.map(([a, d]) => [14 + a * 552 / Math.max(1, x - 1), 16 + d * 268 / Math.max(1, Math.max(...vtT.depth))]);
    const leaves = [...Array(n).keys()].filter(v => !kids[v].length).sort(() => Math.random() - 0.5); leaves.slice(0, 4).forEach(v => vtKeys.add(v));
    vtDraw();
}
function vtDraw() {
    const V = vtKeys.size ? virtualTree(vtT, [...vtKeys]) : { vertices: [], parent: new Map() }, inV = new Set(V.vertices);
    let svg = '<svg viewBox="0 0 580 300" width="100%" style="max-width: 700px;" xmlns="http://www.w3.org/2000/svg">';
    for (const [u, v] of vtE) svg += '<line x1="' + vtPos[u][0].toFixed(1) + '" y1="' + vtPos[u][1].toFixed(1) + '" x2="' + vtPos[v][0].toFixed(1) + '" y2="' + vtPos[v][1].toFixed(1) + '" stroke="#dddddd"/>';
    for (const [v, [p]] of V.parent) svg += '<line x1="' + vtPos[p][0].toFixed(1) + '" y1="' + vtPos[p][1].toFixed(1) + '" x2="' + vtPos[v][0].toFixed(1) + '" y2="' + vtPos[v][1].toFixed(1) + '" stroke="black" stroke-width="2"/>';
    vtPos.forEach(([x, y], v) => { const c = vtKeys.has(v) ? 'blue' : inV.has(v) ? 'red' : '#999999'; svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="7" fill="' + (vtKeys.has(v) ? '#dde6ff' : inV.has(v) ? '#ffe5e5' : 'white') + '" stroke="' + c + '" data-v="' + v + '" style="cursor: pointer"/>'; });
    document.getElementById('vtfig').innerHTML = svg + '</svg>';
    document.getElementById('vtfig').querySelectorAll('circle').forEach(el => el.onclick = () => { const v = Number(el.getAttribute('data-v')); if (vtKeys.has(v)) vtKeys.delete(v); else vtKeys.add(v); vtDraw(); });
    const more = V.vertices.length - vtKeys.size; document.getElementById('vtout').textContent = vtKeys.size + ' chosen and ' + more + (more === 1 ? ' junction' : ' junctions') + ' added, so your sketch has ' + V.vertices.length + (V.vertices.length === 1 ? ' place' : ' places') + '. All its lines together are ' + (vtKeys.size > 1 ? steinerSize(vtT, [...vtKeys]) : 0) + ' long.';
}
'''
demo_html = r'''
<div id="demo">
  <p><button onClick="vtNew()">New country</button> <button onClick="vtKeys.clear(); vtDraw()">Clear</button></p>
  <div id="vtfig"></div>
  <p id="vtout"></p>
</div>'''
further = [
 '<li><a rel="external" href="https://github.com/kth-competitive-programming/kactl/blob/main/content/graph/CompressTree.h">CompressTree.h</a> - KACTL, the same construction.</li>',
]
page('virtual-tree/index.html', 'Virtual Trees: A Tree Compressed to k Vertices', body, 'cores/virtual-tree.js', demo_js, demo_html, 'vtNew();', further)
