import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Draw a square with both diagonals and a roof on top, without lifting
the pen and without drawing a line twice. It works if you start at one
of the bottom corners. Start anywhere else, and you'll fail however
clever you are.</p>
<p>Such a drawing is an Eulerian tour: a walk that uses every edge of a
graph exactly once. Euler showed in 1736 that the bridges of Königsberg
admit no such walk, and that the only obstacle is vertex degrees.
Hierholzer's algorithm, published in 1873, constructs the tour.
It runs in time linear in the number of edges. Drawing a figure without
lifting the pen, routing a snowplough, and assembling a genome from
overlapping reads are all Eulerian tours. I'm fond of it because the
algorithm is "walk until stuck, then back up and fill in the gaps",
and that is enough.</p>

<h3 id="the-degree-condition">The Degree Condition</h3>
<p>A closed tour enters and leaves each vertex the same number of
times, so in an undirected graph every vertex must have even degree.
An open tour, starting and ending at different vertices, allows exactly
two odd vertices, its ends. In the little house three lines meet at each
bottom corner and an even number everywhere else, so the pen has to
start at one bottom corner and end at the other. In a directed graph, in-degree must equal
out-degree everywhere, except that the start may have one extra
outgoing edge and the end one extra incoming edge. These conditions,
plus connectivity of the edges, are also sufficient, and the
construction below proves it.</p>

<h3 id="splicing-loops">Splicing Loops</h3>
<p>Start anywhere (at an odd vertex, if there is one) and follow unused
edges until stuck. With even degrees, being stuck can only happen back
at the start: every other vertex has an unused edge out for every edge
in. That first loop may miss edges, so back up along it, and from the
first vertex that still has unused edges, walk another loop and splice
it in. Here the first walk from $0$ is $0, 1, 2, 0$ (blue). Backing up
to $2$, which still has unused edges, gives the loop $2, 4, 3, 1, 4, 5,
2$ (red), and the numbers show the order of the final tour:</p>
<img src="img/tour.svg" alt="a graph whose edges are numbered 1 to 9 in Eulerian tour order" style="display: block; width: 35%; margin: 2em auto;"/>
<p>With a stack, the splicing is implicit. Push the start. Repeatedly
look at the vertex on top: if it has an unused edge, mark it and push
the other end; if not, pop it onto the output. The output, reversed, is
the tour. Each edge is pushed and popped once, so the whole algorithm
is $O(E)$, with a pointer per vertex to skip edges already used.</p>
<p>A classic use is the <em>de Bruijn sequence</em>: the shortest
cyclic string containing every binary word of length $k$ exactly once.
Make a vertex for each word of length $k - 1$ and an edge for each
word of length $k$; every vertex has in-degree and out-degree $2$, and
an Eulerian circuit spells the sequence. For $k = 10$ the demo's code
finds the circuit of $1{,}024$ edges directly.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>hierholzer(start) {
  stack <- [start]; tour <- []
  while stack not empty {
    let v = top(stack)
    if v has an unused edge (v, w) { mark it used; push w }
    else { pop v; append v to tour }
  }
  return reverse(tour)           # an Eulerian tour if it used every edge
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Below you can edit the edges and find a tour. Edge labels give the
order in which the tour uses them; an empty result explains which
condition fails. The player shows Hierholzer's stack at work: edges turn
blue as the walk uses them, the current one is red, and vertices move
from the stack to the tour when they run out of edges.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

const EU_CODE = ['v <- top of the stack', '  if v has an unused edge (v, w): mark it, push w', '  else: pop v and append it to the tour'];
let euPlayer = null;
function euDrawStep(f) {
    const { names, E, directed } = euPlayer;
    return gdDraw(names, E, { directed, edgeColor: i => i === f.edge ? 'red' : f.used[i] ? 'blue' : 'gray', edgeLabel: i => f.used[i] ? f.order[i] : '', nodeStroke: v => v === f.v ? 'red' : 'black' }) +
        '<p style="font-family: monospace; font-size: 0.8em;">stack: ' + f.stack.map(v => escapeHtml(names[v])).join(' ') + '<br/>tour, reversed: ' + f.tour.map(v => escapeHtml(names[v])).join(' ') + '</p>';
}


function euRun() {
    const directed = document.getElementById('eudir').checked;
    const { names, E } = gdParse(document.getElementById('euedges').value, false);
    const n = names.length, pairs = E.map(([u, v]) => [u, v]);
    const path = eulerianTour(n, pairs, directed);
    let order = new Array(E.length).fill(''), msg;
    if (path) {
        const used = new Uint8Array(E.length);
        for (let k = 0; k + 1 < path.length; k++) {
            const u = path[k], v = path[k + 1];
            const i = E.findIndex(([a, b], j) => !used[j] && ((a === u && b === v) || (!directed && a === v && b === u)));
            used[i] = 1; order[i] = k + 1;
        }
        msg = (path[0] === path[path.length - 1] ? 'Closed tour: ' : 'Open tour: ') + path.map(v => escapeHtml(names[v])).join(' → ');
        if (!euPlayer) euPlayer = new Player(document.getElementById('euplayer'), { code: EU_CODE, frames: [], draw: euDrawStep });
        euPlayer.names = names; euPlayer.E = E; euPlayer.directed = directed;      // read by euDrawStep
        const fr = eulerianSteps(n, pairs, directed, path[0]);
        fr.forEach(f => { f.note = f.line === 0 ? 'walk the edge ' + escapeHtml(names[f.from]) + ' – ' + escapeHtml(names[f.v]) + ' and push ' + escapeHtml(names[f.v]) : escapeHtml(names[f.v]) + ' has no unused edges left: it joins the tour'; f.line += 1; });   // EU_CODE line 0 is the loop head
        euPlayer.load(fr);
        document.getElementById('euplayer').style.display = '';
    } else {
        const deg = new Int32Array(n), ind = new Int32Array(n);
        pairs.forEach(([u, v]) => { deg[u]++; if (directed) ind[v]++; else deg[v]++; });
        const bad = names.filter((_, v) => directed ? deg[v] !== ind[v] : deg[v] % 2).map((s, i) => s);
        if (euPlayer) document.getElementById('euplayer').style.display = 'none';
        msg = 'No tour. ' + (directed ? 'Vertices with in-degree ≠ out-degree: ' : 'Odd-degree vertices: ') + (bad.length ? bad.map(escapeHtml).join(', ') : 'none, so the edges must be disconnected') + '.';
    }
    document.getElementById('euout').innerHTML = gdDraw(names, E, { directed, edgeColor: i => order[i] ? 'blue' : 'black', edgeLabel: i => order[i] }) + '<p>' + msg + '</p>';
}
function euExample(s, d) { document.getElementById('euedges').value = s; document.getElementById('eudir').checked = d; euRun(); }
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <textarea id="euedges" rows="3" cols="60">0 1, 1 2, 2 0, 1 3, 3 4, 4 1, 2 4, 4 5, 5 2</textarea><br/>
  <label><input type="checkbox" id="eudir" onchange="euRun()" /> directed</label>
  <button onClick="euRun()">Find tour</button>
  <button onClick="euExample('A B, A B, A C, A C, A D, B D, C D', false)">Königsberg</button>
  <button onClick="euExample('00 01, 01 11, 11 11, 11 10, 10 01, 01 10, 10 00, 00 00', true)">de Bruijn, k = 3</button>
  <div id="euout"></div>
  <div id="euplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01442866">Ueber die Möglichkeit, einen Linienzug ohne Wiederholung und ohne Unterbrechung zu umfahren</a> - Hierholzer (1873), the construction, published after his death.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg">Seven Bridges of Königsberg</a> - Wikipedia, on Euler\'s 1736 problem.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/De_Bruijn_sequence">De Bruijn sequence</a> - Wikipedia.</li>',
]
page('eulerian-tour/index.html', 'Eulerian Tours', body, 'cores/eulerian-tour.js', demo_js, demo_html, 'euRun();', further)
