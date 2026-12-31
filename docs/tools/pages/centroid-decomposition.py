import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>In the mountains there is exactly one way from each village to any other. How many pairs of villages are at most three hours apart? For seven villages you count them on your fingers. For a hundred thousand there are five thousand million pairs, and nobody wants to look at each one.</p>
<p>It helps to cut the map at a good place. If you stand in the middle village, every way either goes through it, or it stays on one side. The first kind you can count quickly. For the second kind you do the same again on each side.</p>
<p>But where is the middle? If you cut badly, almost everything stays on one side, and you have gained nothing.</p>
<p>The good news is that there is always a fair village. If you take it away, no part has more than half of the rest.</p>
<p>I like it because even the most crooked map can be cut fairly.</p>

<h3 id="the-centroid">Seven Villages</h3>
<p>Here is a small map. From one village to the next takes an hour:</p>
<img src="img/decomposition.svg" alt="seven villages with C in the middle; three arms go out from it, B and A, D and E, F and G; below each village stands how many hours it is from C, 1 for B, D and F and 2 for A, E and G"/>
<p>Take C away, and three parts are left with two villages each. None has more than half. So C is a fair village.</p>
<p>How do you find it on a large map? Start anywhere. Look at each neighbour. If more than half of all villages lie on its side, go there. Then ask again. As soon as no side has more than half, stop. If you start in A, there are six villages on the side of B, so go to B. From there five are on the side of C, so go to C. There each side has only two.</p>

<h3 id="paths-through-centroids">Count the Pairs</h3>
<p>Now we want all pairs that are at most three hours apart. For ways through C you only need the hours from C. Add them up for both villages:</p>
<table class="steps words">
<thead><tr><th>pairs</th><th>hours together</th><th>how many</th></tr></thead>
<tbody>
<tr><td>C with one of the others</td><td>1 or 2</td><td>6</td></tr>
<tr><td>two villages with 1</td><td>1 + 1 = 2</td><td>3</td></tr>
<tr><td>one with 1, one with 2</td><td>1 + 2 = 3</td><td>9</td></tr>
<tr><td>two villages with 2</td><td>2 + 2 = 4</td><td>too far</td></tr>
</tbody>
</table>
<p>That makes $18$. But there is a mistake in it. A and B are among them, with $2 + 1$ hours. The way from A to B doesn't go through C at all, it is just one hour. It is the same with D and E and with F and G. <b>Pairs on the same side don't belong here, so take off three.</b></p>
<p>That leaves $15$. Then take C away and do the same with each of the three parts. In each there is one pair. Together that makes $15 + 3 = 18$.</p>
<p>You find a pair just once. It counts at the first cut that lies on its way.</p>

<h3 id="how-much-it-saves">How Much Does It Save?</h3>
<p>After each round the parts are at most half as large. A hundred thousand villages are cut up after $17$ rounds. In each round every village has its turn once, and a bit of sorting comes on top.</p>
<p>I tried it with $16{,}000$ villages and a distance of $800$ hours. Cutting took $99$ thousandths of a second. Setting out from each village took $527$. With more villages the difference grows.</p>

<h3 id="nearest">Where Is the Nearest Petrol Station?</h3>
<p>You can use the same cuts for other questions. Petrol stations open one after the other, and people ask, how far is the nearest from here?</p>
<p>Each village belongs to just a few cuts, $17$ at most. In each of these middle villages hangs a note that says how far the nearest station is from there. If a new one opens, you correct the notes at its own few middle villages. If somebody asks, you look at theirs, and add how far it is to get there. The smallest number is the answer.</p>
<p>You can try that in the demo.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on what you ask, and how often:</p>
<ul>
<li><b>Something about all pairs, or the nearest of many places.</b> Take this.</li>
<li><b>How far is it from this village to that one?</b> Then it is enough to know <a href="../lowest-common-ancestor/index.html">where both ways meet</a>.</li>
<li><b>Something changes along a whole way,</b> such as the toll. Then cut the map into <a href="../heavy-light/index.html">long straight pieces</a>.</li>
<li><b>From one village to all others.</b> Then just <a href="../bfs-dfs/index.html">set out</a>. Once is quick.</li>
<li><b>There are several ways between two villages.</b> Then this doesn't work, because no single village cuts the map in two.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>Take off the pairs on the same side.</b> That is the mistake that nearly everybody makes the first time.</p>
<p><b>Count again after each cut.</b> How many villages lie on which side is different afterwards. If you use the old numbers, you no longer cut fairly.</p>
<p><b>Don't cut just anywhere.</b> If all villages lie in one long row and you always cut at the end, you need a hundred thousand rounds and not $17$.</p>
<p><b>A closed petrol station.</b> The notes only know the nearest one. If that one closes, you need to know who is second. Then keep a list at each middle village.</p>
<p>Camille Jordan proved in 1869 that there is always a fair village. In books it is called a centroid.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>cut_up(part) {
  c <- any village of the part
  while some neighbour's side has more than half
    c <- that neighbour
  count the pairs whose way goes through c {
    add all pairs with hours(u, c) + hours(v, c) &lt;= k
    take off those with u and v on the same side
  }
  take c away
  for each piece that is left: cut_up(piece)
}

open_station(v) {
  for each middle village c that v belongs to
    note[c] <- min(note[c], hours(v, c))
}

nearest_station(v) {
  return the smallest note[c] + hours(v, c)
    of all middle villages c that v belongs to
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click on a village, and a petrol station opens there. In each circle stands how far it is to the nearest one. Blue rings show the few places where the village you clicked last looks for its answer. Open a second station far away. What changes?</p>
'''
demo_js = ESC + r'''

let cdAdj = [], cdN = null, cdX = [], cdDepth = [], cdMarked = [], cdLast = -1;
function cdNew() {
    const n = 30;
    cdAdj = Array.from({ length: n }, () => []);
    const par = [-1];
    for (let v = 1; v < n; v++) { const p = Math.max(0, v - 1 - Math.floor(Math.random() * 5)); par.push(p); cdAdj[p].push(v); cdAdj[v].push(p); }
    cdN = new NearestMarked(cdAdj); cdMarked = []; cdLast = -1;
    const kids = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) kids[par[v]].push(v);
    cdDepth = new Array(n).fill(0); for (let v = 1; v < n; v++) cdDepth[v] = cdDepth[par[v]] + 1;
    let c = 0; cdX = new Array(n);
    const place = v => { if (!kids[v].length) { cdX[v] = c++; return; } kids[v].forEach(place); cdX[v] = (cdX[kids[v][0]] + cdX[kids[v][kids[v].length - 1]]) / 2; };
    place(0); cdX = cdX.map(x => x / Math.max(1, c - 1));
    cdDraw();
}
function cdDraw() {
    const n = cdAdj.length, T = cdN.T, maxD = Math.max(...cdDepth), X = v => 20 + cdX[v] * 440, Y = v => 18 + cdDepth[v] * (250 / Math.max(1, maxD));
    const anc = new Set(); for (let c = cdLast; c >= 0; c = T.cparent[c]) anc.add(c);
    let svg = '<svg viewBox="0 0 480 290" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the villages; click on one to open a petrol station">';
    for (let v = 0; v < n; v++) for (const w of cdAdj[v]) if (w > v) svg += '<line x1="' + X(v) + '" y1="' + Y(v) + '" x2="' + X(w) + '" y2="' + Y(w) + '" stroke="#999999"/>';
    for (let v = 0; v < n; v++) {
        if (anc.has(v)) svg += '<circle cx="' + X(v) + '" cy="' + Y(v) + '" r="13" fill="none" stroke="blue" stroke-width="2" pointer-events="none"/>';
        const d = cdMarked.length ? cdN.query(v) : '';
        svg += '<circle data-v="' + v + '" cx="' + X(v) + '" cy="' + Y(v) + '" r="9" fill="' + (cdMarked.includes(v) ? 'darkorange' : 'white') + '" stroke="black" style="cursor: pointer;"/>';
        svg += '<text x="' + X(v) + '" y="' + (Y(v) + 4) + '" text-anchor="middle" font-size="10" pointer-events="none"' + (cdMarked.includes(v) ? ' fill="white"' : '') + '>' + d + '</text>';
    }
    document.getElementById('cdfig').innerHTML = svg + '</svg>';
    const levels = Math.max(...T.level) + 1;
    document.getElementById('cdnote').textContent = cdMarked.length
        ? cdMarked.length + (cdMarked.length === 1 ? ' station is' : ' stations are') + ' open. The village you clicked last looks at ' + anc.size + ' note' + (anc.size === 1 ? '' : 's') + ', in the blue rings. The ' + n + ' villages were cut up in ' + levels + ' rounds.'
        : 'Click on a village. The ' + n + ' villages were cut up in ' + levels + ' rounds.';
}
function cdClick(ev) { const t = ev.target; if (!t.dataset || t.dataset.v === undefined) return; const v = +t.dataset.v; if (!cdMarked.includes(v)) { cdMarked.push(v); cdN.mark(v); } cdLast = v; cdDraw(); }
function cdInit() { document.getElementById('cdfig').addEventListener('click', cdClick); cdNew(); [3, 20].forEach(v => { cdMarked.push(v); cdN.mark(v); cdLast = v; }); cdDraw(); }
function cdGrowth() {
    growthChart(document.getElementById('cdgrowth'), { sizes: [1000, 4000, 16000],
        make: n => { const adj = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) { const p = Math.max(0, v - 1 - Math.floor(Math.random() * 3)); adj[p].push(v); adj[v].push(p); } return adj; },
        methods: [{ name: 'cutting', run: adj => pairsWithin(adj, Math.floor(adj.length / 20)), order: n => n * Math.log2(n) ** 2 },
                  { name: 'setting out from each', run: adj => { const n = adj.length, k = Math.floor(n / 20), d = new Int32Array(n); let c = 0; for (let s = 0; s < n; s++) { d.fill(-1); d[s] = 0; const q = [s]; for (let i = 0; i < q.length; i++) { const x = q[i]; if (d[x] >= k) continue; for (const w of adj[x]) if (d[w] < 0) { d[w] = d[x] + 1; q.push(w); if (w > s) c++; } } } return c; }, order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="cdNew()">Another map</button>
  <div id="cdfig"></div>
  <p id="cdnote"></p>
  <div id="cdgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1515/crll.1869.70.185">Sur les assemblages de lignes</a> - Jordan (1869), centroids of trees.</li>',
]
page('centroid-decomposition/index.html', 'Centroid Decomposition', body, 'cores/centroid-decomposition.js', demo_js, demo_html, 'cdInit(); cdGrowth();', further)
