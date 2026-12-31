import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
from graphdemo import GRAPH_JS
body = r'''
<h3 id="introduction">Introduction</h3>
<p>Children all over the world know this puzzle. Draw a little house with a roof and a cross in it, without lifting the pen and without drawing a line twice.</p>
<p>If you begin at the bottom left, you can do it. If you begin at the top of the roof, you never can, however long you try. Why is that? And is there a way to find such a drawing for <em>any</em> figure, even one with a million lines?</p>
<p>There is, and it is almost too simple. You walk on until you are stuck. Then you go back a little and fill in what you have missed.</p>
<p>A snow plough has the same task, because it should clear each street once. So does a program that puts a gene together from thousands of small pieces.</p>
<p>I like it because you may walk quite thoughtlessly, and it always comes out right.</p>

<h3 id="the-degree-condition">Count the Lines</h3>
<p>Look at the corners of the house and count how many lines meet there:</p>
<table class="steps words">
<thead><tr><th>corner</th><th>lines</th><th></th></tr></thead>
<tbody>
<tr><td>A, bottom left</td><td>3</td><td class="result">odd</td></tr>
<tr><td>B, bottom right</td><td>3</td><td class="result">odd</td></tr>
<tr><td>C, top left</td><td>4</td><td>even</td></tr>
<tr><td>D, top right</td><td>4</td><td>even</td></tr>
<tr><td>E, the roof</td><td>2</td><td>even</td></tr>
</tbody>
</table>
<p>Whenever the pen comes to a corner and goes on, it uses up two lines. One to come in, one to go out. So a corner that you only pass through needs an even number of lines. <b>An odd corner can only be the beginning or the end.</b></p>
<p>The house has exactly two of those, $A$ and $B$. So you must begin at one and end at the other. If you begin at the roof, both have to be the end, and that is impossible.</p>
<p>With no odd corner at all you can begin where you like, and you come back there. With more than two it can't be done. And a figure never has exactly one. Each line has two ends, so the number of odd corners is always even.</p>

<h3 id="splicing-loops">Walk until You Are Stuck</h3>
<p>Now draw. Begin at $A$ and take any line that is still free, without thinking about it:</p>
<table class="steps words">
<thead><tr><th></th><th>way</th><th>still missing</th></tr></thead>
<tbody>
<tr><td>first walk</td><td>A B D A C B</td><td>C to D, D to E, E to C</td></tr>
<tr><td>back to C, a loop</td><td>C D E C</td><td>nothing</td></tr>
<tr><td>put together</td><td class="result">A B D A <b>C D E C</b> B</td><td></td></tr>
</tbody>
</table>
<p>In $B$ you are stuck. All three lines there are used up, but the roof is missing. So go back along your way until you come to a corner where something is still free. That is $C$. Walk on from there, and you come back to $C$ after three lines. Put this loop into the first way, at the place where $C$ stands:</p>
<img src="img/house.svg" alt="the little house with corners A and B below, C and D above and E as the roof; the lines are numbered 1 to 8 in the order of drawing, the first walk in blue and the loop over the roof in red"/>
<p><b>Why do you always come back?</b> On the loop all corners have an even number of free lines. When you come into one of them, an odd number was free, so at least one is left to go out by. The only place where you can get stuck is where the loop began.</p>

<h3 id="how-to-write-it-down">On a Pile</h3>
<p>You don't have to cut anything apart and put it together again. Put each corner you come to on a pile. If nothing is free at the topmost one, take it off and write it down. Otherwise walk on from there.</p>
<p>When the pile is empty, the whole way stands on your paper, only backwards. The loops have found their places all by themselves. Each line is walked once, so with a million lines it takes less than a second.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Whenever each <em>line</em> must be used exactly once:</p>
<ul>
<li><b>Streets.</b> Snow ploughs, postmen and cameras that photograph a town.</li>
<li><b>Genes.</b> A machine reads millions of short pieces. Each piece is a line from its beginning to its end, and the gene is a way that uses all of them.</li>
<li><b>A lock with a code.</b> What is the shortest row of keys that contains every code with four digits? That is a tour too, called a <a href="../de-bruijn/index.html">de Bruijn sequence</a>.</li>
<li><b>Machines that cut or draw.</b> The less often the pen is lifted, the sooner it is done.</li>
</ul>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>A small change in the question makes an enormous difference:</p>
<ul>
<li><b>Every line once.</b> Take this. It is quick for any size.</li>
<li><b>Every <em>corner</em> once.</b> It sounds almost the same, but nobody knows a fast way. See <a href="../held-karp/index.html">the salesman's trip</a>.</li>
<li><b>Every line at least once, and there are more than two odd corners.</b> Then you have to walk some streets twice. Which ones? See the <a href="../chinese-postman/index.html">postman</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Two figures that don't touch.</b> The corners may all be even, and still it doesn't work. So look at the end if all lines have been used.</p>
<p><b>One-way streets.</b> Then even isn't enough. As many must lead into each corner as lead out. The beginning may have one more going out, and the end one more coming in.</p>
<p><b>Cross off a line at both ends.</b> If you walk from $A$ to $B$, it is used up for $B$ as well. This is easy to forget, and then lines are walked twice.</p>
<p><b>Don't look at used lines again.</b> Remember for each corner how far you have got in its list. Otherwise it becomes slow at corners with many lines.</p>
<p>Leonhard Euler began it all in 1736. He showed that nobody can walk over the seven bridges of Königsberg exactly once, because all four parts of the town had an odd number of bridges. Carl Hierholzer found the way with the loops. It was published in 1873, after his death.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>tour(start) {               # at an odd corner, if any
  pile <- [start]
  written <- []
  while pile isn't empty {
    v <- the topmost on the pile
    if a line v - w is still free {
      cross it off, at both ends
      put w on the pile
    } else {
      take v off the pile
      add v to written
    }
  }
  # not all lines used? then there is no tour
  return written, backwards
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>These are the lines of the little house. The page finds a tour and numbers the lines. Below you can watch the pile grow and shrink. Take away the floor, "A B". Where can you begin now? Then try the bridges of Königsberg.</p>
'''
demo_js = ESC + GRAPH_JS + r'''

const EU_CODE = ['look at the topmost on the pile', '  a line is free there: walk it, put its end on the pile', '  nothing is free: take it off and write it down'];
let euPlayer = null;
function euDrawStep(f) {
    const { names, E, directed } = euPlayer;
    return gdDraw(names, E, { directed, edgeColor: i => i === f.edge ? 'red' : f.used[i] ? 'blue' : 'gray', edgeLabel: i => f.used[i] ? f.order[i] : '', nodeStroke: v => v === f.v ? 'red' : 'black' }) +
        '<p style="font-family: monospace; font-size: 0.8em;">pile: ' + f.stack.map(v => escapeHtml(names[v])).join(' ') + '<br/>written down: ' + f.tour.map(v => escapeHtml(names[v])).join(' ') + '</p>';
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
        msg = (path[0] === path[path.length - 1] ? 'It works, and you come back to the beginning: ' : 'It works, but only from one odd corner to the other: ') + path.map(v => escapeHtml(names[v])).join(' → ');
        if (!euPlayer) euPlayer = new Player(document.getElementById('euplayer'), { code: EU_CODE, frames: [], draw: euDrawStep });
        euPlayer.names = names; euPlayer.E = E; euPlayer.directed = directed;      // read by euDrawStep
        const fr = eulerianSteps(n, pairs, directed, path[0]);
        fr.forEach(f => { f.note = f.line === 0 ? 'walk from ' + escapeHtml(names[f.from]) + ' to ' + escapeHtml(names[f.v]) + ', and ' + escapeHtml(names[f.v]) + ' goes on the pile' : 'nothing is free at ' + escapeHtml(names[f.v]) + ', so write it down'; f.line += 1; });   // EU_CODE line 0 is the loop head
        euPlayer.load(fr);
        document.getElementById('euplayer').style.display = '';
    } else {
        const deg = new Int32Array(n), ind = new Int32Array(n);
        pairs.forEach(([u, v]) => { deg[u]++; if (directed) ind[v]++; else deg[v]++; });
        const bad = names.filter((_, v) => directed ? deg[v] !== ind[v] : deg[v] % 2).map((s, i) => s);
        if (euPlayer) document.getElementById('euplayer').style.display = 'none';
        msg = 'It can\'t be done. ' + (bad.length ? (directed ? 'At these corners the ways in and out don\'t match: ' : 'Too many odd corners: ') + bad.map(escapeHtml).join(', ') : 'All corners are fine, so the figure must be in several pieces') + '.';
    }
    document.getElementById('euout').innerHTML = gdDraw(names, E, { directed, edgeColor: i => order[i] ? 'blue' : 'black', edgeLabel: i => order[i] }) + '<p>' + msg + '</p>';
}
function euExample(s, d) { document.getElementById('euedges').value = s; document.getElementById('eudir').checked = d; euRun(); }
'''
demo_html = r'''
<script src="../player.js"></script>
<div id="demo">
  <textarea id="euedges" rows="3" cols="52">A B, B D, D A, A C, C B, C D, D E, E C</textarea><br/>
  <label><input type="checkbox" id="eudir" onchange="euRun()" /> one-way</label>
  <button onClick="euRun()">Draw it</button>
  <button onClick="euExample('A B, A B, A C, A C, A D, B D, C D', false)">Königsberg</button>
  <button onClick="euExample('00 01, 01 11, 11 11, 11 10, 10 01, 01 10, 10 00, 00 00', true)">All codes with three bits</button>
  <div id="euout"></div>
  <div id="euplayer"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1007/BF01442866">Ueber die Möglichkeit, einen Linienzug ohne Wiederholung und ohne Unterbrechung zu umfahren</a> - Hierholzer (1873), the construction, published after his death.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/Seven_Bridges_of_K%C3%B6nigsberg">Seven Bridges of Königsberg</a> - Wikipedia, on Euler\'s 1736 problem.</li>',
 '<li><a rel="external" href="https://en.wikipedia.org/wiki/De_Bruijn_sequence">De Bruijn sequence</a> - Wikipedia.</li>',
]
page('eulerian-tour/index.html', 'Eulerian Tours', body, 'cores/eulerian-tour.js', demo_js, demo_html, 'euRun();', further)
