import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>On a street map the crossings are points and the streets are lines. Now draw it the other way round. Every street becomes a point, and two points are joined when the streets meet.</p>
<p>Why would anyone do that? Because sometimes the streets are what you care about. Five streets need new tar, and two that meet can't be closed on the same day. In the second picture that is an old and well-known question. Colour the points so that neighbours are different, with as few colours as possible.</p>
<p>So a question about lines becomes a question about points. And now comes the interesting part. If somebody shows you only the second picture, can you find the map again?</p>
<p>Hassler Whitney answered that in 1932. Yes, you can, and there is only one map, except in a single case.</p>
<p>I like it because it is a riddle that you can solve with a pencil.</p>

<h3 id="five-streets">Five Streets</h3>
<p>Here is a map with five streets, and next to it the picture of the streets:</p>
<img src="img/pair.svg" alt="left: a map with five crossings and the streets 1 to 5, where 1, 2 and 3 meet at one crossing and are red; right: the points 1 to 5, where 1, 2 and 3 are joined to each other by red lines"/>
<table class="steps">
<thead><tr><th>street</th><th>meets</th></tr></thead>
<tbody>
<tr><td>1</td><td>2, 3, 5</td></tr>
<tr><td>2</td><td>1, 3, 5</td></tr>
<tr><td>3</td><td>1, 2, 4</td></tr>
<tr><td>4</td><td>3</td></tr>
<tr><td>5</td><td>1, 2</td></tr>
</tbody>
</table>
<p>Look at the red ones. The streets $1$, $2$ and $3$ meet at one crossing. So each of them meets the other two, and in the second picture you get a triangle. If four streets met there, all four points would be joined to each other.</p>
<p><b>So every crossing becomes a cluster</b>, a group in which everybody is joined to everybody.</p>

<h3 id="cliques-at-vertices">The Way Back</h3>
<p>A street has two ends. So its point belongs to at most two clusters, one for each end. This is the key to the riddle.</p>
<p>Take the second picture alone, and divide its lines into clusters, so that no point is in more than two:</p>
<table class="steps">
<thead><tr><th>cluster</th><th>becomes the crossing of</th></tr></thead>
<tbody>
<tr><td>1, 2, 3</td><td>streets 1, 2 and 3</td></tr>
<tr><td>1, 5</td><td>streets 1 and 5</td></tr>
<tr><td>2, 5</td><td>streets 2 and 5</td></tr>
<tr><td>3, 4</td><td>streets 3 and 4</td></tr>
</tbody>
</table>
<p>Every cluster is a crossing. Street $1$ is in the first and the second cluster, so it goes from one to the other. Street $4$ is only in one, so its other end is a dead end. And there is your map.</p>
<p>If you can divide the picture like that, it comes from a map. If you can't, it doesn't. József Krausz proved this in 1943.</p>
<p><b>The single exception is a triangle.</b> It can come from three streets round a block, or from three streets that meet at one crossing. Nobody can tell which.</p>

<h3 id="a-local-test">Which Pictures Can't Be Real?</h3>
<p>Look for a point with three neighbours that are strangers to each other. That would be a street which meets three others, and no two of these meet. But the street has only two ends. So two of the three must come to the same end, and there they meet. <b>So this shape is impossible.</b> It is called a claw.</p>
<p>Is a picture without a claw always real? No, there are eight more shapes that must not appear. Lowell Beineke found the full list of nine in 1970. We checked it with a computer for all $33{,}867$ pictures with up to six points. $12{,}400$ of them are real.</p>

<h3 id="what-it-is-good-for">What It Is Good For</h3>
<p>Go to the side where your question is easier:</p>
<ul>
<li><b>Which streets can be closed on the same day?</b> Those that don't meet. In the second picture these are points without a line between them. To find the largest such group is terribly hard in general. But if you know that the picture comes from a map, go back to the map. There it is a <a href="../hopcroft-karp/index.html">matching</a>, and that is easy.</li>
<li><b>How many days do you need?</b> Colour the streets so that those that meet have different colours. That is <a href="../edge-colouring/index.html">edge colouring</a>. In the example you need three days, because three streets meet at one crossing.</li>
<li><b>Which bond comes next?</b> Chemists draw a molecule with atoms as points. If they care about the bonds, they take the second picture.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>The second picture can be much larger.</b> A crossing with $100$ streets becomes a cluster with $4{,}950$ lines. A map with one very large square may not fit into memory any more. Often you can work on the streets directly and never draw the second picture.</p>
<p><b>Don't forget dead ends.</b> A street that is in no cluster at all has two dead ends.</p>
<p><b>To find the clusters by trying takes long.</b> The code here does that, and it is fine for small pictures. Nicholas Roussopoulos and Philippe Lehot found ways in the 1970s that look at each line only a few times.</p>
<p>In books the second picture is called the line graph of the first, and a cluster is a clique.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>streets_as_points(map) {
  one point for each street
  for each crossing:
    join all streets that end there
}

back_to_the_map(picture) {
  while some line a-b is in no cluster {
    choose a cluster K that contains a and b:
      all joined to each other by free lines,
      each in fewer than 2 clusters so far
    if there is none: go back, choose again
  }
  one crossing for each cluster
  each point is a street between its clusters,
    with a dead end where one is missing
}

is_real(picture) {              # no search needed
  no point has 3 neighbours that are strangers,
  and none of the 8 other shapes appears
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Draw a picture by writing its lines, such as <code>0-1 1-2</code>, or take one from the buttons. The page says whether it can come from a map. If so, it draws the map. Begin with the claw, and then take away one of its lines.</p>
'''
demo_js = ESC + r'''

const LG_PICK = { claw: '0-1 0-2 0-3', k4: '0-1 0-2 0-3 1-2 1-3 2-3', wheel: '0-1 0-2 0-3 0-4 0-5 1-2 2-3 3-4 4-5 5-1', net: '0-1 1-2 2-0 0-3 1-4 2-5', k5minus: '0-1 0-2 0-3 0-4 1-2 1-3 1-4 2-3 2-4' };
function lgParse(txt) {
    const E = [], ok = /^(\s*\d+\s*-\s*\d+\s*)*$/.test(txt);
    if (!ok) return null;
    for (const m of txt.matchAll(/(\d+)\s*-\s*(\d+)/g)) { const a = +m[1], b = +m[2]; if (a !== b && a < 30 && b < 30) E.push([a, b]); }
    return E;
}
function lgDrawGraph(n, E, title, hi) {
    const W = 230, H = 210, R = 80, pos = Array.from({ length: n }, (_, i) => [W / 2 + R * Math.cos(2 * Math.PI * i / n - Math.PI / 2), 105 + R * Math.sin(2 * Math.PI * i / n - Math.PI / 2)]);
    let svg = '<svg viewBox="0 0 ' + W + ' ' + (H + 20) + '" width="' + W + '" style="max-width: 48%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="' + title + '">';
    E.forEach(([a, b]) => svg += '<line x1="' + pos[a][0].toFixed(1) + '" y1="' + pos[a][1].toFixed(1) + '" x2="' + pos[b][0].toFixed(1) + '" y2="' + pos[b][1].toFixed(1) + '" stroke="currentColor" stroke-width="1.5"/>');
    pos.forEach(([x, y], i) => svg += '<circle cx="' + x.toFixed(1) + '" cy="' + y.toFixed(1) + '" r="9" fill="white" stroke="' + (hi && hi.has(i) ? 'red' : 'currentColor') + '" stroke-width="2"/><text x="' + x.toFixed(1) + '" y="' + (y + 4).toFixed(1) + '" text-anchor="middle" font-size="11" fill="black">' + i + '</text>');
    return svg + '<text x="' + W / 2 + '" y="' + (H + 14) + '" text-anchor="middle" font-size="15" font-style="italic" fill="currentColor">' + title + '</text></svg>';
}
function lgRun() {
    const out = document.getElementById('lgout'), E = lgParse(document.getElementById('lgin').value);
    if (!E || !E.length) { out.textContent = 'Write lines like 0-1 1-2 2-0, with numbers below 30.'; return; }
    const n = Math.max(...E.flat()) + 1;
    if (n > 16) { out.textContent = 'Take at most 16 points.'; return; }
    const H = Array.from({ length: n }, () => new Array(n).fill(false));
    E.forEach(([a, b]) => { H[a][b] = H[b][a] = true; });
    const yes = isLineGraph(H), G = yes ? rootGraph(H) : null;
    let claw = null;
    if (!yes) for (let v = 0; v < n && !claw; v++) { const N = []; for (let u = 0; u < n; u++) if (H[v][u]) N.push(u); for (let i = 0; i < N.length && !claw; i++) for (let j = i + 1; j < N.length && !claw; j++) for (let k = j + 1; k < N.length && !claw; k++) if (!H[N[i]][N[j]] && !H[N[i]][N[k]] && !H[N[j]][N[k]]) claw = [v, N[i], N[j], N[k]]; }
    let html = lgDrawGraph(n, E, 'H', claw ? new Set(claw) : null);
    if (G) html += lgDrawGraph(G.n, G.edges, 'G, with L(G) = H');
    html += '<p>' + escapeHtml(yes ? 'It can come from a map. These are the points and their streets: ' + G.edges.map(([a, b], i) => i + ' is ' + a + '-' + b).join(', ') + '.' : 'It can’t come from a map' + (claw ? ', because ' + claw[0] + ' with ' + claw.slice(1).join(', ') + ' is a claw (red).' : '. It has no claw, but two triangles share a line, and their tips aren’t joined.')) + '</p>';
    out.innerHTML = html;
}
function lgPick(k) { document.getElementById('lgin').value = LG_PICK[k]; lgRun(); }
'''
demo_html = r'''
<div id="demo">
  lines <input id="lgin" value="1-2 1-3 2-3 1-5 2-5 3-4" size="40"/> <button onClick="lgRun()">Is it real?</button>
  <button onClick="lgPick('k4')">All four joined</button> <button onClick="lgPick('claw')">The claw</button> <button onClick="lgPick('net')">Triangle with legs</button>
  <button onClick="lgPick('wheel')">Wheel</button> <button onClick="lgPick('k5minus')">Five, one line missing</button>
  <div id="lgout"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/S0021-9800(70)80019-9">Characterizations of Derived Graphs</a> - Beineke (1970), Journal of Combinatorial Theory: the nine forbidden subgraphs.</li>',
 '<li><a rel="external" href="https://doi.org/10.1007/BF01904834">The Interchange Graph of a Finite Graph</a> - van Rooij and Wilf (1965), Acta Mathematica Academiae Scientiarum Hungaricae.</li>',
 '<li><a rel="external" href="https://doi.org/10.2307/2371086">Congruent Graphs and the Connectivity of Graphs</a> - Whitney (1932), American Journal of Mathematics: a connected graph is determined by its line graph, except for the triangle and the claw.</li>',
 '<li><a rel="external" href="https://doi.org/10.1145/321850.321853">An Optimal Algorithm to Detect a Line Graph and Output Its Root Graph</a> - Lehot (1974), Journal of the ACM.</li>',
 '<li><a rel="external" href="https://naverniouk.com/tools/">Igor Naverniouk\'s code archive</a> - lineGraph.cpp, tested on UVa 10988.</li>',
]
page('line-graphs/index.html', 'Line Graphs and How to Recognise Them', body, 'cores/line-graphs.js', demo_js, demo_html, 'lgRun();', further)
