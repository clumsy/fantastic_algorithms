import os, sys; sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from mkpage import page, ESC
body = r'''
<h3 id="introduction">Introduction</h3>
<p>A river has many branches, and villages lie along them. You go by boat from one village to another. There is only one way, down one branch and up another. How many people live along it?</p>
<p>You could go along the whole way and add them up. But the river system has a hundred thousand villages, thousands of people ask, and every day somebody moves house. That takes far too long.</p>
<p>If the villages lay in one straight row, it would be easy. For a row there are clever ways to add up a stretch at once. But a river isn't a row. Or is it?</p>
<p>You can cut it into a few long pieces and lay them one behind the other. Then every way becomes just a few stretches of one long row.</p>
<p>I like it because a single rule is enough for the cutting. Always follow the larger branch.</p>

<h3 id="heavy-and-light-edges">Nine Villages</h3>
<p>Here is a small river. At the top of the picture is A, where it flows into the sea. At every fork count how many villages lie on each branch. <b>The larger branch is the main river, and the others end there.</b></p>
<img src="img/chains.svg" alt="a river with nine villages from A at the top down; the main river A, B, D, F, H is thick and blue; G, E and the pair C, I are pieces of their own; below it all nine villages in one row, A B D F H, G, E, C I"/>
<p>From A you can go to B with six villages behind it, or to C with two. So the main river goes to B. From B it goes on to D with four villages, not to E with one. In the end the main river is A, B, D, F, H. The rest are three short pieces, G alone, E alone, and C with I.</p>
<p>Now put all pieces one behind the other in one row. Below each village stands how many hundred people live there:</p>
<table class="steps">
<thead><tr><th>place</th><th>1</th><th>2</th><th>3</th><th>4</th><th>5</th><th>6</th><th>7</th><th>8</th><th>9</th></tr></thead>
<tbody>
<tr><td>village</td><td class="result">A</td><td class="result">B</td><td class="result">D</td><td class="result">F</td><td class="result">H</td><td>G</td><td>E</td><td>C</td><td>I</td></tr>
<tr><td>people</td><td>9</td><td>7</td><td>5</td><td>4</td><td>3</td><td>2</td><td>6</td><td>8</td><td>1</td></tr>
</tbody>
</table>

<h3 id="chains-in-an-array">From H to I</h3>
<p>You want to go from H to I. H is in the main river, and I in the piece with C. So take whole stretches:</p>
<table class="steps words">
<thead><tr><th>stretch</th><th>places</th><th>people</th></tr></thead>
<tbody>
<tr><td>C, I</td><td>8 to 9</td><td>9</td></tr>
<tr><td>A, B, D, F, H</td><td>1 to 5</td><td>28</td></tr>
<tr><td><b>together</b></td><td></td><td class="result">37</td></tr>
</tbody>
</table>
<p>The way has seven villages, but it is only two stretches of the row. A stretch of a row can be added up at once, however long it is, with a <a href="../segment-tree/index.html">tree of sums</a>.</p>
<p>In general it goes like this. Look which of the two is in a piece that begins further up the river. Take that piece as far as its beginning, and step over into the piece into which it flows. Repeat until both are in the same piece. Then take what lies between them.</p>

<h3 id="why-few">Why Are There Always So Few?</h3>
<p>Every time you change from a side branch into a larger river, at least twice as many villages lie behind you as before. Otherwise the side branch would have been the main river.</p>
<p>Starting with one village, you can double only $17$ times until there are more than a hundred thousand. So you change $16$ times at most, even in the most crooked river. For a whole way it is that on both sides, and usually it is far less.</p>

<h3 id="which-one-to-take">Which One to Take</h3>
<p>It depends on whether anything still changes:</p>
<ul>
<li><b>People ask about whole ways, and the numbers change.</b> Take this. You can also add something to every village along a way.</li>
<li><b>The numbers never change, and you only add.</b> Then it is enough to know the sum from each village to the sea, and <a href="../lowest-common-ancestor/index.html">where both ways meet</a>.</li>
<li><b>Something about all pairs, or the nearest of many.</b> Then <a href="../centroid-decomposition/index.html">cut at a fair village</a>.</li>
<li><b>The river itself changes,</b> branches are cut off and joined somewhere else. See <a href="../link-cut-tree/index.html">trees that you can cut</a>.</li>
</ul>

<h3 id="what-to-watch-out-for">What to Watch Out For</h3>
<p><b>It is the number of villages that counts, not the length.</b> If you follow the longest branch and not the one with the most villages, it can be bad.</p>
<p><b>Take the piece that begins further up.</b> Not the village that lies further up. If you mix that up, you jump past the place where both ways meet.</p>
<p><b>Numbers on the river and not at the villages.</b> For example how wide each stretch is. Then write each number at the village above it, and leave out the place where the two ways meet.</p>
<p><b>It is long to write.</b> If a simpler way does it, take that one.</p>
<p>Daniel Sleator and Robert Tarjan used the idea in 1983. In books the main branch is called heavy and the side branches light.</p>

<h3 id="algorithm-pseudocode">Algorithm Pseudocode</h3>
<pre><code>prepare(river) {
  for each village, from the sources down
    count the villages behind it
  for each village
    main[v] <- the neighbour upstream
               with the most villages behind it
  write down piece after piece in one row
    start[v] <- the first village of its piece
}

people_between(u, v) {
  sum <- 0
  while start[u] != start[v] {
    let u be the one whose piece starts further up
    sum <- sum + row(place[start[u]] .. place[u])
    u <- the next village downstream of start[u]
  }
  return sum + row(between place[u] and place[v])
}
</code></pre>

<h3 id="demo">Demo</h3>
<p>Click on two villages. The page shows the way, the pieces of the river in their colours, and below them the row with the stretches that are needed. The small numbers are the people. Look for two villages with as many stretches as possible.</p>
'''
demo_js = ESC + r'''

const HL_COL = ['blue', '#2a9d3a', '#d07a00', '#7b3fb5', '#00838f', '#8d5524', '#c2185b', '#455a64', 'darkorange'];
let hlAdj = [], hlH = null, hlT = null, hlW = [], hlSel = [], hlX = [];
function hlNew() {
    const n = 34;
    hlAdj = Array.from({ length: n }, () => []);
    for (let v = 1; v < n; v++) { const p = Math.floor(Math.random() * v); hlAdj[p].push(v); hlAdj[v].push(p); }
    hlH = buildHLD(hlAdj, 0);
    hlW = Array.from({ length: n }, () => 1 + Math.floor(Math.random() * 9));
    hlT = new SegTree(n); hlW.forEach((w, v) => hlT.set(hlH.pos[v], w));
    // leaves left to right, parents centred over their children
    const kids = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) kids[hlH.parent[v]].push(v);
    let c = 0; hlX = new Array(n);
    const place = v => { if (!kids[v].length) { hlX[v] = c++; return; } kids[v].forEach(place); hlX[v] = (hlX[kids[v][0]] + hlX[kids[v][kids[v].length - 1]]) / 2; };
    place(0); hlX = hlX.map(x => x / Math.max(1, c - 1));
    hlSel = [];
    hlDraw();
}
function hlDraw() {
    const n = hlAdj.length, H = hlH, maxD = Math.max(...H.depth), heads = [...new Set(H.head)].sort((a, b) => H.pos[a] - H.pos[b]), col = {};
    heads.forEach((h, i) => col[h] = HL_COL[i % 8]);
    const X = v => 20 + hlX[v] * 440, Y = v => 18 + H.depth[v] * (230 / Math.max(1, maxD));
    let onPath = new Set(), ranges = [];
    if (hlSel.length === 2) {
        const pr = pathRanges(H, hlSel[0], hlSel[1]); ranges = pr.ranges;
        for (let v = 0; v < n; v++) if (ranges.some(([l, r]) => l <= H.pos[v] && H.pos[v] <= r)) onPath.add(v);
    }
    let svg = '<svg viewBox="0 0 480 330" width="480" style="max-width: 100%;" xmlns="http://www.w3.org/2000/svg" font-family="Times, serif" aria-label="the river; click on two villages">';
    for (let v = 1; v < n; v++) { const p = H.parent[v], hv = H.heavy[p] === v; svg += '<line x1="' + X(p) + '" y1="' + Y(p) + '" x2="' + X(v) + '" y2="' + Y(v) + '" stroke="' + (hv ? col[H.head[v]] : '#999999') + '" stroke-width="' + (hv ? 3 : 1) + '"' + (hv ? '' : ' stroke-dasharray="4,3"') + '/>'; }
    for (let v = 0; v < n; v++) {
        if (onPath.has(v)) svg += '<circle cx="' + X(v) + '" cy="' + Y(v) + '" r="11" fill="none" stroke="darkorange" stroke-width="2" pointer-events="none"/>';
        svg += '<circle data-v="' + v + '" cx="' + X(v) + '" cy="' + Y(v) + '" r="7" fill="' + (hlSel.includes(v) ? 'darkorange' : 'white') + '" stroke="' + col[H.head[v]] + '" stroke-width="1.5" style="cursor: pointer;"/>';
        svg += '<text x="' + (X(v) + 9) + '" y="' + (Y(v) - 6) + '" font-size="9" fill="gray" pointer-events="none">' + hlW[v] + '</text>';
    }
    const CW = 440 / n, AY = 280;
    for (let v = 0; v < n; v++) { const i = H.pos[v]; svg += '<rect x="' + (20 + i * CW) + '" y="' + AY + '" width="' + CW + '" height="14" fill="' + (onPath.has(v) ? '#dde6ff' : 'none') + '" stroke="' + col[H.head[v]] + '" stroke-width="0.8"/>'; }
    ranges.forEach(([l, r]) => svg += '<line x1="' + (21 + l * CW) + '" y1="' + (AY + 20) + '" x2="' + (19 + (r + 1) * CW) + '" y2="' + (AY + 20) + '" stroke="darkorange" stroke-width="2.5"/>');
    svg += '<g transform="translate(20,' + (AY - 6) + ')">' + /*text 13 gray start all pieces in one row*/'' + '</g>';
    document.getElementById('hlfig').innerHTML = svg + '</svg>';
    let note = 'Click on a village, then on another.';
    if (hlSel.length === 1) note = 'Now click on the second one.';
    if (hlSel.length === 2) {
        const [s] = pathQuery(H, hlT, hlSel[0], hlSel[1]);
        note = 'The way has ' + onPath.size + ' villages with ' + s + ' hundred people. In the row that is ' + (ranges.length === 1 ? 'one stretch' : ranges.length + ' stretches') + ', ' + ranges.map(([l, r]) => l === r ? 'place ' + (l + 1) : (Math.min(l, r) + 1) + ' to ' + (Math.max(l, r) + 1)).join(' and ') + '. Click again for a new way.';
    }
    document.getElementById('hlnote').textContent = note;
}
function hlClick(ev) {
    const t = ev.target; if (!t.dataset || t.dataset.v === undefined) return;
    if (hlSel.length === 2) hlSel = [];
    hlSel.push(+t.dataset.v);
    hlDraw();
}
function hlInit() { document.getElementById('hlfig').addEventListener('click', hlClick); hlNew(); hlSel = [hlAdj.length - 1, Math.floor(hlAdj.length / 2)]; hlDraw(); }
function hlGrowth() {
    growthChart(document.getElementById('hlgrowth'), { sizes: [2000, 8000, 32000],
        make: n => { const adj = Array.from({ length: n }, () => []); for (let v = 1; v < n; v++) { const p = Math.max(0, v - 1 - Math.floor(Math.random() * 3)); adj[p].push(v); adj[v].push(p); } const H = buildHLD(adj, 0), T = new SegTree(n), w = Array.from({ length: n }, (_, v) => v % 7); w.forEach((x, v) => T.set(H.pos[v], x)); const Q = Array.from({ length: n }, () => [Math.floor(Math.random() * n), Math.floor(Math.random() * n)]); return { H, T, w, Q }; },
        methods: [{ name: 'in stretches', run: d => d.Q.reduce((s, [u, v]) => s + pathQuery(d.H, d.T, u, v)[0], 0), order: n => n * Math.log2(n) ** 2 },
                  { name: 'village by village', run: d => d.Q.reduce((s, [u, v]) => { const H = d.H; let t = 0; while (u !== v) { if (H.depth[u] < H.depth[v]) [u, v] = [v, u]; t += d.w[u]; u = H.parent[u]; } return s + t + d.w[u]; }, 0), order: n => n * n }],
        same: (a, b) => a === b });
}
'''
demo_html = r'''
<script src="../growth.js"></script>
<div id="demo">
  <button onClick="hlNew()">Another river</button>
  <div id="hlfig"></div>
  <p id="hlnote"></p>
  <div id="hlgrowth"></div>
</div>'''
further = [
 '<li><a rel="external" href="https://doi.org/10.1016/0022-0000(83)90006-5">A Data Structure for Dynamic Trees</a> - Sleator and Tarjan (1983), where heavy and light edges come from.</li>',
]
page('heavy-light/index.html', 'Heavy-Light Decomposition', body, 'cores/heavy-light.js', demo_js, demo_html, 'hlInit(); hlGrowth();', further)
